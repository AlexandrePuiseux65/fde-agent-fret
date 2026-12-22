'''
    to launch: python3 -m pytest -q
'''

import json
from src.schemas_pydantic import RATE, BOOKINGS, EMAILS
import pytest
from pydantic import ValidationError

def test_rates_load():
    with open("data/rates.json", encoding="utf-8") as f:
        rates = [RATE(**r) for r in json.load(f)]
    assert len(rates) == 100

def test_rate_invalide():
    with pytest.raises(ValidationError):
        RATE(origin="cdg", destination="JFK", airline="AF", price_per_unit=-1)

def test_bookings_load():
    with open("data/bookings.json", encoding="utf-8") as f:
        rates = [BOOKINGS(**r) for r in json.load(f)]
    assert len(rates) == 100

def test_emails_load():
    with open("data/emails.json", encoding="utf-8") as f:
        rates = [EMAILS(**r) for r in json.load(f)]
    assert len(rates) == 100

def test_booking_ids_uniques():
    with open("data/bookings.json", encoding="utf-8") as f:
        ids = [b["booking_id"] for b in json.load(f)]
    assert len(ids) == len(set(ids))

def test_emails_pointent_vers_bookings_existants():
    with open("data/bookings.json", encoding="utf-8") as f:
        ids = {b["booking_id"] for b in json.load(f)}
    with open("data/emails.json", encoding="utf-8") as f:
        emails = json.load(f)
    for e in emails:
        if e["booking_id"] is not None:
            assert e["booking_id"] in ids