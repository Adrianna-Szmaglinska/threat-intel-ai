from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2"
)

prompt = ChatPromptTemplate.from_template(
    """
You are a senior threat intelligence analyst.

IOC:
{ip}

VirusTotal:
{vt}

AbuseIPDB:
{abuse}

Provide:

1. Threat Assessment
2. Recommended Actions
3. Executive Summary
4. Likely ATT&CK Techniques
"""
)

chain = prompt | llm


def analyze_ioc(
    ip,
    vt_data,
    abuse_data
):

    response = chain.invoke(
        {
            "ip": ip,
            "vt": vt_data,
            "abuse": abuse_data
        }
    )

    return response.content