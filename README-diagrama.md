# Diagrama de Containerização da API FastAPI

## Objetivo

Este documento explica o diagrama de containerização da API de tarefas desenvolvida com FastAPI, Docker, Docker Compose e Poetry. O diagrama apresenta duas etapas relacionadas: a construção da imagem Docker e a execução da aplicação em um container, incluindo o caminho percorrido por uma requisição HTTP.

> **Observação sobre o nome do arquivo:** o enunciado usa `main.py` como exemplo genérico. Neste projeto, o código-fonte da aplicação está no arquivo `app.py`. Por isso, o comando de inicialização utiliza `uvicorn app:app`.

## Arquivos e componentes

- **`app.py` — código-fonte:** contém a aplicação FastAPI, suas rotas e a lógica de gerenciamento de tarefas.
- **`Dockerfile` — receita da imagem:** descreve como preparar o ambiente com Python, instalar o Poetry, instalar as dependências declaradas em `pyproject.toml` e copiar o código da aplicação.
- **`pyproject.toml` e `poetry.lock` — dependências:** declaram as bibliotecas do projeto e registram as versões resolvidas para tornar a instalação mais reproduzível.
- **Imagem Docker — pacote executável:** é o resultado do processo de build. Ela reúne o ambiente Python, as dependências instaladas e os arquivos necessários para iniciar a API.
- **`docker-compose.yml` — configuração do serviço:** define como construir/usar a imagem e executar o serviço, incluindo mapeamento de portas, volume, variáveis de ambiente e comando.
- **Container — aplicação em execução:** é a instância criada a partir da imagem. Neste projeto, o container chama-se `fastapi-tarefas`.
- **Portas — comunicação:** o mapeamento `8000:8000` publica a porta 8000 da máquina host na porta 8000 do container.

## Como os componentes se conectam

### 1. Código e construção da imagem

O arquivo `Dockerfile` define as instruções para montar o ambiente. Durante o build, o Docker utiliza o `pyproject.toml` e o `poetry.lock` para instalar as dependências e copia o `app.py` para dentro da imagem. O resultado é a imagem `fastapi-docker-poetry-api`.

### 2. Imagem e container

O `docker-compose.yml` descreve o serviço `api`. Ao executar `docker compose up -d`, o Docker Compose cria e inicia um container a partir da imagem construída. O container mantém a aplicação isolada do ambiente principal, mas permite a comunicação por meio das portas publicadas.

### 3. Inicialização da aplicação

O comando do serviço inicia o servidor Uvicorn com `uvicorn app:app --host 0.0.0.0 --port 8000`. O primeiro `app` indica o módulo Python, correspondente ao arquivo `app.py`; o segundo `app` indica o objeto FastAPI definido nesse módulo. O servidor escuta em todas as interfaces do container, na porta 8000.

### 4. Caminho de uma requisição HTTP

1. Um cliente, como um navegador, envia uma requisição para `http://127.0.0.1:8000`.
2. A máquina host recebe a conexão na porta 8000.
3. A regra `8000:8000` configurada no Compose encaminha a conexão para a porta 8000 do container.
4. O Uvicorn recebe a requisição e a encaminha à aplicação FastAPI carregada a partir de `app.py`.
5. A API processa a rota solicitada e devolve a resposta pelo mesmo caminho ao cliente.

## Comandos principais

Na pasta do projeto, os comandos usados para construir, iniciar, verificar e parar o serviço são:

```bash
docker compose build
docker compose up -d
docker compose ps
docker compose logs -f api
docker compose down
```

A documentação interativa da API fica disponível em:

<http://127.0.0.1:8000/docs>

## Arquivos do diagrama

- `diagrama-containerizacao-fastapi.png`
- `diagrama-containerizacao-fastapi.pdf`

O diagrama foi organizado para distinguir o fluxo de build (código e arquivos de configuração até a imagem) do fluxo de execução e acesso (Compose, container, portas e requisição HTTP).
