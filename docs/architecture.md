# AtlasTrace Architecture

AtlasTrace is designed as a modular, agentless network mapping and risk scoring tool. Its architecture includes the following core components:

1. **Scanner**
   - Active scanning (ping, port scan)
   - Passive scanning (traffic capture)
   - Fingerprinting of hosts and services

2. **Topology**
   - GraphBuilder constructs network topology
   - L2 and L3 mapping modules support physical and logical network visualization

3. **Classifier**
   - Rules-based classification
   - Heuristics for asset type refinement

4. **Scoring**
   - Core engine applies plugins
   - Generates exposure/risk scores per asset

5. **Dashboard**
   - REST API for frontend consumption
   - Frontend built in SvelteKit for Topology, Assets, and Risk views
