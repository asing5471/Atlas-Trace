import pytest
from atlastrace.topology.graph_builder import GraphBuilder

def test_graph_builder_empty():
    builder = GraphBuilder()
    result = builder.build([])
    assert isinstance(result, dict)
    assert result == {}

def test_graph_builder_sample():
    builder = GraphBuilder()
    assets = [{"ip": "192.168.1.1"}, {"ip": "192.168.1.2"}]
    topology = builder.build(assets)
    assert isinstance(topology, dict)
    assert "192.168.1.1" in topology or "192.168.1.2" in topology
