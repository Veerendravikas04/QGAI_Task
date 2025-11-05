# services/utils.py
import math

def haversine_km(lat1, lon1, lat2, lon2):
    """
    Calculate the great-circle distance between two points
    on the Earth (specified in decimal degrees) using the Haversine formula.
    
    Returns distance in kilometers.
    """
    # Convert decimal degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Radius of Earth in kilometers
    R = 6371.0
    distance = R * c
    return distance


def redact_pii(text):
    """
    Dummy implementation: Replace email addresses and phone numbers with [REDACTED].
    Extend this as needed for your use case.
    """
    import re
    # Redact emails
    text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '[REDACTED]', text)
    # Redact phone numbers (simple pattern)
    text = re.sub(r'\b\d{10,}\b', '[REDACTED]', text)
    return text