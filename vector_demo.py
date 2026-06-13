import chromadb

# client = chromadb.Client()

#If I want the db to persist
client = chromadb.Client(
    settings=chromadb.config.Settings(
        persist_directory="./chroma_db"
    )
)

mychroma = client.create_collection("rand_items")

mychroma.add(
    ids=["id1", "id2", "id3", "id4", "id5"],
    documents = [
        "Lathitausi",
        "I like black car",
        "I love Langchain",
        "Burger, pizza, momos, LoadedFries",
        "Hexaware"
    ]
)

data = mychroma.get(
    include=["documents", "embeddings", "metadatas"],
)

for i, emb in enumerate(data["embeddings"]):
    print(f"""
text: {data["documents"][i]},
length of emb : {len(emb)},
some sample vector : {emb[:10]}
""")

res_query = mychroma.query(
    query_texts=["What do I like"],
    n_results=3 #tells how many reuslts to return
)
print(res_query)

