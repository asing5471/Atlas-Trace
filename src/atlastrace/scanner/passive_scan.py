from scapy.all import sniff, IP, TCP, UDP
from typing import Dict, Any, List, Optional
import socket


class PassiveScanner:
    """
    Captures traffic on an interface to identify active hosts and services
    without transmitting packets. Returns assets compatible with AtlasTrace.
    """

    def __init__(self, interface: str, count: int = 0, mock: bool = False):
        """
        :param interface: Network interface to sniff on
        :param count: Number of packets to capture (0 = unlimited)
        :param mock: If True, generates mock data for testing
        """
        self.interface = interface
        self.count = count
        self.mock = mock

    def _extract_info(self, packet) -> Dict[str, Any]:
        """
        Extracts minimal useful metadata from a packet.
        """
        info = {}

        if IP in packet:
            info["src"] = packet[IP].src
            info["dst"] = packet[IP].dst

        if TCP in packet:
            info["protocol"] = "tcp"
            info["sport"] = packet[TCP].sport
            info["dport"] = packet[TCP].dport
        elif UDP in packet:
            info["protocol"] = "udp"
            info["sport"] = packet[UDP].sport
            info["dport"] = packet[UDP].dport

        return info

    def _resolve_hostname(self, ip: str) -> Optional[str]:
        """
        Attempts reverse DNS lookup for an IP.
        """
        try:
            return socket.gethostbyaddr(ip)[0]
        except socket.herror:
            return None

    def capture(self) -> List[Dict[str, Any]]:
        """
        Captures traffic and converts it into AtlasTrace asset dictionaries.
        """
        if self.mock:
            # Generate 5 mock assets for testing
            return [
                {"ip": f"192.168.1.{i}", "hostname": f"host{i}", "type": "host", "open_ports": []}
                for i in range(1, 6)
            ]

        captured = []
        hosts: Dict[str, Dict[str, Any]] = {}

        def handler(pkt):
            info = self._extract_info(pkt)
            src_ip = info.get("src")
            dst_ip = info.get("dst")

            for ip in [src_ip, dst_ip]:
                if ip and ip not in hosts:
                    hosts[ip] = {
                        "ip": ip,
                        "hostname": self._resolve_hostname(ip),
                        "type": "host",
                        "open_ports": []
                    }

        sniff(iface=self.interface, prn=handler, count=self.count, store=False)
        captured = list(hosts.values())
        return captured
