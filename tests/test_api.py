import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["OTEL_SDK_DISABLED"] = "true"

from fastapi.testclient import TestClient
from app.main import app, pedidos_db

client = TestClient(app)


def setup_function():
    pedidos_db.clear()


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "sistema-pedidos-devops"}


def test_listar_pedidos_vazio():
    response = client.get("/api/v1/pedidos")
    assert response.status_code == 200
    assert response.json() == {"total": 0, "pedidos": []}


def test_criar_pedido_sucesso():
    payload = {"cliente": "Maria", "produto": "Teclado Mecânico", "valor": 350.0}
    response = client.post("/api/v1/pedidos", json=payload)
    assert response.status_code == 201
    dados = response.json()
    assert dados["id"] == 1
    assert dados["cliente"] == "Maria"
    assert dados["status"] == "confirmado"


def test_criar_pedido_acima_do_limite():
    payload = {"cliente": "João", "produto": "Servidor Enterprise", "valor": 60000.0}
    response = client.post("/api/v1/pedidos", json=payload)
    assert response.status_code == 400
    assert "limite" in response.json()["detail"].lower()


def test_criar_pedido_dados_invalidos():
    payload = {"cliente": "A", "produto": "X", "valor": -10}
    response = client.post("/api/v1/pedidos", json=payload)
    assert response.status_code == 422
