# src/retriever/bm25_retriever.py
import json, re
from rank_bm25 import BM25Okapi

snippets_path = "C:/Users/Perso/Desktop/task/src/corpus/snippets.json"

def tokenize(text):
    text = re.sub(r'[^a-z0-9 ]',' ',str(text).lower())
    return text.split()

class BM25Retriever:
    def __init__(self, snippets_path=snippets_path):
        with open(snippets_path) as f:
            self.snippets = json.load(f)
        self.ids = list(self.snippets.keys())
        self.docs = [tokenize(self.snippets[_id]["text"]) for _id in self.ids]
        self.bm25 = BM25Okapi(self.docs)

    def retrieve(self, query, k=5):
        q = tokenize(query)
        scores = self.bm25.get_scores(q)
        idxs = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [{"id": self.ids[i], "text": self.snippets[self.ids[i]]["text"]} for i in idxs]
