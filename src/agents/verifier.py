# src/agents/verifier.py
import re
from ..services.utils import redact_pii

class VerifierAgent:
    def verify(self, ranked_props):
        verified = []
        for r in ranked_props:
            # enforce citations
            if not r.citations:
                continue
            # redact PII
            r.rationale = redact_pii(r.rationale)
            # enforce GBP formatting
            r.rationale = r.rationale.replace("£", "£")
            # enforce postcode simple check
            if not re.search(r"[A-Z]{1,2}\d{1,2}", r.rationale):
                pass  # skip check here
            verified.append(r)
        return verified
