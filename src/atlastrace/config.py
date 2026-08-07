"""
Configuration loader for AtlasTrace.

Loads settings from:
1. A provided config file (JSON or YAML)
2. Environment variables
3. Project defaults

Validation is done via Pydantic for predictable behavior.
"""

import os
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError


class ScanConfig(BaseModel):
    targets: list[str] = Field(default_factory=list)
    timeout: int = 3000
    max_threads: int = 100
    enable_passive: bool = True
    enable_active: bool = True


class DashboardConfig(BaseModel):
    host: str = "127.0.0.1"
    port: int = 8080
    reload: bool = False


class PluginConfig(BaseModel):
    plugin_dir: str = "plugins"
    enabled: list[str] = Field(default_factory=list)


class AtlasTraceConfig(BaseModel):
    scan: ScanConfig = ScanConfig()
    dashboard: DashboardConfig = DashboardConfig()
    plugins: PluginConfig = PluginConfig()


def load_from_file(path: Path) -> dict:
    """
    Load JSON or YAML configuration from disk.
    """
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    if path.suffix.lower() == ".json":
        import json
        with open(path, "r") as f:
            return json.load(f)

    if path.suffix.lower() in (".yaml", ".yml"):
        import yaml
        with open(path, "r") as f:
            return yaml.safe_load(f)

    raise ValueError("Unsupported config format. Use JSON or YAML.")


def load_from_env() -> dict:
    """
    Read supported environment variables and convert them
    into partial config overrides.
    """
    env_cfg = {}

    targets = os.getenv("AT_TARGETS")
    if targets:
        env_cfg.setdefault("scan", {})["targets"] = targets.split(",")

    port = os.getenv("AT_DASHBOARD_PORT")
    if port:
        env_cfg.setdefault("dashboard", {})["port"] = int(port)

    host = os.getenv("AT_DASHBOARD_HOST")
    if host:
        env_cfg.setdefault("dashboard", {})["host"] = host

    return env_cfg


def load_config(config_path: str | None = None) -> AtlasTraceConfig:
    """
    Load configuration from file or environment variables,
    apply validation, and return a usable config object.
    """
    base_cfg = {}

    if config_path:
        path = Path(config_path)
        file_cfg = load_from_file(path)
        base_cfg.update(file_cfg)

    env_cfg = load_from_env()

    # Environment overrides take precedence.
    for section, values in env_cfg.items():
        base_cfg.setdefault(section, {}).update(values)

    try:
        return AtlasTraceConfig(**base_cfg)
    except ValidationError as e:
        raise ValueError(f"Invalid configuration: {e}")


__all__ = ["AtlasTraceConfig", "load_config"]
