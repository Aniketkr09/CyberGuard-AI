from pydantic import BaseModel


class NetworkInput(BaseModel):

    features: list[float]


class ThreatResponse(BaseModel):

    attack_type: str

    confidence: str

    risk_level: str