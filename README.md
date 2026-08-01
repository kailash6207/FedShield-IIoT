S-Rank Federated IIoT System

Overview

A decentralized anomaly detection platform using Federated Learning.

Structure

backend/: FastAPI Aggregator for model averaging.

clients/: Edge nodes simulating local training.

frontend/: React-based observability dashboard.

Deployment

Start Backend: uvicorn backend.main:app --reload

Start Clients: python clients/edge_node.py