from typing import Dict, Any


class HeuristicClassifier:
    """
    Applies behavior-based heuristics when rule matching is insufficient.
    Identifies edge cases and ambiguous assets.
    """

    def classify(self, asset: Dict[str, Any]) -> str:
        """
        Infers classification based on patterns:
        - Multiple high-risk ports open
        - Port distributions common to specific devices
        - OS and service mismatches

        Returns a suggested label or 'unknown'.
        """
        ports = asset.get("open_ports", [])
        os_hint = asset.get("os_hint", "").lower()

        # Heuristic: broad external exposure suggests a gateway
        if len(ports) > 10:
            return "exposed_gateway"

        # Heuristic: Linux machine with SSH and few services
        if os_hint == "linux" and 22 in ports and len(ports) <= 3:
            return "linux_endpoint"

        # Heuristic: networked device-like behavior
        device_ports = {53, 161, 1900}
        if any(p in ports for p in device_ports):
            return "iot_device"

        return "unknown"
