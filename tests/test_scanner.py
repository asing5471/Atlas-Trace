import pytest
from atlastrace.scanner.active_scan import ActiveScanner
from atlastrace.scanner.passive_scan import PassiveScanner
from atlastrace.scanner.fingerprint import Fingerprinter

@pytest.fixture
def mock_config():
    return {"network_range": ["192.168.1.0/24"]}

def test_active_scan(mock_config):
    scanner = ActiveScanner(mock_config)
    results = scanner.scan()
    assert isinstance(results, list)

def test_passive_scan(mock_config):
    scanner = PassiveScanner(mock_config)
    results = scanner.capture()
    assert isinstance(results, list)

def test_fingerprint_merge(mock_config):
    active = ActiveScanner(mock_config)
    fingerprint = Fingerprinter()
    active_results = active.scan()
    fingerprints = fingerprint.apply(active_results)
    merged = fingerprint.merge_fingerprints(active_results, fingerprints)
    assert isinstance(merged, list)
