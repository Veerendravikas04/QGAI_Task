import pandas as pd
from langchain.prompts import PromptTemplate
from ..models.schema import Query, Property
from ..services.utils import haversine_km
from langchain_community.chat_models import ChatOpenAI
import os
from dotenv import load_dotenv
import json
load_dotenv()

PROPERTIES_CSV = "C:/Users/Perso/Desktop/task/data/properties.csv"
STATIONS_CSV   = "C:/Users/Perso/Desktop/task/data/stations.csv"

class GathererAgent:
    def __init__(self, properties_csv=PROPERTIES_CSV, stations_csv=STATIONS_CSV, llm_model="gpt-3.5-turbo"):
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        self.properties = pd.read_csv(properties_csv).fillna("")
        self.stations = pd.read_csv(stations_csv).fillna("")
        self.llm = ChatOpenAI(model_name=llm_model, temperature=0, openai_api_key=openai_api_key)

    def find_nearest_station(self, lat, lon):
        """Find nearest station for a given property location."""
        min_dist, nearest = None, None
        for _, row in self.stations.iterrows():
            d = haversine_km(lat, lon, row['lat'], row['lon'])
            if min_dist is None or d < min_dist:
                min_dist, nearest = d, row['name']
        return nearest, min_dist

    def fetch_properties(self, user_query: str, limit: int = 20, max_station_distance_km=None):
        """
        Filter properties using user query parsed via LLM.
        Optionally filter by max_station_distance_km.
        Returns top `limit` properties matching the query.
        """
        query = self.parse_user_query_llm(user_query)

        props = []
        for i, row in self.properties.iterrows():
            # Price filter
            if query.max_price_gbp and row['price_gbp'] > query.max_price_gbp:
                continue
            # Bedrooms filter
            if query.bedrooms and row['bedrooms'] != query.bedrooms:
                continue
            # Area/Postcode filter (check both postcode and title for area match)
            if query.area_or_postcode:
                area = query.area_or_postcode.lower()
                postcode = str(row['postcode']).lower()
                title = str(row['title']).lower()
                if area not in postcode and area not in title:
                    continue

            # Calculate nearest station only for filtered properties
            nearest, dist = self.find_nearest_station(row['lat'], row['lon'])
            # Optional: Only include properties within X km of a station
            if max_station_distance_km is not None and dist > max_station_distance_km:
                continue

            prop = Property(
                id=str(i),
                title=row['title'],
                price_gbp=row['price_gbp'],
                bedrooms=row['bedrooms'],
                lat=row['lat'], lon=row['lon'],
                postcode=row['postcode'],
                updated_at=row['updated_at'],
                source_id=row['source_id'],
                nearest_station=nearest,
                distance_km=dist
            )
            props.append(prop)

        unique_props = {p.id: p for p in props}
        return list(unique_props.values())[:limit]

    def parse_user_query_llm(self, query_text: str) -> Query:
        """
        Use LLM to convert natural language query into structured Query object.
        Example: "2-bed under £1,800 near Tube in E14 or Canary Wharf"
        """
        prompt = PromptTemplate(
            input_variables=["query_text"],
            template=(
                "Extract structured data from this property search query:\n"
                "1. Number of bedrooms (integer, or null)\n"
                "2. Maximum price in GBP (integer, or null)\n"
                "3. Area or postcode (string, or null)\n\n"
                "Return ONLY a JSON object with keys: bedrooms, max_price_gbp, area_or_postcode.\n"
                "Query: {query_text}"
            )
        )

        response = self.llm.invoke(prompt.format(query_text=query_text)).content

        try:
            data = json.loads(response)
        except Exception:
            import re
            bedrooms, max_price_gbp, area_or_postcode = None, None, None
            m = re.search(r'(\d+)[- ]?bed', query_text)
            if m: bedrooms = int(m.group(1))
            m = re.search(r'under\s*£?([\d,]+)', query_text)
            if m: max_price_gbp = float(m.group(1).replace(",", ""))
            m = re.search(r'in\s*(.*)', query_text)
            if m: area_or_postcode = m.group(1).strip()
            data = {"bedrooms": bedrooms, "max_price_gbp": max_price_gbp, "area_or_postcode": area_or_postcode}

        return Query(**data)

# ------------------------------
# Main Entrypoint
# ------------------------------
def main():
    agent = GathererAgent()

    print("🏡 Welcome to the Property Finder!")
    print("Type your query (e.g. '2-bed under £1800 in Canary Wharf') or 'exit' to quit.\n")

    while True:
        user_query = input("Search: ")
        if user_query.lower() in ("exit", "quit"):
            print("Goodbye! 👋")
            break

        # Example: Only show properties within 1km of a station
        results = agent.fetch_properties(user_query, limit=5, max_station_distance_km=1.0)

        if not results:
            print("No properties found for your query.\n")
            continue

        print(f"\nTop {len(results)} results:\n")
        for prop in results:
            print(f"🏠 {prop.title} | £{prop.price_gbp} | {prop.bedrooms} bed(s) | {prop.postcode}")
            print(f"   Nearest Station: {prop.nearest_station} ({prop.distance_km:.2f} km away)")
            print(f"   Updated at: {prop.updated_at}")
            print(f"   Source ID: {prop.source_id}")
            print("-" * 60)
        print()

if __name__ == "__main__":
    main()