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
```

Após a inicialização dos containers, os serviços estarão disponíveis em:
- **Documentação Interativa (Swagger UI):** `http://localhost:8000/docs`
- **Health Check:** `http://localhost:8000/health`
- **Interface do Jaeger (Traces Distribuídos):** `http://localhost:16686`

### 2. Testando os Endpoints da API

- **Verificar saúde da aplicação:**
  ```bash
  curl http://localhost:8000/health
  ```
- **Criar um pedido (gera spans hierárquicos `processar_pedido` -> `validar_estoque` e `processar_pagamento`):**
  ```bash
  curl -X POST http://localhost:8000/api/v1/pedidos \
    -H "Content-Type: application/json" \
    -d '{"cliente": "Maria", "produto": "Teclado Mecânico", "valor": 350.0}'
  ```
- **Listar pedidos cadastrados:**
  ```bash
  curl http://localhost:8000/api/v1/pedidos
  ```

---

## Estratégia de Versionamento e Organização das Branches

O projeto adota o fluxo **GitHub Flow** baseado em *feature branches* e revisão via **Pull Requests**:

- **`main`:** Branch principal e estável do projeto. Recebe código exclusivamente via Pull Requests após validação automática da esteira de CI/CD.
- **`feat/*`:** Branches temporárias criadas para o desenvolvimento isolado de novas funcionalidades, infraestrutura ou documentação:
  - `feat/infra-api-cicd`: Estruturação da API FastAPI, instrumentação OpenTelemetry, Docker Compose e pipeline do GitHub Actions.
  - `feat/tests-docs`: Implementação da suíte de testes automatizados (`tests/test_api.py`) e documentação do projeto.
- **Padrão de Commits:** Uso de mensagens semânticas (`feat:`, `test:`, `docs:`) para rastreabilidade do histórico.

---

## Descrição do Pipeline de CI/CD

A esteira de integração e entrega contínua está configurada em `.github/workflows/` e é acionada automaticamente em eventos de `push` e `pull_request`:

1. **Checkout & Setup:** Prepara o ambiente Ubuntu com Python 3.12 e instala as dependências do `requirements.txt`.
2. **Análise Estática de Segurança (DevSecOps — Bandit):** Verifica o código-fonte em busca de falhas comuns de segurança antes da execução dos testes.
3. **Testes Automatizados (Pytest):** Executa a suíte de testes de integração e validação de regras de negócio da API.
4. **Build e Publicação de Artefato (CD):** Em merges na branch `main`, realiza o build da imagem Docker e publica o pacote no **GitHub Container Registry (GHCR)**.

---

## Informações sobre os Testes Automatizados

Os testes estão localizados em `tests/test_api.py` e utilizam o `TestClient` do FastAPI com a variável `OTEL_SDK_DISABLED="true"` para isolar a execução unitária:

- `test_health_check`: Valida o status `200 OK` e o payload do endpoint `/health`.
- `test_listar_pedidos_vazio`: Garante que a listagem inicial retorna lista vazia (`total: 0`).
- `test_criar_pedido_sucesso`: Testa a criação de um pedido válido (`201 Created`) e a geração de ID e status `confirmado`.
- `test_criar_pedido_acima_do_limite`: Valida a regra de negócio que bloqueia pedidos acima de R\$ 50.000,00 (`400 Bad Request`).
- `test_criar_pedido_dados_invalidos`: Verifica a validação de schema do Pydantic para valores negativos ou campos curtos (`422 Unprocessable Entity`).

Para rodar os testes localmente:

```bash
pytest -v
```

---

## Processo de Construção e Localização do Artefato Gerado

- **Construção (Build):** A imagem da aplicação é empacotada a partir do `Dockerfile` na raiz do repositório, configurada para rodar com o usuário sem privilégios administrativos (`appuser`) por boas práticas de segurança.
- **Localização do Artefato:** Após a aprovação na esteira da branch `main`, a imagem Docker gerada é publicada automaticamente na aba **Packages** do repositório no **GitHub Container Registry (GHCR)**:
  - Repositório do pacote: `ghcr.io/kauanskz/seminario-opentelemetry`
  - Link direto: `https://github.com/kauanSKZ/seminario-opentelemetry/pkgs/container/seminario-opentelemetry`

---

## Estratégia de Implantação e Atualização

- **Implantação (Deploy):** Baseada em containers imutáveis versionados no GHCR e orquestrados via `docker-compose.yml` em rede isolada, conectando o serviço da API ao coletor/interface do Jaeger.
- **Atualização e Rollback:** Novas versões são disponibilizadas através de Pull Requests mesclados na `main`, que geram uma nova tag de imagem no registro. Caso uma atualização apresente instabilidade, o rollback é imediato bastando apontar o `docker-compose.yml` para a tag anterior estável da imagem no GHCR e reiniciar o container (`docker compose up -d`).

---

## Evidências de Execução do GitHub Actions

O histórico completo das execuções da esteira (workflows) está disponível publicamente na aba **Actions** do repositório:

- **Painel Geral do GitHub Actions:** `https://github.com/kauanSKZ/seminario-opentelemetry/actions`
- **Execução com Falha (Commit `4c06377` / `223bcd7`):** Falha detectada automaticamente na etapa de testes (`ModuleNotFoundError: No module named 'app'` durante a coleta do Pytest antes do ajuste de `sys.path`), bloqueando a integração até a correção:
  - `https://github.com/kauanSKZ/seminario-opentelemetry/commit/4c06377`
- **Execução Bem-Sucedida (Commit `bac26a8` e Merge na `main`):** Todas as etapas (Bandit, Pytest e Build/Push de imagem) aprovadas com sucesso:
  - `https://github.com/kauanSKZ/seminario-opentelemetry/commit/bac26a8`
