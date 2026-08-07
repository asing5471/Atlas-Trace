from typing import Dict, Any, List, Callable
import importlib
import os
from pathlib import Path


class ScoringEngine:
    """
    Loads scoring plugins and executes them against asset data.
    Each plugin returns a numeric score and explanation.
    The engine aggregates results into a unified risk profile.
    """

    def __init__(self, plugin_dir: str):
        self.plugin_dir = Path(plugin_dir)
        self.plugins: List[Callable[[Dict[str, Any]], Dict[str, Any]]] = []

    def load_plugins(self) -> None:
        """
        Dynamically loads all plugins in the plugin directory.
        Plugins must define:
            run(asset: dict) -> dict { "score": int, "reason": str }
        """
        if not self.plugin_dir.exists():
            return

        for file in os.listdir(self.plugin_dir):
            if file.startswith("_") or not file.endswith(".py"):
                continue

            module_name = file.replace(".py", "")
            module_path = f"atlastrace.scoring.plugins.{module_name}"

            module = importlib.import_module(module_path)

            if hasattr(module, "run"):
                self.plugins.append(module.run)

    def score_asset(self, asset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs all loaded plugins on a single asset.
        Returns combined total score and detailed breakdown.
        """
        results = []
        total_score = 0

        for plugin in self.plugins:
            output = plugin(asset)
            score = output.get("score", 0)
            reason = output.get("reason", "")

            results.append({
                "plugin": plugin.__module__.split(".")[-1],
                "score": score,
                "reason": reason,
            })

            total_score += score

        return {
            "ip": asset.get("ip"),
            "total_score": total_score,
            "breakdown": results,
        }
