\# API de Tarefas com FastAPI, Docker e Poetry



\## Sobre o projeto



Este projeto consiste em uma API REST para gerenciamento de tarefas, desenvolvida com Python e FastAPI, utilizando SQLite para persistência dos dados.



A aplicação é executada em containers Docker, com gerenciamento de dependências por meio do Poetry.



\## Tecnologias utilizadas



\- Python 3.12

\- FastAPI

\- Uvicorn

\- SQLite

\- Docker

\- Docker Compose

\- Poetry



\## Estrutura do projeto



```text

fastapi-docker-poetry/

├── app.py

├── Dockerfile

├── docker-compose.yml

├── pyproject.toml

├── poetry.lock

├── .dockerignore

└── README.md

```



\## Como executar o projeto



\### 1. Clonar o repositório



```bash

git clone URL\_DO\_REPOSITORIO

cd fastapi-docker-poetry

```



\### 2. Construir a imagem Docker



```bash

docker compose build

```



\### 3. Iniciar a aplicação



```bash

