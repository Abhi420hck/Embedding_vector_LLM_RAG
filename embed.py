import requests
import chromadb
from chromadb.config import Settings

# Ollama API endpoint
url = "http://localhost:11434/api/embeddings"

documents_e = ["humans are mortal" , "this pen costs 5" , "mans are dangerous" ]
all_embed = []


client = chromadb.Client(Settings(
    persist_directory="./chroma_db"
))


collection = client.get_or_create_collection(
    name = "my_collection"
)


for doc in documents_e:
    # Request payload
    payload = {
        "model": "nomic-embed-text",
        "prompt": doc
    }
    # Send POST request
    response = requests.post(url, json=payload)
    data = response.json()

    if "embedding" in data:
        all_embed.append(data["embedding"])

collection.add(
    ids = ["Doc1" , "Doc2" , "Doc3"],
    documents = documents_e,
    embeddings = all_embed,
)


qry = "living beings have knowledge"
payload2 = {
    "model":"nomic-embed-text",
    "prompt": qry
}

res = requests.post(url,json=payload2)
qry_embd = res.json()

qry_vect = qry_embd["embedding"]

result = collection.query(
    query_embeddings = qry_vect,
    n_results = 2,
)
print(result["ids"])