# RPA Import Project

Automação RPA para login, download, leitura e inserção de dados em site e banco SQLite.

## Instalação

```bash
git clone <seu-repositorio>
cd rpa_import_project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Crie o arquivo `.env` com base em `.env.example` e configure suas variáveis.

## Execução

```bash
python src/main.py
```

## Estrutura

- src/config: configuração e variáveis de ambiente
- src/logger: logs persistentes em SQLite
- src/db: banco de dados e ingestão de planilha
- src/rpa: automação Selenium
