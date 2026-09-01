# 🛡️ FedShield-IIoT

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

> **A secure, real-time Federated Learning engine for Industrial IoT (IIoT).**  
> FedShield-IIoT pairs **Local Differential Privacy (LDP)** on edge nodes with **Byzantine-Robust Coordinate-Wise Median Aggregation** on the central server to nullify model poisoning attacks and data reconstruction risks across mission-critical industrial sensor networks.

---

## 📑 Table of Contents
- [🚀 Key Features](#-key-features)
- [🏗️ System Architecture](#️-system-architecture)
- [🔄 Processing Workflow & Diagrams](#-processing-workflow--diagrams)
  - [1. Federated Learning & Security Defense Flowchart](#1-federated-learning--security-defense-flowchart)
  - [2. Multi-Node Aggregation Sequence](#2-multi-node-aggregation-sequence)
  - [3. Deep-Dive Workflow & Mathematical Defense](#3-deep-dive-workflow--mathematical-defense)
- [🛠️ Tech Stack](#️-tech-stack)
- [🔌 API Reference](#-api-reference)
- [📂 Project Structure](#-project-structure)
- [💻 Quickstart & Simulation Guide](#-quickstart--simulation-guide)
  - [Prerequisites](#prerequisites)
  - [1. Environment Setup](#1-environment-setup)
  - [2. Start the Central Aggregator](#2-start-the-central-aggregator)
  - [3. Launch Multiple Edge Nodes](#3-launch-multiple-edge-nodes)
  - [4. Launch the Live Observability Dashboard](#4-launch-the-live-observability-dashboard)
  - [5. Test Adversarial Weight Injection](#5-test-adversarial-weight-injection)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)

---

## 🚀 Key Features

* **🛡️ Byzantine-Robust Median Aggregation:** Replaces naive weighted average (`FedAvg`) with coordinate-wise median aggregation, guaranteeing immunity against rogue edge clients injecting extreme adversarial weights or data poisoning vectors.
* **🔒 Local Differential Privacy (LDP):** Edge sensors add calibrated Laplacian perturbation noise ($\text{Scale} = 1/\epsilon$) to model gradients before transmission, preventing membership inference and raw sensory reconstruction.
* **⚡ Asynchronous Multi-Client Federation:** Scalable edge architecture supporting dynamic node discovery, local training simulation, and round-based consensus triggers.
* **📊 Real-Time Observability Dashboard:** Live telemetry UI built with Tailwind CSS and Chart.js displaying connected edge nodes, real-time sync status, live global model weight vectors, and an active security audit log.
* **🧪 Interactive Attack Simulation:** One-click adversarial weight injection tool allowing developers and researchers to benchmark defense mechanisms against malicious gradient tampering.
* **🚀 Lightweight High-Throughput REST Gateway:** Powered by FastAPI and Uvicorn with full CORS support for browser-based monitoring and microservice integration.

---

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph Edge_Tier ["🏭 Industrial Edge Tier (Sensor Nodes)"]
        Node1["Edge Node 1 (Vibration Sensor)<br/>• Local Sensor Stream Training<br/>• Laplace LDP Noise Injection (ε=1.5)"]
        Node2["Edge Node 2 (Thermal Sensor)<br/>• Local Sensor Stream Training<br/>• Laplace LDP Noise Injection (ε=1.5)"]
        Node3["Edge Node 3 (Pressure Sensor)<br/>• Local Sensor Stream Training<br/>• Laplace LDP Noise Injection (ε=1.5)"]
        MalNode["Adversarial Node (Poisoning)<br/>• Injects Outlier Weights (> 1.0)"]
    end

    subgraph Central_Gateway ["🚀 Central Aggregator (FastAPI Gateway)"]
        API["POST /aggregate & GET / Root State"]
        Buffer["Client Update Pool (Round Buffer)"]
        ThreatDetector["Threat Inspection Engine<br/>• Detects Outlier Weights (> 1.0)"]
        MedianEngine["Robust Coordinate-Wise Median Aggregator<br/>• W_global = median(W_clients, axis=0)"]
    end

    subgraph Dashboard_Tier ["🖥️ Observability & Telemetry UI"]
        WebUI["Live Security Dashboard (Chart.js + Tailwind)"]
        TelemetryChart["Real-time Node Telemetry Stream"]
        WeightsMatrix["Live Global Weight Vector Monitor"]
        AuditLog["Security Incident & Defense Audit Feed"]
    end

    Node1 -->|"POST /aggregate (Secured Weights)"| API
    Node2 -->|"POST /aggregate (Secured Weights)"| API
    Node3 -->|"POST /aggregate (Secured Weights)"| API
    MalNode -.->|"POST /aggregate (Poisoned Gradient)"| API

    API --> Buffer
    Buffer --> ThreatDetector
    ThreatDetector --> MedianEngine
    MedianEngine -->|"Updated Global Model Vector"| Buffer

    API -->|"JSON State Polling (Every 2s)"| WebUI
    WebUI --> TelemetryChart
    WebUI --> WeightsMatrix
    WebUI --> AuditLog
```

---

## 🔄 Processing Workflow & Diagrams

### 1. Federated Learning & Security Defense Flowchart

```mermaid
flowchart TD
    Start([Edge Sensor Reads Telemetry]) --> LocalTrain["Local Edge Training: w_local = w_prev + noise"]
    LocalTrain --> LDP["Apply Local Differential Privacy (Laplacian Noise Scale = 1/ε)"]
    LDP --> Transmit["POST /aggregate with Client ID, Secured Weights, Sample Size"]
    Transmit --> ServerReceive["Central Aggregator Appends Update to Round Pool"]
    
    ServerReceive --> CheckThreshold{"Round Pool Size >= 3?"}
    CheckThreshold -->|"No"| Pending["Status: Pending (Wait for Peer Nodes)"]
    
    CheckThreshold -->|"Yes"| ThreatScan{"Threat Analysis: Any Weight > 1.0?"}
    ThreatScan -->|"Malicious Outliers Found"| FlagAttack["Trigger Attack Warning in Audit Log"]
    ThreatScan -->|"Normal Gradients"| NormalLog["Log Clean Consensus Round"]
    
    FlagAttack --> RobustMedian["Execute Robust Coordinate-Wise Median Aggregation"]
    NormalLog --> RobustMedian
    
    RobustMedian --> UpdateGlobal["Global Weights = np.median(all_weights, axis=0)"]
    UpdateGlobal --> ResetPool["Reset Round Buffer (client_updates = [])"]
    ResetPool --> Broadcast["Broadcast New Global Weights & Refresh UI Dashboard"]
    Broadcast --> End([Consensus Round Complete])
```

---

### 2. Multi-Node Aggregation Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Sensor1 as Edge Node 1
    actor Sensor2 as Edge Node 2
    actor Sensor3 as Edge Node 3
    participant Aggregator as FastAPI Central Server
    participant Dashboard as Telemetry Dashboard (UI)

    Sensor1->>Sensor1: Train locally + Perturb via Laplace LDP
    Sensor1->>Aggregator: POST /aggregate (weights_1, n=240)
    Aggregator-->>Sensor1: 200 OK {"status": "Pending", "updates_received": 1}

    Sensor2->>Sensor2: Train locally + Perturb via Laplace LDP
    Sensor2->>Aggregator: POST /aggregate (weights_2, n=310)
    Aggregator-->>Sensor2: 200 OK {"status": "Pending", "updates_received": 2}

    Sensor3->>Sensor3: Train locally + Perturb via Laplace LDP
    Sensor3->>Aggregator: POST /aggregate (weights_3, n=180)
    
    Note over Aggregator: Quorum reached (3/3 nodes)
    Aggregator->>Aggregator: Scan for malicious outliers
    Aggregator->>Aggregator: Compute coordinate-wise median: np.median(W, axis=0)
    Aggregator->>Aggregator: Overwrite global_weights & purge round buffer
    Aggregator-->>Sensor3: 200 OK {"status": "Aggregation completed", "round": "success"}

    Dashboard->>Aggregator: GET / (Auto-polling every 2s)
    Aggregator-->>Dashboard: 200 OK (global_weights, node_count, attack_detected)
    Dashboard->>Dashboard: Update telemetry chart, weights vector & audit logs
```

---

### 3. Deep-Dive Workflow & Mathematical Defense

#### Phase 1: Local Training & Differential Privacy Perturbation
Each industrial edge node $k$ trains an anomaly detection model on its local sensor time-series data without transmitting raw observations to the cloud. To eliminate reconstruction attacks:
$$\tilde{w}_k = w_k + \text{Laplace}\left(0, \frac{1}{\epsilon}\right)$$
Where $\epsilon$ represents the privacy budget (configured to $\epsilon = 1.5$). Higher $\epsilon$ yields tighter precision, while lower $\epsilon$ enhances privacy guarantees against gradient inversion attacks.

#### Phase 2: Byzantine-Robust Median Aggregation
In conventional Federated Averaging (`FedAvg`), a single rogue node transmitting extreme weights (e.g. $w_{\text{malicious}} = 1000.0$) corrupts the global model average:
$$W_{\text{FedAvg}} = \sum_{k=1}^K \frac{n_k}{N} w_k \quad \implies \quad \text{Vulnerable to Poisoning}$$

**FedShield-IIoT** resolves this vulnerability through **Coordinate-Wise Median Aggregation**:
$$W_{\text{FedShield}}^{(j)} = \text{median}\left( w_1^{(j)}, w_2^{(j)}, \dots, w_K^{(j)} \right)$$
Even if an attacker compromises up to $\lfloor \frac{K-1}{2} \rfloor$ edge nodes, the median operator completely discards extreme outlier perturbations, maintaining model convergence.

#### Phase 3: Continuous Observability & Incident Auditing
The web dashboard continuously polls the central aggregator (`GET /` every 2000ms). If any gradient vector contains unnormalized spikes ($w_j > 1.0$), `attack_detected` activates, triggering immediate threat notifications in the Security Audit feed while the median aggregator neutralizes the payload in the background.

---

## 🛠️ Tech Stack

| Domain | Technology | Description |
| :--- | :--- | :--- |
| **Central Backend** | Python 3.10+, FastAPI | High-performance asynchronous REST API aggregator |
| **Server Engine** | Uvicorn | Lightning-fast ASGI web server |
| **Mathematical Core** | NumPy | High-speed vectorized matrix operations & median aggregation |
| **Edge Privacy** | Laplace Distribution (NumPy) | Local Differential Privacy noise calibration |
| **Observability UI** | HTML5, Tailwind CSS | Real-time dark-themed monitoring interface |
| **Data Visualization** | Chart.js | Dynamic real-time node telemetry stream charts |
| **Client Protocol** | Requests / HTTP REST | Lightweight edge node communication protocol |

---

## 🔌 API Reference

### 1. Submit Local Model Update
`POST /aggregate`  
Dispatched by edge sensor nodes to deliver perturbed local model weights.

* **Content-Type:** `application/json`
* **Request Body:**
```json
{
  "client_id": "sensor_vibration_01",
  "weights": [0.421, 0.189, 0.763, 0.512, 0.098, 0.884, 0.312, 0.654, 0.441, 0.902],
  "sample_size": 250
}
```
* **Response (Consensus Incomplete - 200 OK):**
```json
{
  "status": "Pending",
  "updates_received": 1
}
```
* **Response (Consensus Quorum Reached - 200 OK):**
```json
{
  "status": "Aggregation completed",
  "round": "success"
}
```

---

### 2. Query Aggregator State & Health
`GET /`  
Polled by the dashboard to retrieve telemetry, live weights, and threat status.

* **Response (200 OK):**
```json
{
  "status": "Online",
  "updates_count": 2,
  "global_weights": [0.418, 0.201, 0.755, 0.509, 0.105, 0.871, 0.320, 0.648, 0.439, 0.899],
  "attack_detected": false
}
```

---

## 📂 Project Structure

```
FedShield-IIoT/
├── README.md                          # Comprehensive project documentation
├── requirements.txt                   # Python core dependencies
├── FedAvg.py                          # Baseline weighted-average reference model
├── backend/                           # Central Aggregator Gateway
│   └── main.py                        # FastAPI server with robust median aggregation
├── clients/                           # Edge Sensor Simulation
│   └── client1.py                     # EdgeNode class with Local Differential Privacy
└── frontend/                          # Observability Dashboard & Simulation
    ├── dashboard.html                 # Live Tailwind + Chart.js telemetry monitor
    ├── iiot_simulation_engine.html    # Standalone interactive browser simulation
    └── src/
        └── App.jsx                    # React-based monitoring dashboard component
```

---

## 💻 Quickstart & Simulation Guide

### Prerequisites
- **Python 3.10+**
- Modern Web Browser (Chrome, Firefox, Edge)

---

### 1. Environment Setup

```bash
# Clone the repository
git clone https://github.com/kailash6207/FedShield-IIoT.git
cd FedShield-IIoT

# Create and activate virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

### 2. Start the Central Aggregator

```bash
uvicorn backend.main:app --reload --port 8000
```
> Server running at: `http://localhost:8000`  
> Interactive OpenAPI documentation at: `http://localhost:8000/docs`

---

### 3. Launch Multiple Edge Nodes

Open three separate terminal windows to simulate active factory floor sensors:

```bash
# Terminal 1: Vibration Sensor
python clients/client1.py sensor_vibration_01

# Terminal 2: Thermal Sensor
python clients/client1.py sensor_thermal_02

# Terminal 3: Pressure Sensor
python clients/client1.py sensor_pressure_03
```
> Each node trains locally, injects Laplacian Differential Privacy noise, and syncs every 5 seconds.

---

### 4. Launch the Live Observability Dashboard

Simply open `frontend/dashboard.html` in your web browser, or serve it via Python:

```bash
# From the project root
python -m http.server 3000
```
> Open your browser to: `http://localhost:3000/frontend/dashboard.html`

---

### 5. Test Adversarial Weight Injection

1. On the live dashboard, click the red **"Inject Malicious Weights"** button.
2. Observe the **Security Audit Log** flagging incoming poisoned weights ($> 1.0$).
3. Notice how the **Global Model Weights Matrix** remains completely stable, as coordinate-wise median aggregation filters out the attack vector automatically.

---

## 🤝 Contributing

Contributions are welcome!
1. Fork the repo (`git checkout -b feature/NewFeature`)
2. Commit your changes (`git commit -m 'feat: Add NewFeature'`)
3. Push to branch (`git push origin feature/NewFeature`)
4. Open a Pull Request

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for details.

---

<div align="center">
  <sub>Built with ❤️ by <a href="https://github.com/kailash6207">Kailash N H</a></sub>
</div>
