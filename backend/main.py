import fastapi
from pydantic import BaseModel
from typing import List
import numpy as np
from fastapi.middleware.cors import CORSMiddleware # 1. Import this

app = fastapi.FastAPI()

# 2. Add this middleware to allow communication with your dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# In a production environment, you would use Redis or a distributed database.
global_weights = np.random.rand(10)
client_updates = []

class WeightUpdate(BaseModel):
    client_id: str
    weights: List[float]
    sample_size: int

@app.post("/aggregate")
async def aggregate(update: WeightUpdate):
    client_updates.append(update)
    print(f"DEBUG: Current nodes in list: {len(client_updates)}") # Add this!
    if len(client_updates) >= 3:
        perform_fed_avg()
        return {"status": "Aggregation completed", "round": "success"}
    return {"status": "Pending", "updates_received": len(client_updates)}

# ... existing code ...
def perform_fed_avg():
    global global_weights, client_updates
        
    all_weights = np.array([u.weights for u in client_updates])
    
    # Calculate median along the column (axis 0)
    new_weights = np.median(all_weights, axis=0)
    
    global_weights = new_weights
    client_updates = [] 
    print(f"Robust Aggregation complete. Median weights applied: {global_weights[:3]}...")
    
@app.get("/")
def read_root():
    # Return current state for the dashboard
    # Let's detect if any client is sending malicious weights
    is_under_attack = any(max(u.weights) > 1.0 for u in client_updates)
    
    return {
        "status": "Online",
        "updates_count": len(client_updates),
        "global_weights": global_weights.tolist(),
        "attack_detected": is_under_attack # New flag for the UI
    }
