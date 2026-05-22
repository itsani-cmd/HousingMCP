import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("housing-search", instructions="Pittsburgh housing search near CMU")

LISTINGS = [
    {
        "id": 1,
        "address": "5506 5th Ave",
        "neighborhood": "Squirrel Hill North",
        "price_min": 1795,
        "price_max": 2395,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~13 min",
        "bus_to_wean": "~9 min",
        "amenities": ["A/C", "on-site laundry", "hardwood floors", "utilities included", "bus access"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": False,
        "parking": None,
    },
    {
        "id": 2,
        "address": "3424 1/2 Ward St",
        "neighborhood": "Central Oakland",
        "price_min": 2400,
        "price_max": 2400,
        "bedrooms": 3,
        "bathrooms": 3,
        "walk_to_wean": "~19 min",
        "bus_to_wean": "~10 min",
        "amenities": ["in-unit laundry", "dishwasher", "gas furnace", "refrigerator", "stove"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 3,
        "address": "519 Zulema St",
        "neighborhood": "Central Oakland",
        "price_min": 2500,
        "price_max": 2600,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~20 min",
        "bus_to_wean": "~10 min",
        "amenities": ["in-unit laundry", "central A/C", "smart TV", "energy-efficient", "full-size W/D", "dishwasher"],
        "available": "2026-2027 school year",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 4,
        "address": "900 S Negley Ave",
        "neighborhood": "Shadyside",
        "price_min": 2495,
        "price_max": 2495,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~21 min",
        "bus_to_wean": "~10 min",
        "amenities": ["on-site laundry", "balcony", "hardwood floors", "ceramic tile", "off-street parking"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": False,
        "parking": "off-street",
    },
    {
        "id": 5,
        "address": "5729 Holden St",
        "neighborhood": "Shadyside",
        "price_min": 2400,
        "price_max": 2400,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~22 min",
        "bus_to_wean": "~11 min",
        "amenities": ["fireplace", "non-smoking"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": False,
        "parking": None,
    },
    {
        "id": 6,
        "address": "4560 Friendship Ave",
        "neighborhood": "Bloomfield",
        "price_min": 2290,
        "price_max": 2290,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~38 min",
        "bus_to_wean": "~15 min",
        "amenities": ["in-unit laundry", "garage parking", "balcony", "renovated kitchen", "renovated bathrooms"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": "dogs under 15 lbs with deposit",
        "in_unit_laundry": True,
        "parking": "garage",
    },
    {
        "id": 7,
        "address": "3566 Beechwood Blvd",
        "neighborhood": "Greenfield",
        "price_min": 2350,
        "price_max": 2350,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~39 min",
        "bus_to_wean": "~15 min",
        "amenities": ["in-unit laundry", "detached garage", "EV charger"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": "detached garage with EV charger",
    },
    {
        "id": 8,
        "address": "2134 E Carson St",
        "neighborhood": "South Side Flats",
        "price_min": 1995,
        "price_max": 1995,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~41 min",
        "bus_to_wean": "~16 min",
        "amenities": ["in-unit laundry", "A/C", "dishwasher", "microwave", "semi-furnished", "open-concept"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 9,
        "address": "2123 Sidney St",
        "neighborhood": "South Side Flats",
        "price_min": 1995,
        "price_max": 1995,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~43 min",
        "bus_to_wean": "~16 min",
        "amenities": ["in-unit laundry", "concierge", "luxury vinyl plank", "stainless steel appliances", "tile bathroom", "covered porch", "city views"],
        "available": "Jul 20",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 10,
        "address": "2211 Sarah St #2",
        "neighborhood": "South Side Flats",
        "price_min": 2400,
        "price_max": 2400,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~43 min",
        "bus_to_wean": "~16 min",
        "amenities": ["in-unit laundry", "A/C", "exposed brick", "gas kitchen", "2 parking spots", "private deck", "tall ceilings", "hardwood floors"],
        "available": "Aug 8",
        "sqft": 1450,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": "2 reserved spots",
    },
    {
        "id": 11,
        "address": "6350 Forward Ave #24",
        "neighborhood": "Squirrel Hill South",
        "price_min": 1995,
        "price_max": 1995,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~46 min",
        "bus_to_wean": "~17 min",
        "amenities": ["A/C", "on-site laundry", "balcony", "off-street parking", "hardwood floors", "updated kitchen", "secure access"],
        "available": "Aug 1",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": False,
        "parking": "off-street",
    },
    {
        "id": 12,
        "address": "6350 Forward Ave #25",
        "neighborhood": "Squirrel Hill South",
        "price_min": 1995,
        "price_max": 1995,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~46 min",
        "bus_to_wean": "~17 min",
        "amenities": ["A/C", "on-site laundry", "balcony", "off-street parking", "hardwood floors", "updated kitchen", "spacious closets"],
        "available": "Aug 1",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": False,
        "parking": "off-street",
    },
    {
        "id": 13,
        "address": "Print Shop Lofts, 3010 Jane St",
        "neighborhood": "South Side Slopes",
        "price_min": 2050,
        "price_max": 2450,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~50 min",
        "bus_to_wean": "~18 min",
        "amenities": ["in-unit laundry", "fitness center", "garage parking", "exposed brick", "hardwood floors", "dishwasher"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": "garage",
    },
    {
        "id": 14,
        "address": "138 Pius St",
        "neighborhood": "South Side",
        "price_min": 2150,
        "price_max": 2150,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~54 min",
        "bus_to_wean": "~19 min",
        "amenities": ["in-unit laundry", "fenced backyard", "rear patio", "downtown views", "optional furnished", "window AC"],
        "available": "Aug 10",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 15,
        "address": "2630 Edwards Way",
        "neighborhood": "South Side Slopes",
        "price_min": 1995,
        "price_max": 1995,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~54 min",
        "bus_to_wean": "~19 min",
        "amenities": ["in-unit laundry", "central air", "granite counters", "wood floors"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": None,
    },
    {
        "id": 16,
        "address": "2651 Pioneer Ave",
        "neighborhood": "Brookline",
        "price_min": 2000,
        "price_max": 2000,
        "bedrooms": 3,
        "bathrooms": 2,
        "walk_to_wean": "~115 min",
        "bus_to_wean": "~35 min",
        "amenities": ["in-unit laundry", "assigned parking", "tall ceilings", "LVP flooring", "attic bonus room"],
        "available": "Contact for date",
        "sqft": None,
        "pet_friendly": None,
        "in_unit_laundry": True,
        "parking": "assigned",
    },
]


@mcp.tool()
def search_housing(
    neighborhood: str | None = None,
    min_price: int | None = None,
    max_price: int | None = None,
    bedrooms: int | None = None,
    bathrooms: int | None = None,
) -> str:
    """Search for housing near CMU. Filter by neighborhood, price range, bedrooms, and bathrooms.

    Args:
        neighborhood: Filter by neighborhood (e.g. "Shadyside", "Oakland", "Squirrel Hill", "South Side", "Bloomfield", "Greenfield", "Brookline"). Partial match supported.
        min_price: Minimum monthly rent in dollars
        max_price: Maximum monthly rent in dollars
        bedrooms: Number of bedrooms required
        bathrooms: Minimum number of bathrooms required
    """
    results = []
    for listing in LISTINGS:
        if neighborhood:
            if neighborhood.lower() not in listing["neighborhood"].lower():
                continue
        if min_price and listing["price_max"] < min_price:
            continue
        if max_price and listing["price_min"] > max_price:
            continue
        if bedrooms and listing["bedrooms"] != bedrooms:
            continue
        if bathrooms and listing["bathrooms"] < bathrooms:
            continue
        results.append(listing)

    if not results:
        return "No listings found matching your criteria."

    output = f"Found {len(results)} listing(s):\n\n"
    for r in results:
        price = f"${r['price_min']}" if r['price_min'] == r['price_max'] else f"${r['price_min']}-${r['price_max']}"
        output += f"--- {r['address']} ---\n"
        output += f"  Neighborhood: {r['neighborhood']}\n"
        output += f"  Price: {price}/mo\n"
        output += f"  Bedrooms: {r['bedrooms']} | Bathrooms: {r['bathrooms']}\n"
        output += f"  Walk to Wean Hall: {r['walk_to_wean']} | Bus: {r['bus_to_wean']}\n"
        output += f"  Amenities: {', '.join(r['amenities'])}\n"
        if r['sqft']:
            output += f"  Sqft: {r['sqft']}\n"
        if r['parking']:
            output += f"  Parking: {r['parking']}\n"
        if r['pet_friendly']:
            output += f"  Pets: {r['pet_friendly']}\n"
        output += f"  Available: {r['available']}\n\n"

    return output


@mcp.tool()
def list_by_neighborhood() -> str:
    """List all available apartments grouped by neighborhood with prices and room counts."""
    by_hood: dict[str, list] = {}
    for listing in LISTINGS:
        hood = listing["neighborhood"]
        if hood not in by_hood:
            by_hood[hood] = []
        by_hood[hood].append(listing)

    output = "=== Pittsburgh Housing Near CMU - By Neighborhood ===\n\n"
    for hood in sorted(by_hood.keys()):
        listings = by_hood[hood]
        output += f"## {hood} ({len(listings)} listing{'s' if len(listings) > 1 else ''})\n"
        for r in sorted(listings, key=lambda x: x["price_min"]):
            price = f"${r['price_min']}" if r['price_min'] == r['price_max'] else f"${r['price_min']}-${r['price_max']}"
            output += f"  - {r['address']} | {price}/mo | {r['bedrooms']}BR/{r['bathrooms']}BA | Walk: {r['walk_to_wean']}\n"
        output += "\n"

    return output


@mcp.tool()
def get_neighborhoods() -> str:
    """Get a list of all neighborhoods with available listings and their distance ranges to Wean Hall."""
    hoods: dict[str, dict] = {}
    for listing in LISTINGS:
        hood = listing["neighborhood"]
        if hood not in hoods:
            hoods[hood] = {"count": 0, "min_price": float("inf"), "max_price": 0, "walk": listing["walk_to_wean"]}
        hoods[hood]["count"] += 1
        hoods[hood]["min_price"] = min(hoods[hood]["min_price"], listing["price_min"])
        hoods[hood]["max_price"] = max(hoods[hood]["max_price"], listing["price_max"])

    output = "=== Neighborhoods with Listings ===\n\n"
    for hood, info in sorted(hoods.items(), key=lambda x: x[1]["min_price"]):
        output += f"- {hood}: {info['count']} listing(s), ${info['min_price']}-${info['max_price']}/mo, walk: {info['walk']}\n"

    return output


@mcp.tool()
def get_listing_details(address: str) -> str:
    """Get full details for a specific listing by address (partial match supported).

    Args:
        address: Full or partial address to look up
    """
    for listing in LISTINGS:
        if address.lower() in listing["address"].lower():
            price = f"${listing['price_min']}" if listing['price_min'] == listing['price_max'] else f"${listing['price_min']}-${listing['price_max']}"
            output = f"=== {listing['address']} ===\n"
            output += f"Neighborhood: {listing['neighborhood']}\n"
            output += f"Price: {price}/mo\n"
            output += f"Bedrooms: {listing['bedrooms']}\n"
            output += f"Bathrooms: {listing['bathrooms']}\n"
            output += f"Square Feet: {listing['sqft'] or 'Not listed'}\n"
            output += f"Walk to Wean Hall: {listing['walk_to_wean']}\n"
            output += f"Bus to Wean Hall: {listing['bus_to_wean']}\n"
            output += f"In-unit Laundry: {'Yes' if listing['in_unit_laundry'] else 'No (on-site available)'}\n"
            output += f"Parking: {listing['parking'] or 'Not specified'}\n"
            output += f"Pet Friendly: {listing['pet_friendly'] or 'Not specified'}\n"
            output += f"Available: {listing['available']}\n"
            output += f"Amenities: {', '.join(listing['amenities'])}\n"
            return output

    return f"No listing found matching '{address}'."


if __name__ == "__main__":
    mcp.run()
