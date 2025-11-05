# src/services/features.py
from datetime import datetime

def compute_features(prop, query):
    # price
    price_score = 1.0
    if query.max_price_gbp:
        if prop.price_gbp > query.max_price_gbp:
            price_score = 0.0
    # bedrooms
    bed_score = 1.0 if not query.bedrooms or prop.bedrooms == query.bedrooms else 0.5
    # distance
    dist_score = 1.0 if not prop.distance_km else max(0, 1 - prop.distance_km/5)
    # recency
    recency = 0.5
    try:
        days = (datetime.utcnow() - datetime.fromisoformat(str(prop.updated_at))).days
        recency = max(0, 1 - days/365)
    except:
        pass
    return price_score, bed_score, dist_score, recency
