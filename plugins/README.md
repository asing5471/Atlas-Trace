# AtlasTrace Scoring Plugins

This folder contains modular scoring plugins used by the AtlasTrace **ScoringEngine**.  

Each plugin evaluates a specific aspect of an asset's security exposure. The scoring engine applies these plugins to generate a risk score for each asset in the network.

## Current Plugins

- **port_exposure.py**  
  Evaluates open ports and assigns risk based on known vulnerable or critical ports.

- **service_risk.py**  
  Assesses running services (e.g., HTTP, FTP, SSH) and scores based on potential security impact.

- **movement_potential.py**  
  Estimates how easily an asset could be leveraged for lateral movement within the network.

## Adding a New Plugin

1. Create a new Python file in the `plugins/` folder.  
2. Implement a `score(asset)` function that returns a numeric risk score.  
3. Update `engine.py` to automatically load and execute the new plugin.

## Notes

- Plugins are designed to be **independent**, **reusable**, and **modular**.  
- All scoring logic is encapsulated in the plugin to allow easy updates and extensions.  
