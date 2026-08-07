"""
Main entry point for AtlasTrace.
Orchestrates scanning, topology building, classification, and scoring.
"""

from atlastrace.config import load_config
from atlastrace.scanner.active_scan import ActiveScanner
from atlastrace.scanner.passive_scan import PassiveScanner
from atlastrace.scanner.fingerprint import Fingerprinter
from atlastrace.topology.graph_builder import GraphBuilder
from atlastrace.classifier.rules import RuleClassifier
from atlastrace.classifier.heuristics import HeuristicClassifier
from atlastrace.scoring.engine import ScoringEngine


def run_pipeline(config_path: str):
    config = load_config(config_path)

    active_scanner = ActiveScanner(config)
    passive_scanner = PassiveScanner(config)
    fingerprinter = Fingerprinter()

    active_results = active_scanner.scan()
    passive_results = passive_scanner.capture()
    fingerprints = fingerprinter.apply(active_results)

    merged_assets = active_scanner.merge_results(passive_results)
    merged_assets = fingerprinter.merge_fingerprints(merged_assets, fingerprints)

    topo_builder = GraphBuilder()
    topology = topo_builder.build(merged_assets)

    rule_classifier = RuleClassifier()
    heuristic_classifier = HeuristicClassifier()

    classified_assets = rule_classifier.apply(merged_assets)
    classified_assets = heuristic_classifier.refine(classified_assets)

    scorer = ScoringEngine(config)
    risk_scores = scorer.run(classified_assets, topology)

    return {
        "assets": classified_assets,
        "topology": topology,
        "scores": risk_scores
    }


def main():
    run_pipeline("config.yaml")


if __name__ == "__main__":
    main()
