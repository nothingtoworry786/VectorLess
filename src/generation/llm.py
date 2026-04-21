import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))\


def generate_answer(context: str, query: str) -> str:
    print("🚀 LLM FUNCTION CALLED")

    prompt = f"""
        You are a helpful assistant.

        Use the context below to answer the question.
        You may rephrase and explain in simple terms.

        Context:
        {context}

        Question:
        {query}

        Answer:
        """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    print("✅ GROQ RESPONSE RECEIVED")

    return response.choices[0].message.content