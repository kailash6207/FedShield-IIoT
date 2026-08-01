# FedShield-IIoT 🛡️🤖
> A secure, decentralized Federated Learning engine for Industrial IoT (IIoT) featuring robust median aggregation, client-side differential privacy, and real-time security observability.

---

## 🚀 Overview
**FedShield-IIoT** is designed to solve critical security and data-privacy challenges in industrial environments. Traditional centralized training exposes sensitive operational telemetry. This project implements a **Zero-Trust Federated Learning architecture** where edge nodes train locally on sensor streams, mask their updates using **Local Differential Privacy (LDP)**, and safely aggregate models via a FastAPI backend while mitigating Byzantine data-poisoning attacks.

---

## 🛠️ Key Features
* **Zero-Trust Client Security:** Edge nodes inject calibrated Laplacian/Gaussian noise locally before transmission to prevent reverse-engineering of raw industrial telemetry.
* **Robust Aggregation Engine:** Employs coordinate-wise median aggregation instead of simple averaging to naturally isolate and neutralize malicious model updates.
* **Real-Time Threat Detection:** Detects data-poisoning and anomaly injection attempts instantly on the control plane.
* **Live Observability Dashboard:** A high-performance Tailwind CSS & Chart.js control center tracking live node streams, global weights vectors, and security audit logs.

---

## 📂 Project Structure

```text
FedShield-IIoT/
│
├── backend/
│   └── main.py          # FastAPI server handling global aggregation & anomaly checks
├── clients/
│   └── client1.py       # Simulated IIoT edge nodes with local training & LDP
├── frontend/
│   └── src/             # Dashboard source components
├── dashboard.html       # Enterprise-grade control center UI
├── FedAvg.py            # Federated averaging and robust math modules
└── requirements.txt     # Python dependencies
⚙️ Getting Started & Local Setup
1. Clone the Repository
Bash
git clone [https://github.com/kailash6207/FedShield-IIoT.git](https://github.com/kailash6207/FedShield-IIoT.git)
cd FedShield-IIoT
2. Install Dependencies
Bash
pip install -r requirements.txt
3. Run the Global Aggregator Backend
Start the FastAPI server on port 8000:

Bash
uvicorn backend.main:app --reload
4. Launch Edge Client Nodes
Open separate terminal windows for each sensor node to simulate decentralized edge training:

Bash
python clients/client1.py sensor_01
python clients/client1.py sensor_02
python clients/client1.py sensor_03
5. Access the Live Dashboard
Open dashboard.html directly in your web browser to monitor real-time telemetry, live model weight vectors, and security audit logs.

👨‍💻 Author
Kailash N H

VIT Chennai University

GitHub Profile


---

### How to push this update to GitHub:
Run these commands in your VS Code terminal:
```bash
git add README.md
git commit -m "Docs: upgrade README to a professional enterprise template"
git push origin main
