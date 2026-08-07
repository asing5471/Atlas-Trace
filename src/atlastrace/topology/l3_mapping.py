from typing import List, Dict, Any


class Layer3Mapper:
    """
    Infers Layer 3 relationships based on active scan results.
    Uses reachability and gateway response patterns to approximate
    routing adjacency. Works without SNMP or router credentials.
    """

    def map_from_active(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Converts active scan host data into L3 edges.
        Input example (from ActiveScanner/Fingerprinter):
        {
            "ip": "192.168.1.10",
            "open_ports": [22, 80],
            "hostname": "host1"
        }

        Produces:
        {
            "router": "192.168.1.1",
            "neighbor": "192.168.1.10",
            "protocol": "arp"
        }

        Simplified assumption: hosts sharing a /24 with .1 are linked to it.
        """
        edges = []
        inferred_router = None

        for entry in results:
            host_ip = entry.get("ip")
            if not host_ip:
                continue

            octets = host_ip.split(".")
            if len(octets) == 4:
                candidate_router = ".".join(octets[:3] + ["1"])
                if inferred_router is None:
                    inferred_router = candidate_router

                edges.append(
                    {
                        "router": inferred_router,
                        "neighbor": host_ip,
                        "protocol": "arp"
                    }
                )

        return edges
