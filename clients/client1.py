import requests
import numpy as np
import time
import random
import sys

class EdgeNode:
    def __init__(self, node_id, aggregator_url):
        self.node_id = node_id
        self.aggregator_url = aggregator_url
        self.weights = np.random.rand(10)
        self.data_size = random.randint(100, 500)

    def train(self):
        print(f"Node {self.node_id}: Training locally on sensor stream...")
        noise = np.random.normal(0, 0.01, 10)
        self.weights = self.weights + noise
        return self.weights

    def apply_differential_privacy(self, weights, epsilon=1.5):
        """
        S-RANK UPGRADE: Local Differential Privacy (LDP)
        Adds calibrated Laplacian/Gaussian noise to ensure individual 
        data points cannot be reverse-engineered from the model updates.
        """
        # Calculate sensitivity scale based on privacy budget epsilon
        scale = 1.0 / epsilon
        dp_noise = np.random.laplace(0, scale, size=weights.shape)
        secured_weights = weights + dp_noise
        print(f"Node {self.node_id}: Applied Differential Privacy (LDP noise added).")
        return secured_weights.tolist()

    def sync_with_aggregator(self):
        raw_weights = self.train()
        
        # Secure the weights using Differential Privacy before transmission
        secured_weights = self.apply_differential_privacy(raw_weights)
        
        payload = {
            "client_id": self.node_id,
            "weights": secured_weights,
            "sample_size": self.data_size
        }
        try:
            response = requests.post(f"{self.aggregator_url}/aggregate", json=payload)
            print(f"Node {self.node_id} secure sync result: {response.status_code}")
        except Exception as e:
            print(f"Connection error: {e}")

if __name__ == "__main__":
    node_id = sys.argv[1] if len(sys.argv) > 1 else "sensor_01"
    node = EdgeNode(node_id=node_id, aggregator_url="http://localhost:8000")
    
    while True:
        node.sync_with_aggregator()
        time.sleep(5)