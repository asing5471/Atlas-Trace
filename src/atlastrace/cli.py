"""
Command line interface for AtlasTrace.

Provides entry points for scanning, launching the dashboard,
and loading configuration. Uses Click for structured commands.
"""

import click
from .config import load_config
from .scanner.active_scan import run_active_scan
from .scanner.passive_scan import run_passive_capture
from .topology.graph_builder import build_topology_graph
from .scoring.engine import run_scoring_plugins
from .dashboard.server import start_dashboard


@click.group()
def main():
    """AtlasTrace command group."""
    pass


@main.command()
@click.option("--config", "-c", help="Path to config file (JSON or YAML).")
def scan(config):
    """
    Execute a full scan:
    - Load configuration
    - Perform active and passive scanning
    - Build network topology
    - Run scoring plugins
    """
    cfg = load_config(config)

    click.echo("Starting scan using configuration.")
    results = {}

    if cfg.scan.enable_active:
        click.echo("Running active scan.")
        results["active"] = run_active_scan(cfg.scan.targets, cfg.scan.timeout, cfg.scan.max_threads)

    if cfg.scan.enable_passive:
        click.echo("Running passive capture.")
        results["passive"] = run_passive_capture()

    click.echo("Building topology graph.")
    topology = build_topology_graph(results)

    click.echo("Running scoring plugins.")
    scoring = run_scoring_plugins(topology, cfg.plugins)

    click.echo("Scan complete.")
    return scoring


@main.command()
@click.option("--config", "-c", help="Path to config file (JSON or YAML).")
def dashboard(config):
    """
    Start the AtlasTrace dashboard API server.
    """
    cfg = load_config(config)
    click.echo(f"Starting dashboard at {cfg.dashboard.host}:{cfg.dashboard.port}")
    start_dashboard(cfg.dashboard.host, cfg.dashboard.port, cfg.dashboard.reload)
