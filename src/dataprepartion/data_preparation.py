import os
import pandas as pd
import requests
import random
import datetime
import math

class PropertyDataGenerator:
    BOROUGH_AVG = {
        "Camden": 700000,
        "Hackney": 600000,
        "Tower Hamlets": 550000,
        "Greenwich": 420000,
        "Westminster": 950000,
        "Islington": 650000,
        "Lambeth": 500000,
        "Southwark": 480000
    }

    def __init__(self, output_path="C:/Users/Perso/Desktop/task/data"):
        self.output_path = output_path
        os.makedirs(self.output_path, exist_ok=True)

    # ----------------- Helpers -----------------
    @staticmethod
    def haversine(lat1, lon1, lat2, lon2):
        R = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
        return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    # ----------------- Step 1: Stations -----------------
    def fetch_stations(self, limit=200):
        url = "https://api.tfl.gov.uk/StopPoint/Mode/tube"
        try:
            resp = requests.get(url, timeout=10).json()
            rows = []
            for s in resp.get("stopPoints", [])[:limit]:
                rows.append({
                    "id": f"tfl:{s['id']}",
                    "name": s["commonName"],
                    "lat": s["lat"],
                    "lon": s["lon"],
                    "source_id": "tfl:openapi",
                    "date_fetched": str(datetime.date.today())
                })
            df = pd.DataFrame(rows)
        except Exception as e:
            print("⚠️ Could not fetch TfL API, creating synthetic stations:", e)
            rows = []
            for i in range(limit):
                rows.append({
                    "id": f"st:{1000+i}",
                    "name": f"Station {i+1}",
                    "lat": 51.50 + random.uniform(-0.1,0.1),
                    "lon": -0.1 + random.uniform(-0.1,0.1),
                    "source_id": "synthetic:station",
                    "date_fetched": str(datetime.date.today())
                })
            df = pd.DataFrame(rows)

        df.to_csv(os.path.join(self.output_path, "stations.csv"), index=False)
        print(f"✅ Saved {len(df)} stations to {self.output_path}/stations.csv")
        return df

    # ----------------- Step 2: Properties -----------------
    def generate_properties(self, stations, limit=200):
        rows = []
        boroughs = list(self.BOROUGH_AVG.keys())
        for i in range(limit):
            borough = random.choice(boroughs)
            base_price = self.BOROUGH_AVG[borough]
            price = int(random.gauss(base_price, base_price*0.15))
            bedrooms = random.choice([1,2,3])
            title = f"{bedrooms}-bed flat in {borough}"
            lat = 51.50 + random.uniform(-0.1,0.1)
            lon = -0.1 + random.uniform(-0.1,0.1)
            updated_at = (datetime.date.today() - datetime.timedelta(days=random.randint(0,90)))

            # nearest station
            nearest = min(stations.to_dict("records"), key=lambda s: self.haversine(lat, lon, s["lat"], s["lon"]))

            rows.append({
                "id": f"prop:{1000+i}",
                "title": title,
                "price_gbp": price,
                "bedrooms": bedrooms,
                "lat": lat,
                "lon": lon,
                "postcode": f"E{i%20+1} {random.randint(1,9)}AB",
                "borough": borough,
                "updated_at": str(updated_at),
                "source_id": "synthetic:2025-10-01 (seed:landregistry)",
                "nearest_station_id": nearest["id"],
                "nearest_station_name": nearest["name"],
                "nearest_station_km": round(self.haversine(lat, lon, nearest["lat"], nearest["lon"]),2)
            })

        df = pd.DataFrame(rows)
        df.to_csv(os.path.join(self.output_path,"properties.csv"), index=False)
        print(f"✅ Saved {len(df)} properties to {self.output_path}/properties.csv")
        return df



if __name__ == "__main__":
    generator = PropertyDataGenerator()
    stations = generator.fetch_stations(limit=100)
    generator.generate_properties(stations, limit=200)
