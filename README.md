# AtlasTrace

AtlasTrace is an agentless network topology mapper and exposure scoring tool. It discovers assets, builds a live map of network relationships, classifies device roles, and evaluates security risk through a modular scoring system. The tool provides a clear dashboard that highlights critical paths, vulnerable hosts, and areas that require attention.

---

## Features

### Network Discovery
- Performs active and passive scanning across specified subnets.
- Identifies hosts, reachable paths, open ports, and common services.
- Detects live routing behavior to outline layer 3 relationships.

### Topology Mapping
- Generates a real-time visual map of the environment.
- Shows connections between nodes, including switches, routers, hosts, and segments.
- Automatically updates as the network changes.

### Asset Classification
- Classifies assets by type using protocol behavior and service patterns.
- Supports categories like servers, workstations, IoT devices, appliances, and unknown hosts.
- Allows custom classification rules.

### Exposure Scoring
- Uses plugin modules to compute asset and network risk levels.
- Considers open port severity, service misconfigurations, external exposure, and movement potential.
- Supports custom scoring logic for specialized environments.

---
### Dashboard
- Presents topology, asset labels, and scores in a structured view.
- Allows filtering by severity, segment, role, or plugin category.
- Shows trending changes and new findings in real time.

---

## Architecture Overview

- **Scanner**  
  Handles active probes, passive capture, service fingerprinting, and reachability checks.

- **Topology Engine**  
  Builds adjacency graphs, detects patterns, and maintains live map state.

- **Classifier**  
  Assigns asset roles using heuristics, fingerprints, and protocol characteristics.

- **Scoring Plugins**  
  Modular scripts that analyze host data and output structured risk values.

- **Dashboard Backend**  
  Provides an API for topology, assets, scores, and time-based events.

- **Frontend Dashboard**  
  Displays the map, asset table, alerts, and risk distribution.

---

## Installation

```bash
git clone https://github.com/sokolov980/atlas-trace
cd atlas-trace
pip install -r requirements.txt
```

## Usage

```bash
atlastrace scan --range 192.168.0.0/24
atlastrace dashboard
```

---

## Example Workflow

**1.** Define the scan range or import a list of subnets.

**2.** Run the discovery engine to populate the topology.

**3.** Allow the classifier to apply automatic labels.

**4.** Enable scoring plugins to generate exposure results.

**5.** Open the dashboard to review the topology and risk map.

---

## Plugin System

- Add scoring modules in the plugins/ directory.

- Each plugin receives host data and emits a structured score.

- Plugins run independently to allow selective or combined analysis.

---

## Roadmap

- Layer 2 mapping with optional ARP and LLDP enrichment

- Historical topology playback

- Export to JSON, CSV, and GraphML

- Custom UI widgets for plugin results

- Integration with vulnerability databases for enriched scoring

---

