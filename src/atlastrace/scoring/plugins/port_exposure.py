def run(asset: dict) -> dict:
    """
    Scores an asset based on the number of open ports.
    More exposed ports suggest a broader attack surface.
    """
    ports = asset.get("open_ports", [])

    # Simple linear score: one point per port
    score = len(ports)

    return {
        "score": score,
        "reason": f"{len(ports)} exposed ports detected"
    }
