import ipaddress
import socket
import concurrent.futures
from typing import List, Dict, Optional


class ActiveScanner:
    """
    Performs active probing on hosts to identify availability and open ports.
    Returns results suitable for topology and scoring.
    """

    def __init__(self, timeout: float = 1.0, workers: int = 100, mock: bool = False):
        """
        :param timeout: Socket connection timeout in seconds
        :param workers: Maximum number of concurrent threads
        :param mock: If True, generates mock results instead of real network scans
        """
        self.timeout = timeout
        self.workers = workers
        self.mock = mock

    def _probe_port(self, target: str, port: int) -> Optional[int]:
        """
        Attempts to connect to a specific TCP port.
        Returns the port number if open, otherwise None.
        """
        if self.mock:
            # Simulate port scanning for testing
            return port if port % 2 == 0 else None

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(self.timeout)
                if s.connect_ex((target, port)) == 0:
                    return port
        except OSError:
            return None
        return None

    def _resolve_hostname(self, ip: str) -> Optional[str]:
        """
        Attempts a reverse DNS lookup to get the hostname.
        Returns None if not resolvable.
        """
        try:
            return socket.gethostbyaddr(ip)[0]
        except socket.herror:
            return None

    def scan_host(self, target: str, ports: List[int]) -> Dict:
        """
        Scans a single host over the provided port list.
        Returns a dictionary suitable for AtlasTrace pipeline.
        """
        open_ports = []

        with concurrent.futures.ThreadPoolExecutor(max_workers=self.workers) as pool:
            results = list(pool.map(lambda p: self._probe_port(target, p), ports))

        for result in results:
            if result is not None:
                open_ports.append(result)

        hostname = self._resolve_hostname(target) if not self.mock else f"host-{target.replace('.', '-')}"
        
        return {
            "ip": target,
            "hostname": hostname,
            "type": "host",    # Default type, classifier may update
            "open_ports": open_ports
        }

    def scan_network(self, network: str, ports: List[int]) -> List[Dict]:
        """
        Iterates through all hosts in a CIDR block and runs port scans.
        Returns a list of asset dictionaries.
        """
        if self.mock:
            # Generate 5 mock hosts for testing
            return [
                {
                    "ip": f"192.168.1.{i}",
                    "hostname": f"host{i}",
                    "type": "host",
                    "open_ports": [port for port in ports if port % 2 == 0]
                }
                for i in range(1, 6)
            ]

        hosts = [str(h) for h in ipaddress.ip_network(network).hosts()]
        results = []

        with concurrent.futures.ThreadPoolExecutor(max_workers=self.workers) as pool:
            futures = [
                pool.submit(self.scan_host, host, ports)
                for host in hosts
            ]
            for future in concurrent.futures.as_completed(futures):
                results.append(future.result())

        return results
