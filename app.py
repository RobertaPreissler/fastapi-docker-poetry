
from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
import secrets
import sqlite3

app = FastAPI()

security = HTTPBasic()

USUARIO_CORRETO = "roberta"
SENHA_CORRETA = "python123"

BANCO = "tarefas.db"


# Conexão com o banco de dados
def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


# Criar a tabela automaticamente
def criar_tabela():
    conexao = conectar()
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT NOT NULL,
            concluida INTEGER NOT NULL DEFAULT 0
        )
    """)
    conexao.commit()
    conexao.close()


criar_tabela()


# Autenticação básica
def verificar_usuario(
    credenciais: HTTPBasicCredentials = Depends(security)
):
    usuario_correto = secrets.compare_digest(
        credenciais.username, USUARIO_CORRETO
    )
    senha_correta = secrets.compare_digest(
        credenciais.password, SENHA_CORRETA
    )

    if not (usuario_correto and senha_correta):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha incorretos.",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credenciais.username


# Modelo de dados
class Tarefa(BaseModel):
    nome: str
    descricao: str
    concluida: bool = False


# POST - Adicionar tarefa
@app.post("/tarefas")
def adicionar_tarefa(
    tarefa: Tarefa,
    usuario: str = Depends(verificar_usuario)
):
    conexao = conectar()

    cursor = conexao.execute(
        """
        INSERT INTO tarefas (nome, descricao, concluida)
        VALUES (?, ?, ?)
        """,
        (tarefa.nome, tarefa.descricao, int(tarefa.concluida))
    )

    conexao.commit()
    tarefa_id = cursor.lastrowid
    conexao.close()

    return {
        "mensagem": "Tarefa adicionada com sucesso!",
        "id": tarefa_id,
        "tarefa": tarefa
    }


# GET - Listar tarefas com paginação e ordenação
@app.get("/tarefas")
def listar_tarefas(
    page: int = Query(1, ge=1),
    size: int = Query(5, ge=1),
    order_by: str = Query("nome"),
    usuario: str = Depends(verificar_usuario)
):
    if order_by not in ["nome", "descricao"]:
        raise HTTPException(
            status_code=400,
            detail="Campo de ordenação inválido. Use nome ou descricao."
        )

    conexao = conectar()

    total = conexao.execute(
        "SELECT COUNT(*) FROM tarefas"
    ).fetchone()[0]

    inicio = (page - 1) * size

    tarefas = conexao.execute(
        f"""
        SELECT id, nome, descricao, concluida
        FROM tarefas
        ORDER BY {order_by} COLLATE NOCASE
        LIMIT ? OFFSET ?
        """,
        (size, inicio)
    ).fetchall()

    conexao.close()

    return {
        "pagina": page,
        "tamanho": size,
        "total": total,
        "tarefas": [
            {
                "id": tarefa["id"],
                "nome": tarefa["nome"],
                "descricao": tarefa["descricao"],
                "concluida": bool(tarefa["concluida"])
            }
            for tarefa in tarefas
        ]
    }


# PUT - Concluir tarefa pelo ID
@app.put("/tarefas/{tarefa_id}/concluir")
def concluir_tarefa(
    tarefa_id: int,
    usuario: str = Depends(verificar_usuario)
):
    conexao = conectar()

    cursor = conexao.execute(
        "UPDATE tarefas SET concluida = 1 WHERE id = ?",
        (tarefa_id,)
    )

    conexao.commit()

    if cursor.rowcount == 0:
        conexao.close()
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada."
        )

    tarefa = conexao.execute(
        "SELECT id, nome, descricao, concluida FROM tarefas WHERE id = ?",
        (tarefa_id,)
    ).fetchone()

    conexao.close()

    return {
        "mensagem": "Tarefa concluída com sucesso!",
        "tarefa": {
            "id": tarefa["id"],
            "nome": tarefa["nome"],
            "descricao": tarefa["descricao"],
            "concluida": bool(tarefa["concluida"])
        }
    }


# DELETE - Remover tarefa pelo ID
@app.delete("/tarefas/{tarefa_id}")
def remover_tarefa(
    tarefa_id: int,
    usuario: str = Depends(verificar_usuario)
):
    conexao = conectar()

    cursor = conexao.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (tarefa_id,)
    )

    conexao.commit()
    conexao.close()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada."
        )

    return {
        "mensagem": "Tarefa removida com sucesso!"
    }
