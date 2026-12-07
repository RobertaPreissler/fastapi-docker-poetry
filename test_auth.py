
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


# Teste de autenticação com credenciais corretas
def test_autenticacao_sucesso():
    resposta = client.get(
        "/tarefas",
        auth=("roberta", "python123")
    )

    assert resposta.status_code == 200
    dados = resposta.json()
    assert "tarefas" in dados
    assert "pagina" in dados


# Teste de autenticação com credenciais incorretas
def test_autenticacao_erro():
    resposta = client.get(
        "/tarefas",
        auth=("usuario_invalido", "senha_errada")
    )

    assert resposta.status_code == 401
    assert resposta.json()["detail"] == "Usuário ou senha incorretos."
