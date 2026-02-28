from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ZenQ Smart Traffic API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DisruptionData(BaseModel):
    type: str
    severity: str
    location: str

@app.get("/")
def read_root():
    return {"message": "ZenQ Smart Traffic API is running"}

@app.post("/add-disruption")
def add_disruption(data: DisruptionData):
    # Basic prediction logic
    severity_map = {
        "low": {"congestion": "Low", "delay": "5 minutes"},
        "medium": {"congestion": "Medium", "delay": "10 minutes"},
        "high": {"congestion": "High", "delay": "20 minutes"}
    }
    
    type_map = {
        "accident": {"diversion": "Use Emergency Route B"},
        "convoy": {"diversion": "Use Alternate Road A"},
        "construction": {"diversion": "Use Detour Road C"},
        "weather": {"diversion": "Use Covered Highway D"}
    }
    
    prediction = severity_map.get(data.severity.lower(), severity_map["medium"])
    diversion = type_map.get(data.type.lower(), {"diversion": "Use Main Alternative"})
    
    return {
        "type": data.type,
        "location": data.location,
        "predicted_congestion": prediction["congestion"],
        "estimated_delay": prediction["delay"],
        "suggested_diversion": diversion["diversion"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
