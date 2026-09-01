from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.models import GrowthRequest
from app.services.growth_service import GrowthService

app = FastAPI()

origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
    "http://10.74.1.41:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "OMS Growth API funcionando"
    }

@app.post("/calculate")
def calculate(data: GrowthRequest):
    service = GrowthService()
    result = service.calculate(data)

    return {
        "status": "success",
        "data": data.model_dump(),
	"results": result
    }