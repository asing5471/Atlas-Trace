import pytest
from atlastrace.dashboard.api import DashboardAPI

@pytest.fixture
def dashboard():
    return DashboardAPI()

def test_update_and_snapshot(dashboard):
    assets = [{"ip": "1.1.1.1"}]
    topology = {"1.1.1.1": []}
    scores = [{"asset": "1.1.1.1", "score": 5}]
    dashboard.update(assets, topology, scores)
    snapshot = dashboard.snapshot()
    assert snapshot["assets"] == assets
    assert snapshot["topology"] == topology
    assert snapshot["scores"] == scores

def test_individual_getters(dashboard):
    dashboard.update([{"ip": "2.2.2.2"}], {"2.2.2.2": []}, [{"asset": "2.2.2.2", "score": 3}])
    assert dashboard.get_assets() == [{"ip": "2.2.2.2"}]
    assert dashboard.get_topology() == {"2.2.2.2": []}
    assert dashboard.get_scores() == [{"asset": "2.2.2.2", "score": 3}]
