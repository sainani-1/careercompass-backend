from fastapi import FastAPI
from pydantic import BaseModel
import faiss
import numpy as np

app = FastAPI(title="CareerCompass API")

# Example skill-role mapping with fake embeddings
roles = [
    {"title": "Data Scientist", "skills": ["python", "machine learning", "statistics"]},
    {"title": "Frontend Developer", "skills": ["javascript", "react", "css"]},
    {"title": "Backend Developer", "skills": ["python", "fastapi", "databases"]},
    {"title": "AI Researcher", "skills": ["deep learning", "pytorch", "nlp"]},
]

# Fake deterministic embeddings
emb_dim = 8
rng = np.random.RandomState(42)
skill_vocab = list({s for role in roles for s in role["skills"]})
skill_to_vec = {s: rng.rand(emb_dim).astype("float32") for s in skill_vocab}

embeddings = []
for role in roles:
    vec = np.zeros((emb_dim,), dtype="float32")
    for s in role["skills"]:
        vec += skill_to_vec[s]
    embeddings.append(vec)
embeddings = np.vstack(embeddings)

# FAISS index
index = faiss.IndexFlatL2(emb_dim)
index.add(embeddings)

class Profile(BaseModel):
    skills: list[str]

@app.get("/")
async def root():
    return {"message": "CareerCompass API is running"}

@app.post("/api/recommendations")
async def recommend_roles(profile: Profile):
    user_vector = np.zeros((embeddings.shape[1],), dtype="float32")
    for skill in profile.skills:
        if skill.lower() in skill_to_vec:
            user_vector += skill_to_vec[skill.lower()]
    user_vector = np.expand_dims(user_vector, axis=0)
    D, I = index.search(user_vector, k=3)
    results = [roles[i]["title"] for i in I[0]]
    return {"recommendations": results}
