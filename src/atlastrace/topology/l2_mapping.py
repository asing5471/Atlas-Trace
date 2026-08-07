from typing import List, Dict, Any


class Layer2Mapper:
    """
    Processes passive scan output to infer L2 adjacency.
    Lightweight ARP and TCP/UDP-based mapper. Works agentlessly.
    """

    def map_from_passive(self, packets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Converts packet metadata from PassiveScanner into L2 edges.
        Output example:
        {
            "src": "192.168.1.10",
            "dst": "192.168.1.1",
            "interface": "unknown"
        }
        """
        edges = []
        for pkt in packets:
            src = pkt.get("src")
            dst = pkt.get("dst")
            proto = pkt.get("protocol", "unknown")

            if src and dst:
                edges.append(
                    {
                        "src": src,
                        "dst": dst,
                        "interface": proto  # Indicates observed protocol
                    }
                )

        return edges
