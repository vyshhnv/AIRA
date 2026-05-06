import json, os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-MiniLM-L3-v2")

FILE = "memory.json"

data = json.load(open(FILE)) if os.path.exists(FILE) else []

index = faiss.IndexFlatL2(384)

for d in data:
    index.add(np.array([d["emb"]]).astype("float32"))


def save_memory(user_id, text):
    emb = model.encode(text).astype("float32")
    data.append({"user": user_id, "text": text, "emb": emb.tolist()})
    index.add(np.array([emb]))
    json.dump(data, open(FILE, "w"))


def search_memory(user_id, query):
    if not data:
        return []

    emb = model.encode(query).astype("float32")
    D, I = index.search(np.array([emb]), 5)

    return [data[i]["text"] for i in I[0] if data[i]["user"] == user_id][:3]