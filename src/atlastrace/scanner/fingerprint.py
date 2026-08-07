import socket
import re
from typing import Optional, Dict, List


class Fingerprinter:
    """
    Identifies a host’s probable OS, service type, and metadata based on
    banners collected from active scans or fallback probes.
    """

    def __init__(self, timeout: float = 1.0, mock: bool = False):
        """
        :param timeout: Socket timeout for banner grabs
        :param mock: If True, generates fake banners for testing
        """
        self.timeout = timeout
        self.mock = mock

    def fetch_banner(self, host: str, port: int) -> Optional[str]:
        """
        Attempts a simple TCP banner grab. Returns a string if found.
        """
        if self.mock:
            # Generate mock banners for testing
            mock_banners = {
                22: "OpenSSH 8.2p1 Ubuntu",
                80: "Apache/2.4.41 (Ubuntu)",
                443: "nginx/1.18.0",
                21: "vsftpd 3.0.3",
            }
            return mock_banners.get(port, "unknown service")

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(self.timeout)
                if s.connect_ex((host, port)) == 0:
                    try:
                        s.sendall(b"\r\n")
                        banner = s.recv(2048)
                        return banner.decode("utf-8", errors="ignore").strip()
                    except OSError:
                        return None
        except OSError:
            return None
        return None

    def classify_banner(self, banner: str) -> Dict[str, str]:
        """
        Applies lightweight pattern checks to classify services and OS hints.
        """
        banner_l = banner.lower()

        if "apache" in banner_l:
            return {"service": "httpd", "os_hint": "linux"}
        if "nginx" in banner_l:
            return {"service": "nginx", "os_hint": "linux"}
        if "microsoft-iis" in banner_l or "iis" in banner_l:
            return {"service": "iis", "os_hint": "windows"}
        if "openssh" in banner_l:
            return {"service": "ssh", "os_hint": "linux"}
        if re.search(r"ftp", banner_l):
            return {"service": "ftp", "os_hint": "unknown"}

        return {"service": "unknown", "os_hint": "unknown"}

    def _resolve_hostname(self, ip: str) -> Optional[str]:
        """
        Attempts reverse DNS lookup for an IP.
        Returns None if lookup fails.
        """
        try:
            return socket.gethostbyaddr(ip)[0]
        except socket.herror:
            return None

    def fingerprint_host(self, host: str, ports: List[int]) -> Dict:
        """
        Performs fingerprinting on multiple ports for a single host.
        Returns an AtlasTrace-compatible asset dictionary.
        """
        services = []
        os_hints = set()

        # Resolve hostname
        hostname = self._resolve_hostname(host) or host

        for port in ports:
            banner = self.fetch_banner(host, port)
            if banner:
                classification = self.classify_banner(banner)
                services.append({
                    "port": port,
                    "service": classification["service"],
                    "banner": banner
                })
                os_hints.add(classification["os_hint"])
            else:
                services.append({
                    "port": port,
                    "service": "unknown",
                    "banner": None
                })

        os_hint = "unknown" if not os_hints else "/".join(os_hints)

        return {
            "ip": host,
            "hostname": hostname,
            "type": "host",
            "services": services,
            "os_hint": os_hint
        }
