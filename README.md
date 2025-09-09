
# FastAPI + MongoDB (Docker Compose) — CRUD de Usuários

API simples em FastAPI conectada ao MongoDB usando Motor, implementando CRUD completo de usuários com validação, filtros, paginação e tratamento de erros.




## Pré requisitos:
- Docker e Docker Compose instalados
- Python 3.11 (dentro do container)
- Navegador para acessar Swagger UI
## Estrutura do Projeto:
    fastapi-mongo-api/
    │
    ├─ app/
    │   ├─ main.py           # Endpoints CRUD
    │   ├─ database.py       # Conexão MongoDB
    │   └─ models.py         # Modelos Pydantic
    │
    ├─ requirements.txt      # Dependências Python
    ├─ Dockerfile            # Imagem da API
    └─ docker-compose.yml    # Serviços Docker (API + Mongo)

## Como Rodar:
1- Subir os containers:

    docker compose up --build
2- Acessar Swagger UI:
    
    http://localhost:8000/docs
Interface para testar todos os endpoints diretamente no navegador.



## Endpoints e Exemplos:
1️⃣ Criar Usuário — POST  `/users`

Request:

    {
    "name": "Douglas",
    "email": "douglas@example.com",
    "age": 30,
    "is_active": true
    }

Response (201 Created):

    {
    "_id": "64f1abc1234567890def1234",
    "name": "Douglas",
    "email": "douglas@example.com",
    "age": 30,
    "is_active": true
    }

Erros possíveis:

- 409 → Email já cadastrado

- 422 → Dados inválidos (validação Pydantic)

2️⃣ Listar Usuários — GET `/users`

Query params opcionais:

- q → busca por nome
- min_age / max_age → filtro por idade
- is_active → true/false
- page → número da página
- limit → quantidade por página

Response (200 OK):

    [
        {
            "_id": "64f1abc1234567890def1234",
            "name": "Douglas",
            "email": "douglas@example.com",
            "age": 30,
            "is_active": true
        }
    ]


3️⃣ Buscar por ID — GET `/users/{id}`

Response (200 OK):

    {
    "_id": "64f1abc1234567890def1234",
    "name": "Douglas",
    "email": "douglas@example.com",
    "age": 30,
    "is_active": true
    }

Erros possíveis:

- 400 → ID inválido 

- 404 → Usuário não encontrado

4️⃣ Atualizar Usuário — PUT `/users/{id}`

Request:

    {
    "name": "Douglas Galhardo",
    "email": "douglas.novo@example.com",
    "age": 31,
    "is_active": true
    }


Response (200 OK):

    {
    "_id": "64f1abc1234567890def1234",
    "name": "Douglas Galhardo",
    "email": "douglas.novo@example.com",
    "age": 31,
    "is_active": true
    }

Erros possíveis:

- 400 → ID inválido
- 404 → Usuário não encontrado
- 409 → Email já cadastrado em outro usuário

5️⃣ Excluir Usuário — DELETE `/users/{id}`

Response (204 No Content)

Erros possíveis:
- 400 → ID inválido
- 404 → Usuário não encontrado
