from ..models.schema import Query, Property, RankedProperty
from ..retriver.bm25_retriver import BM25Retriever
from services.features import compute_features


snippets_path = "C:/Users/Perso/Desktop/task/src/corpus/snippets.json"

class AnalyzerAgent:
    def __init__(self, snippets=snippets_path):
        self.retriever = BM25Retriever(snippets)

    def analyze(self, query, properties, top_k=5):
        results = []
        for prop in properties:
            f_price, f_bed, f_dist, f_rec = compute_features(prop, query)
            score = 0.3*f_price + 0.25*f_bed + 0.25*f_dist + 0.2*f_rec

            # RAG retrieval
            qtxt = f"{query.area_or_postcode} {prop.title}"
            retrieved = self.retriever.retrieve(qtxt, k=3)
            citations = [r["id"] for r in retrieved]

            rationale = f"£{int(prop.price_gbp)}, {prop.bedrooms} bed"
            if prop.nearest_station:
                rationale += f", {prop.distance_km:.1f} km to {prop.nearest_station}"
            rationale += " " + " ".join([f"[{c}]" for c in citations])

            results.append(RankedProperty(id=prop.id, score=score, rationale=rationale, citations=citations))
        return sorted(results, key=lambda r: r.score, reverse=True)[:top_k]

def main():
    # Example query and properties (replace with real data)
    query = Query(bedrooms=2, max_price_gbp=1800, area_or_postcode="Canary Wharf")
    properties = [
        Property(
            id="1", title="Modern 2-bed flat Canary Wharf", price_gbp=1750, bedrooms=2,
            lat=51.505, lon=-0.020, postcode="E14", updated_at="2025-10-01",
            source_id="src1", nearest_station="Canary Wharf", distance_km=0.5
        ),
        Property(
            id="2", title="Spacious 2-bed apartment E14", price_gbp=1700, bedrooms=2,
            lat=51.507, lon=-0.021, postcode="E14", updated_at="2025-09-28",
            source_id="src2", nearest_station="Canary Wharf", distance_km=0.7
        ),
        # Add more Property instances as needed
    ]

    agent = AnalyzerAgent()
    results = agent.analyze(query, properties, top_k=5)

    print("\nTop ranked properties:")
    for r in results:
        print(f"ID: {r.id} | Score: {r.score:.2f} | Rationale: {r.rationale} | Citations: {r.citations}")

if __name__ == "__main__":
    main()