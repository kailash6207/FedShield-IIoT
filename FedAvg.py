import fastapi
from pydantic import BaseModel
from typing import List
import numpy as np

app = fastapi.FastAPI()

# In production, use Redis or a distributed DB
global_weights = np.random.rand(10)
client_updates = []

class WeightUpdate(BaseModel):
    client_id: str
    weights: List[float]
    sample_size: int

@app.post("/aggregate")
async def aggregate(update: WeightUpdate):
    """
    Receives local updates from Edge Nodes and performs FedAvg.
    """
    client_updates.append(update)
    
    # Trigger FedAvg when we have updates from 3+ nodes
    if len(client_updates) >= 3:
        perform_fed_avg()
        return {"status": "Aggregation completed", "round": "success"}
    
    return {"status": "Pending", "updates_received": len(client_updates)}

def perform_fed_avg():
    global global_weights, client_updates
    
    # FedAvg: W_new = sum(n_k * w_k) / sum(n_k)
    total_samples = sum([u.sample_size for u in client_updates])
    new_weights = np.zeros_like(global_weights)
    
    for update in client_updates:
        weight_factor = update.sample_size / total_samples
        new_weights += weight_factor * np.array(update.weights)
        
    global_weights = new_weights
    client_updates = [] # Reset round
    print(f"Global model updated. New weights: {global_weights[:3]}...")