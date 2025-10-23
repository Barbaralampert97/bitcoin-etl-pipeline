# BTC ETL Pipeline

Pipeline ETL em Python para monitoramento do Bitcoin em tempo real com dashboard Streamlit e análise via Agno AI.

## 🚀 Descrição

Este projeto implementa um pipeline ETL (Extract, Transform, Load) completo para dados do Bitcoin, oferecendo:

- **Extração de dados em tempo real** via API Coinbase
- **Transformação e armazenamento** em PostgreSQL
- **Dashboard interativo** com Streamlit
- **Análises automatizadas** com Agno Agent AI




## 📊 Funcionalidades

### ETL Pipeline (`main_btc.py`)
- Extração contínua de preços do Bitcoin via API Coinbase a cada 15 segundos
- Transformação dos dados JSON em registros estruturados
- Armazenamento automático em banco PostgreSQL

### Dashboard (`dashboard/bitcoin.py`) 
- Visualização em tempo real dos preços
- Gráfico de evolução temporal
- Métricas principais (preço atual, máximo, mínimo)
- Tabela com histórico de dados

### Análise AI (`agents/main.py`)
- Integração com Agno Agent AI
- Queries SQL automatizadas
- Análises de tendências e insights

## 🛠️ Tecnologias Utilizadas

- **Python** - Linguagem principal
- **PostgreSQL** - Banco de dados
- **SQLAlchemy** - ORM para banco de dados
- **Streamlit** - Dashboard interativo
- **Pandas** - Manipulação de dados
- **Requests** - Consumo de API
- **Agno AI** - Análises automatizadas
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## 💻 Estrutura do Projeto

```
bitcoin-etl-pipeline/
├── main_btc.py           # Pipeline ETL principal
├── dashboard/            
│   └── bitcoin.py        # Dashboard Streamlit
├── agents/
│   └── main.py           # Integração Agno AI
├── .env                  # Variáveis de ambiente
└── README.md
```

## 🚀 Como Executar

1. Clone o repositório
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente no arquivo `.env`:
```
DATABASE_KEY=sua_url_postgres
```

4. Execute o pipeline ETL:
```bash
python main_btc.py
```

5. Inicie o dashboard:
```bash
streamlit run dashboard/bitcoin.py
```

## 🤖 Modelo de Dados

```python
class BitcoinDados:
    id: Integer
    valor: Float
    criptomoeda: String
    moeda: String
    timestamp: DateTime
```



