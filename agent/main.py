from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.postgres import PostgresTools
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize PostgresTools with connection details
postgres_tools = PostgresTools(
    host=os.getenv("POSTGRES_HOST"),
    port=int(os.getenv("POSTGRES_PORT")),
    db_name=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    table_schema=os.getenv("POSTGRES_SCHEMA"),
)
# Create an agent with the PostgresTools
agent = Agent(tools=[postgres_tools],
              model=Groq(id="llama-3.3-70b-versatile"))


agent.print_response("""
Faça uma query SQL que selecione as 10 primeiras linhas da tabela bitcoin_dados,
ordenando pelo timestamp mais recente. As colunas disponíveis são:
id, valor, criptomoeda, moeda, timestamp.
""")

agent.print_response("""
Com base apenas nesses 10 registros da tabela bitcoin_dados, 
faça uma análise resumida sobre os valores de Bitcoin — 
identificando tendências, médias e possíveis insights, 
sem precisar acessar toda a base de dados
""")