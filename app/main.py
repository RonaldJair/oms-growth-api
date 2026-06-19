from fastapi import FastAPI
from app.models import GrowthRequest
from app.services.growth_service import GrowthService

app = FastAPI()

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