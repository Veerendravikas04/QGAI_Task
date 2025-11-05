import json
from pathlib import Path
from datetime import datetime
from typing import List, Optional
from models.schema import Property

class SnippetBuilder:
    def __init__(self, out_json: str = "C:/Users/Perso/Desktop/task/src/corpus/snippets.json"):
        self.out_json = out_json

    def build_snippets(self, properties: Optional[List[Property]]):
        """
        Build snippets ONLY from filtered properties (props:<id>).
        This follows the doc requirement that outputs are property-based.
        """
        if not properties:
            print("⚠️ No properties provided. Nothing to build.")
            return {}

        snippets = {}

        for prop in properties:
            pid = f"props:{prop.id}"

            # Format the updated date
            try:
                date_str = datetime.fromisoformat(str(prop.updated_at)).strftime("%d %b %Y")
            except Exception:
                date_str = str(prop.updated_at)

            text = (
                f"'{prop.title}' has {prop.bedrooms} bedrooms, "
                f"priced at £{prop.price_gbp} per month, "
                f"located in postcode {prop.postcode}, "
                f"nearest station is {prop.nearest_station} at {round(float(prop.distance_km or 0),1)} km. "
                f"(Last updated: {date_str})"
            )

            snippets[pid] = {
                "text": text.strip(),
                "meta": {"source": "props", "id": prop.id}
            }

        # Save to JSON
        output_path = Path(self.out_json)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(snippets, f, indent=2, ensure_ascii=False)

        print(f"✅ {len(snippets)} property snippets written to {self.out_json}")
        return snippets
