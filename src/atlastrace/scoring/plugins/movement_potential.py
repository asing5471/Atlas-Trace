def run(asset: dict) -> dict:
    """
    Estimates lateral movement potential based on service diversity.
    A broader range of accessible services indicates more pivot paths.
    """
    ports = asset.get("open_ports", [])
    unique_services = len(ports)

    # Basic heuristic: more open ports increases movement options
    score = min(unique_services * 2, 20)

    return {
        "score": score,
        "reason": "Service diversity suggests movement potential"
                  if unique_services > 3
                  else "Limited service diversity"
    }
