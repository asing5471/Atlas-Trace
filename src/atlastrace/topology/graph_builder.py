from typing import Dict, List, Any
import networkx as nx


class GraphBuilder:
    """
    Constructs a unified topology graph from mapping outputs.
    Produces a NetworkX graph used by visualization and scoring engines.
    """

    def __init__(self):
        self.graph = nx.Graph()

    def add_l2_links(self, l2_data: List[Dict[str, Any]]) -> None:
        """
        Adds Layer 2 adjacency information.
        Expects a list of entries:
        {
            "src": "192.168.1.10",
            "dst": "192.168.1.11",
            "interface": "eth0"
        }
        """
        for entry in l2_data:
            src = entry.get("src")
            dst = entry.get("dst")
            interface = entry.get("interface")

            if src and dst:
                self.graph.add_edge(
                    src,
                    dst,
                    layer="L2",
                    interface=interface,
                )

    def add_l3_links(self, l3_data: List[Dict[str, Any]]) -> None:
        """
        Adds L3 routing view:
        {
            "router": "192.168.1.1",
            "neighbor": "192.168.1.10",
            "protocol": "arp" or "route",
        }
        """
        for entry in l3_data:
            router = entry.get("router")
            neighbor = entry.get("neighbor")
            proto = entry.get("protocol")

            if router and neighbor:
                self.graph.add_edge(
                    router,
                    neighbor,
                    layer="L3",
                    protocol=proto,
                )

    def add_asset_nodes(self, assets: List[Dict[str, Any]]) -> None:
        """
        Adds assets discovered via scanning or fingerprinting.
        Each node contains IP, open ports, OS hints, and services.
        Expects assets in AtlasTrace format:
        {
            "ip": "192.168.1.10",
            "hostname": "host1",
            "type": "host",
            "open_ports": [22, 80],
            "os_hint": "linux",
            "services": [{"port":22,"service":"ssh","banner":"OpenSSH..."}, ...]
        }
        """
        for asset in assets:
            ip = asset.get("ip")
            if not ip:
                continue

            self.graph.add_node(
                ip,
                hostname=asset.get("hostname", ip),
                type=asset.get("type", "host"),
                open_ports=asset.get("open_ports", []),
                os_hint=asset.get("os_hint", "unknown"),
                services=asset.get("services", []),
            )

    def build(self) -> nx.Graph:
        """
        Returns the completed NetworkX graph.
        """
        return self.graph
