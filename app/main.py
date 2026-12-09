import os
import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

OTLP_ENDPOINT = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4318/v1/traces")

resource = Resource.create({"service.name": "sistema-pedidos-devops"})
provider = TracerProvider(resource=resource)

if os.getenv("OTEL_SDK_DISABLED", "false").lower() != "true":
    exporter = OTLPSpanExporter(endpoint=OTLP_ENDPOINT)
    provider.add_span_processor(BatchSpanProcessor(exporter))

trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

app = FastAPI(
    title="API de Pedidos - Observabilidade & DevOps",
    description="API REST instrumentada com OpenTelemetry/Jaeger e esteira CI/CD.",
    version="1.0.0",
)

pedidos_db = []


class PedidoIn(BaseModel):
    cliente: str = Field(..., min_length=2, example="Kauan")
    produto: str = Field(..., min_length=2, example="Notebook DevOps")
    valor: float = Field(..., gt=0, example=4500.00)


@app.get("/health", tags=["Monitoramento"])
def health_check():
    return {"status": "healthy", "service": "sistema-pedidos-devops"}


@app.get("/api/v1/pedidos", tags=["Pedidos"])
def listar_pedidos():
    with tracer.start_as_current_span("listar_pedidos") as span:
        span.set_attribute("pedidos.total", len(pedidos_db))
        return {"total": len(pedidos_db), "pedidos": pedidos_db}


@app.post("/api/v1/pedidos", status_code=201, tags=["Pedidos"])
def criar_pedido(pedido: PedidoIn):
    with tracer.start_as_current_span("processar_pedido") as root_span:
        pedido_id = len(pedidos_db) + 1
        root_span.set_attribute("pedido.id", pedido_id)
        root_span.set_attribute("pedido.cliente", pedido.cliente)
        root_span.set_attribute("pedido.valor", pedido.valor)

        with tracer.start_as_current_span("validar_estoque") as span_estoque:
            time.sleep(0.05)
            span_estoque.set_attribute("estoque.disponivel", True)

        with tracer.start_as_current_span("processar_pagamento") as span_pagamento:
            time.sleep(0.08)
            if pedido.valor > 50000:
                span_pagamento.set_attribute("pagamento.status", "recusado_limite")
                raise HTTPException(status_code=400, detail="Valor excede o limite permitido.")
            span_pagamento.set_attribute("pagamento.status", "aprovado")

        novo_pedido = {
            "id": pedido_id,
            "cliente": pedido.cliente,
            "produto": pedido.produto,
            "valor": pedido.valor,
            "status": "confirmado",
        }
        pedidos_db.append(novo_pedido)
        return novo_pedido
