"""
Provides API functions for the AtlasTrace dashboard.
"""

from typing import Dict, Any


class DashboardAPI:
    """
    Encapsulates dashboard data retrieval and formatting for the frontend.
    """

    def __init__(self):
        self._assets = []
        self._topology = {"nodes": {}, "edges": []}
        self._scores = []

    def update(self, assets: list, topology: dict, scores: list):
        """
        Update the internal state of the dashboard.
        """
        self._assets = assets
        self._topology = topology
        self._scores = scores

    def get_assets(self) -> list:
        return self._assets

    def format_topology_for_vis(self) -> dict:
        """
        Convert internal graph structure to vis-network compatible nodes and edges.
        """
        nodes = []
        edges = []

        # Expecting topology nodes as {ip: {label: str, ...}}
        for ip, data in self._topology.get("nodes", {}).items():
            nodes.append({"id": ip, "label": data.get("label", ip)})

        # Expecting topology edges as list of {src: ip, dst: ip}
        for edge in self._topology.get("edges", []):
            edges.append({"from": edge.get("src"), "to": edge.get("dst")})

        return {"nodes": nodes, "edges": edges}

    def get_topology(self) -> dict:
        return self.format_topology_for_vis()

    def get_scores(self) -> list:
        return self._scores

    def snapshot(self) -> Dict[str, Any]:
        """
        Return a combined snapshot of all dashboard data.
        """
        return {
            "assets": self._assets,
            "topology": self.format_topology_for_vis(),
            "scores": self._scores
        }


# Singleton instance for server access
dashboard_api = DashboardAPI()
