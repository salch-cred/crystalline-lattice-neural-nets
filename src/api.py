from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.model import CrystallineNet
app = FastAPI()
crystal = CrystallineNet()
class WaveData(BaseModel):
    wave: List[float]
@app.post("/propagate")
def propagate(data: WaveData):
    import numpy as np
    res = crystal.phonon_propagate(np.array(data.wave))
    return {"propagated": res.tolist()}