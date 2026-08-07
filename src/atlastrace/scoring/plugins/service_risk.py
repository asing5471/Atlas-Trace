HIGH_RISK_PORTS = {
    21,    # FTP
    23,    # Telnet
    445,   # SMB
    3389,  # RDP
    5900,  # VNC
}

def run(asset: dict) -> dict:
    """
    Scores based on high-risk services historically associated
    with critical vulnerabilities or weak defaults.
    """
    ports = set(asset.get("open_ports", []))
    risky = ports.intersection(HIGH_RISK_PORTS)

    score = len(risky) * 5  # Weighted more heavily than general exposure

    return {
        "score": score,
        "reason": f"High-risk services detected on ports: {sorted(risky)}"
                  if risky else "No high-risk services detected"
    }
