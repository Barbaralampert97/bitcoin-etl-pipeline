import os
import requests
from tinydb import TinyDB, Query
from datetime import datetime
import time
from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import psycopg2


load_dotenv()

# Configurações do banco de dados
DATABASE_URL = os.getenv("DATABASE_KEY")

#testando a conexão com o banco de dados
print(f"Tentando conectar com: {DATABASE_URL}")

try:
    conn = psycopg2.connect(DATABASE_URL)
    print("✅ Conexão bem-sucedida com o banco de dados!")
    conn.close()
except Exception as e:
    print("❌ Erro ao conectar:")
    print(e)


engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()

# Definição do modelo de dados
'''essa classe representa uma tabela no banco de dados com colunas para armazenar'''

class BitcoinDados(Base):
    __tablename__ = "bitcoin_dados"
    
    id = Column(Integer, primary_key=True)
    valor = Column(Float)
    criptomoeda = Column(String(10))
    moeda = Column(String(10))
    timestamp = Column(DateTime)
    
# Cria a tabela (se não existir)
Base.metadata.create_all(engine)


def extrair():
    """Extrai o JSON completo da API da Coinbase."""
    
    url = 'https://api.coinbase.com/v2/prices/spot'
    
    #faz uma requisição HTTP GET à URL
    response = requests.get(url)
    dados_json = response.json()
    return dados_json
    


def transformar(dados_json):
    """Transforma os dados brutos da API e adiciona timestamp."""
    
    valor = float(dados_json['data']['amount'])
    criptomoeda = dados_json['data']['base']
    moeda = dados_json['data']['currency']
    
    #criando um objeto da classe BitcoinDados
    dados_tratados = BitcoinDados(
        valor = valor,
        criptomoeda = criptomoeda,
        moeda = moeda,
        timestamp =  datetime.now()
    )
    return dados_tratados


def load(dados_tratados):
    """Salva os dados no PostgreSQL usando SQLAlchemy."""
    with Session() as session:
        session.add(dados_tratados)
        session.commit()
        print("Dados salvos no PostgreSQL!")



    
if __name__ == "__main__":
    while True:
        # Extração dos dados
        dados_json = extrair()
        print("✅ Dados extraídos com sucesso!")
        
        # Etapa 2: Transformação
        dados_tratados = transformar(dados_json)
        print("✅ Dados transformados com sucesso!")
        
        # Mostrar os dados tratados
        print("Dados Tratados:") 
        
        # Etapa 3: Carga
        load(dados_tratados)
        print("✅ Pipeline concluído com sucesso!")
    

        # Pausar por 15 segundos
        print("Aguardando 15 segundos...")
        time.sleep(15)


    