from typing import Dict, Any, Optional


class RuleBasedClassifier:
    """
    Applies deterministic rules to classify assets.
    Rules rely on open ports, service banners, and OS hints.
    Provides predictable and transparent classifications.
    """

    DEFAULT_RULES = {
        "web_server": {"ports": [80, 443, 8080], "os": None},
        "ssh_endpoint": {"ports": [22], "os": None},
        "database_server": {"ports": [3306, 5432, 27017], "os": None},
        "windows_machine": {"ports": [135, 139, 445], "os": "windows"},
        "printer": {"ports": [515, 631, 9100], "os": None},
    }

    def __init__(self, rules: Optional[Dict[str, Any]] = None):
        self.rules = rules or self.DEFAULT_RULES

    def classify(self, asset: Dict[str, Any]) -> str:
        """
        Returns a rule-matched classification or 'unknown'.
        Expects AtlasTrace asset format:
        {
            "ip": "192.168.1.10",
            "open_ports": [22, 80],
            "os_hint": "linux"
        }
        """
        ports = set(asset.get("open_ports", []))
        os_hint = asset.get("os_hint", "").lower()

        for label, rule in self.rules.items():
            rule_ports = set(rule.get("ports", []))
            rule_os = (rule.get("os") or "").lower()

            if rule_ports and ports.intersection(rule_ports):
                if rule_os and rule_os != os_hint:
                    continue
                return label

        return "unknown"
