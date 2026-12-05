"""API REST mínima de uma lista de tarefas (TODO list) — Exercício 4.1.

Armazenamento em memória (dicionário): os dados somem quando o servidor reinicia.
Execute com:  python3 -m uvicorn app.main:app --port 8000
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas", version="1.0")


class TarefaCriar(BaseModel):
    """Corpo do POST: só o título; a tarefa nasce não concluída."""
    titulo: str


class TarefaAtualizar(BaseModel):
    """Corpo do PUT: substitui título e status."""
    titulo: str
    concluida: bool


class Tarefa(BaseModel):
    """Recurso 'tarefa' devolvido pela API."""
    id: int
    titulo: str
    concluida: bool


tarefas: dict[int, Tarefa] = {}
proximo_id = 1


@app.get("/health")
def health():
    """Verifica se a API está no ar."""
    return {"status": "ok"}


@app.post("/tarefas", status_code=201, response_model=Tarefa)
def criar_tarefa(dados: TarefaCriar):
    """Cria uma tarefa nova (concluida = false) e devolve 201."""
    global proximo_id
    tarefa = Tarefa(id=proximo_id, titulo=dados.titulo, concluida=False)
    tarefas[tarefa.id] = tarefa
    proximo_id += 1
    return tarefa


@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas():
    """Lista todas as tarefas."""
    return list(tarefas.values())


@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int):
    """Devolve uma tarefa pelo id, ou 404 se não existir."""
    if tarefa_id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefas[tarefa_id]


@app.put("/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, dados: TarefaAtualizar):
    """Substitui título e status de uma tarefa, ou 404 se não existir."""
    if tarefa_id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa = Tarefa(id=tarefa_id, titulo=dados.titulo, concluida=dados.concluida)
    tarefas[tarefa_id] = tarefa
    return tarefa
