import os
import chromadb
from dotenv import load_dotenv
from groq import Groq

from embed import get_embedding

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

chroma_client = chromadb.PersistentClient(path="../chroma_db")

collection = chroma_client.get_collection("support_docs")


def ask_question(question):

    question_embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3,
        include=["documents", "metadatas"]
    )

    context = "\n\n".join(results["documents"][0])

    sources = []

    for metadata in results["metadatas"][0]:

        source = metadata["source"]

        page = metadata["page"]

        sources.append({
            "source": source,
            "page": page

        })
        
    prompt = f"""
        If the answer is not found in the provided context, reply exactly:

        "I couldn't find that information in the uploaded document."

        Do not use outside knowledge.
        Answer only from the provided context.

        Context:
        {context}

        Question:
        {question}
        """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content
    unique_sources = []

    for item in sources:
        if item not in unique_sources:
            unique_sources.append(item)

    return {
        "answer": answer,
        "sources": unique_sources
    }


if __name__ == "__main__":

    while True:

        q = input("Question: ")

        if q.lower() == "exit":
            break

        print()
        print(ask_question(q))
        print()