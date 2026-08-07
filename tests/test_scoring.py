import pytest
from atlastrace.scoring.engine import ScoringEngine

@pytest.fixture
def mock_config():
    return {}

@pytest.fixture
def sample_assets():
    return [{"ip": "192.168.1.1", "type": "host"}]

@pytest.fixture
def sample_topology():
    return {"192.168.1.1": []}

def test_scoring_engine(mock_config, sample_assets, sample_topology):
    engine = ScoringEngine(mock_config)
    scores = engine.run(sample_assets, sample_topology)
    assert isinstance(scores, list)
