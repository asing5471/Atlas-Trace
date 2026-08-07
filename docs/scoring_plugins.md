# Scoring Plugins

AtlasTrace scoring is modular, using **plugins** to evaluate different risk dimensions for each asset.

## Current Plugins

1. **Port Exposure**
   - Checks open ports against known critical ports
   - Assigns numeric risk based on severity

2. **Service Risk**
   - Evaluates running services (SSH, FTP, HTTP)
   - Scores based on service-specific vulnerabilities

3. **Movement Potential**
   - Estimates likelihood of lateral movement
   - Considers connectivity and access paths

## Plugin Integration

- Plugins are executed by `ScoringEngine`
- Scores are combined into a single risk score per asset
- Adding new plugins only requires implementing a `score(asset)` function
