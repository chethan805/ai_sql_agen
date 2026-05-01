import os
from langchain_groq import ChatGroq
from langchain_experimental.sql import SQLDatabaseChain
from langchain.sql_database import SQLDatabase

def create_agent(engine):
    db = SQLDatabase(engine)

    llm = ChatGroq(
        temperature=0,
        model_name="llama3-70b-8192",
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    chain = SQLDatabaseChain.from_llm(
        llm,
        db,
        verbose=True,
        return_intermediate_steps=True
    )

    return chain


def run_query(agent, question):
    result = agent(question)

    answer = result["result"]
    sql_query = result["intermediate_steps"][0]

    return answer, sql_query