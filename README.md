# Exercício 4.1 — API REST de uma TODO list

**Aluna:** Flavia Rios
**Disciplina:** IDP-TD 2026 — Transformação Digital no Governo

API REST mínima, em FastAPI, para uma lista de tarefas. O armazenamento é em memória (um dicionário Python), então os dados são apagados quando o servidor reinicia.

## Recurso `tarefa`

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | int | identificador, gerado automaticamente a partir de 1 |
| `titulo` | str | descrição da tarefa |
| `concluida` | bool | `false` ao criar |

## Endpoints

| Método | Caminho | O que faz | Status |
|---|---|---|---|
| GET | `/health` | verifica se a API está no ar | 200 `{"status":"ok"}` |
| POST | `/tarefas` | cria uma tarefa a partir de `{"titulo": "..."}` | 201 |
| GET | `/tarefas` | lista todas as tarefas | 200 |
| GET | `/tarefas/{id}` | devolve uma tarefa | 200 ou 404 |
| PUT | `/tarefas/{id}` | substitui `titulo` e `concluida` | 200 ou 404 |

## Como executar

    python3 -m pip install -r requirements.txt
    python3 -m uvicorn app.main:app --port 8000

A API fica em http://localhost:8000 e a documentação interativa em http://localhost:8000/docs.

## Validação

Com a API recém-iniciada (store vazio), em outro terminal dentro do repositório:

    autograde validar 4.1
