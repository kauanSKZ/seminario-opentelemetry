# API de Pedidos — Observabilidade (OpenTelemetry + Jaeger) & DevOps CI/CD

Projeto unificado de **Seminário e Projeto Final** demonstrando instrumentação distribuída com **OpenTelemetry + Jaeger** integrada a uma API REST em **FastAPI**, containerização com **Docker Compose** e esteira automatizada **CI/CD + DevSecOps** no **GitHub Actions**.

## Arquitetura do Sistema

- **API REST (FastAPI):** Endpoints de monitoramento (`/health`) e gerenciamento de pedidos (`/api/v1/pedidos`).
- **Observabilidade (OpenTelemetry + Jaeger):** Rastreamento distribuído com spans hierárquicos (`processar_pedido` -> `validar_estoque` e `processar_pagamento`) exportados via OTLP/HTTP.
- **Containerização (Docker & Docker Compose):** Imagem executada com usuário não-root (`appuser`) e orquestração completa em rede isolada.
- **Esteira CI/CD (GitHub Actions):**
  - Análise estática de segurança (**Bandit** - DevSecOps).
  - Execução de testes automatizados (**Pytest**).
  - Build e publicação automática da imagem no **GitHub Container Registry (GHCR)**.

## Como Executar com Docker Compose

```bash
docker compose up -d --build
