from typing import Iterator
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# -------------------------------------------------
# SYSTEM PROMPT
# -------------------------------------------------

SYSTEM_PROMPT = """
You are an AI startup mentor similar to ChatGPT.

You help students analyze startup ideas, but you can also continue normal conversations.

Rules:

1. If the user clearly provides a startup idea, evaluate it using sections:
- Market Insight
- Technical Perspective
- Improvement Tips

2. If the user asks a follow-up question about the idea, continue the discussion naturally.

3. If the user asks a general question, answer normally like a helpful assistant.

Keep responses clear, structured, and conversational.
"""


# -------------------------------------------------
# LLM PIPELINE
# -------------------------------------------------

def get_chain():

    llm = ChatOllama(
        model="llama3.2:1b",
        temperature=0.3,
        num_predict=300
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{idea}")
    ])

    return prompt | llm | StrOutputParser()


# -------------------------------------------------
# STANDARD RESPONSE
# -------------------------------------------------

def evaluate_idea(idea: str):

    try:
        chain = get_chain()
        response = chain.invoke({"idea": idea})

        return response.strip()

    except Exception:
        return "⚠️ Unable to connect to the AI model. Please check Ollama."


# -------------------------------------------------
# STREAMING RESPONSE
# -------------------------------------------------

def stream_idea_evaluation(idea: str) -> Iterator[str]:

    try:
        chain = get_chain()

        for chunk in chain.stream({"idea": idea}):
            yield chunk

    except Exception:
        yield "⚠️ AI model connection error."