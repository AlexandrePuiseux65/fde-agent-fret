from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Literal

class RATE(BaseModel):
    origin: str
    destination: str
    airline: str
    price_per_unit: float

    @field_validator("origin", "destination")
    @classmethod
    def code_airport(cls, v :str):
        if len(v) != 3 or not v.isupper():
            raise ValueError("Error: the expected value is 3 uppercases letters.")
        return v

    @field_validator("price_per_unit")
    @classmethod
    def positif(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Error: the expected value need to be positive.")
        return v

class BOOKINGS(BaseModel):
    booking_id: int
    shipper: str
    origin: str
    destination: str
    category: str
    product: str
    weight: int
    status: Literal['Ready', 'N/A', 'Not_Ready']
    
    @field_validator("origin", "destination")
    @classmethod
    def code_airport(cls, v :str):
        if len(v) != 3 or not v.isupper():
            raise ValueError("Error: the expected value is 3 uppercases letters.")
        return v
    
    @field_validator("booking_id", "weight")
    @classmethod
    def positif(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("Error: the expected value need to be positive.")
        return v

class EMAILS(BaseModel):
    email_id: int
    booking_id: int | None = None
    text: str
    expected_action: Literal["quote_request", "booking_change", "claim"]

    @field_validator("email_id")
    @classmethod
    def positif(cls, v: int) -> int:
        if v < 0:
            raise ValueError("Error: email_id must be zero or positive.")
        return v

if __name__ == "__main__":
    RATE(origin="CDG", destination="JFK", airline="Air France", price_per_unit="3.5")
    RATE(origin="cdg", destination="JFK", airline="Air France", price_per_unit=3.5)