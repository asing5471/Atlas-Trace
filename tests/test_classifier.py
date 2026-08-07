import pytest
from atlastrace.classifier.rules import RuleClassifier
from atlastrace.classifier.heuristics import HeuristicClassifier

@pytest.fixture
def sample_assets():
    return [{"ip": "192.168.1.1", "type": "host"}]

def test_rule_classifier(sample_assets):
    classifier = RuleClassifier()
    result = classifier.apply(sample_assets)
    assert isinstance(result, list)

def test_heuristic_classifier(sample_assets):
    classifier = HeuristicClassifier()
    result = classifier.refine(sample_assets)
    assert isinstance(result, list)
