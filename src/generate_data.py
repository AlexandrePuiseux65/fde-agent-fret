import json
import random
import os

#### LIST OF DATA ####

european_airports = [
    "LHR", "IST", "CDG", "AMS", "MAD", "FRA", "BCN", "FCO", "MUC", "LGW",
    "DUB", "LIS", "ZRH", "VIE", "CPH", "ATH", "MXP", "BRU", "WAW", "OSL", "HEL"
]

european_airlines = [
    "Ryanair", "Lufthansa", "easyJet", "Turkish Airlines", "Air France",
    "British Airways", "KLM", "Wizz Air", "Iberia", "SAS", "SWISS",
    "ITA Airways", "Vueling", "TAP Air Portugal", "Aer Lingus",
    "Austrian Airlines", "Finnair", "LOT Polish Airlines",
    "Aegean Airlines", "Brussels Airlines", "Norwegian Air Shuttle",
    "Air Europa", "Eurowings", "Jet2", "Pegasus Airlines",
]

air_freight_catalog = {
    "Electronics & High-Tech": [
        "Smartphones",
        "Laptops",
        "Semiconductors",
        "Electronic components",
        "Servers and networking gear",
        "Optical lenses",
    ],
    "Pharmaceuticals & Healthcare": [
        "Vaccines",
        "Temperature-controlled drugs",
        "Medical devices",
        "Surgical instruments",
        "Biological samples",
    ],
    "Perishables & Food": [
        "Fresh fruits and vegetables",
        "Fresh seafood",
        "Chilled meat",
        "Cut flowers",
        "Cheese and dairy products",
        "Fine wines",
    ],
    "Automotive & Aerospace": [
        "Automotive spare parts",
        "Aircraft components",
        "Sensors and actuators",
        "High-performance tires",
        "Engine parts",
    ],
    "Fashion & Luxury": [
        "Ready-to-wear apparel",
        "Luxury leather goods",
        "Watches",
        "Fine jewelry",
        "Perfumes and cosmetics",
    ],
    "Industrial & Machinery": [
        "Precision tools",
        "Manufacturing spare parts",
        "Pumps and valves",
        "Energy sector equipment",
    ],
    "E-Commerce & Mail": [
        "Express parcels",
        "Postal mail",
        "Consumer goods",
        "Printed documents",
    ],
    "Special Cargo": [
        "Live animals",
        "Fine art and antiques",
        "Musical instruments",
    ],
}

EMAIL_TEMPLATES = {
    "quote_request": "Hello, could you quote {weight} kg from {origin} to {destination}?",
    "booking_change": "Please update booking {booking_id}: new weight {weight} kg, same route {origin} to {destination}.",
    "claim": "Booking {booking_id} from {origin} to {destination} arrived with a damaged pallet. Please advise.",
}

#### CODE ####

def generate_emails(nb, ids):
    '''
        Create a JSON with fake email that we generate randomly.
        (Made with Claude)
    '''
    rows = []
    for i in range(nb):
        action = random.choice(list(EMAIL_TEMPLATES))
        origin, destination = random.sample(european_airports, 2)
        booking_id = None if action == "quote_request" else random.choice(ids)
        text = EMAIL_TEMPLATES[action].format(
            weight=random.randrange(500, 2500),
            origin=origin,
            destination=destination,
            booking_id=booking_id,
        )
        rows.append({
            "email_id": i,
            "booking_id": booking_id,
            "text": text,
            "expected_action": action,
        })
    with open("./data/emails.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4, ensure_ascii=False)

def generate_rate(nb):
    '''
        Create a JSON with fake rates that we generate randomly.
    '''
    rows = []
    for _ in range(nb):
        origin, destination = random.sample(european_airports, 2)
        rows.append({
            'origin': origin,
            'destination': destination,
            'airline': random.choice(european_airlines),
            'price_per_unit': random.randrange(1,10)})
    with open("./data/rates.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4, ensure_ascii=False)

def generate_bookings(nb):
    '''
        Create a JSON with fake booking that we generate randomly.
    '''
    ids = random.sample(range(100_000, 1_000_000), nb)
    rows = []
    for booking_id in ids:
        origin, destination = random.sample(european_airports, 2)
        category = random.choice(list(air_freight_catalog.keys()))
        product = random.choice(air_freight_catalog[category])
        rows.append({
            'booking_id': booking_id,
            'shipper': random.choice(european_airlines),
            'origin': origin,
            'destination' : destination,
            'category': category,
            'product': product,
            'weight': random.randrange(500, 2500),
            'status': random.choice(['Ready', 'N/A', 'Not_Ready'])
        })
    with open("./data/bookings.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4, ensure_ascii=False)
    
    return [r["booking_id"] for r in rows]

if __name__ == "__main__":
    random.seed(42)
    generate_rate(100)
    ids = generate_bookings(100)
    generate_emails(100, ids)
    print("SUCCESS: Data generated")
