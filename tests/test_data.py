import json
from src.schemas_pydantic import RATE, BOOKINGS, EMAILS

def test_rates_load():
    with open("data/rates.json", encoding="utf-8") as f:
        rates = [RATE(**r) for r in json.load(f)]
    assert len(rates) == 100