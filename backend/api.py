from fastapi import FastAPI

from .schemas import NetworkInput, ThreatResponse
from .model_service import detect_threat


app = FastAPI(

    title="CyberGuard AI",

    description="AI Cybersecurity Threat Detection API",

    version="1.0"

)


@app.get("/")
def home():

    return {

        "message": "🛡 CyberGuard AI API Running"

    }



@app.post(
    "/detect",
    response_model=ThreatResponse
)
def detect(
    data: NetworkInput
):

    result = detect_threat(
        data.features
    )

    return result