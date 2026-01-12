from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

def generate(query, chunks):
    context = "\n\n".join(
        f"[{c['source']}]\n{c['text']}" for c in chunks
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # MUST be deployment name
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant. Answer ONLY using the given context."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{query}"
            }
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content
