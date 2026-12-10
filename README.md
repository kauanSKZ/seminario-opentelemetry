# API de Pedidos — Observabilidade (OpenTelemetry + Jaeger) & DevOps CI/CD

Projeto unificado de **Seminário e Projeto Final** que demonstra a aplicação prática de **Observabilidade Distribuída** com **OpenTelemetry e Jaeger** integrada a uma API REST de gerenciamento de pedidos em **FastAPI**, com containerização via **Docker Compose** e esteira automatizada de **CI/CD + DevSecOps** no **GitHub Actions**.

---

## Integrantes do Grupo

- **Kauan Rodrigues** (`@kauanSKZ`)
- **Vinicius** (`@Vinicius54682`)

---

## Tecnologias e Ferramentas Utilizadas

- **Linguagem & Framework:** Python 3.12, FastAPI, Uvicorn, Pydantic
- **Observabilidade:** OpenTelemetry SDK/API, OTLP/HTTP Exporter, Jaeger All-in-One
- **Testes Automatizados:** Pytest, FastAPI TestClient (`httpx`)
- **Segurança (DevSecOps):** Bandit (SAST — análise estática de vulnerabilidades)
- **Containerização & Orquestração:** Docker (multi-stage/não-root com `appuser`) e Docker Compose
- **CI/CD & Registro de Artefatos:** GitHub Actions e GitHub Container Registry (`GHCR`)

---

## Instruções para Executar a Aplicação e Testar a API

### 1. Subindo o ambiente com Docker Compose

Na raiz do projeto, execute:

```bash
docker compose up -d --build
