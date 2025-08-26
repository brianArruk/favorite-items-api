# Favorites API

API REST construída com **FastAPI** + **PostgreSQL** para gerenciamento de clientes e seus produtos favoritos.  
A API utiliza **Docker & Docker Compose** para configuração do ambiente e **JWT (Bearer Token)** para autenticação, busca dados de produtos na **FakeStore API** e suporta **cache em memória** para melhor performance.  

---

## Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [PostgreSQL](https://www.postgresql.org/)
- [Docker & Docker Compose](https://www.docker.com/)
- [HTTPX](https://www.python-httpx.org/) (requisições externas)
- [JWT (JOSE)](https://python-jose.readthedocs.io/)

---

## Documentação

### A documentação automática gerada pode ser acessada localmente acessada por:
 - http://localhost:8000/docs (Swagger UI)
 - http://localhost:8000/redoc (ReDoc)

### Ou pelo link de deploy (Não sei até quando deixarei online): 
 - https://favorite-items-api-production.up.railway.app/docs (Swagger UI)
 - https://favorite-items-api-production.up.railway.app/redoc (ReDoc)

## Executando o Projeto 
#### Localmente via Docker

```hash
docker-compose up --build
```

#### Localmente sem Docker

```hash
python -m venv venv
venv\Scripts\activate 

pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Autenticação
#### A API usa OAuth2 com JWT (Bearer Token).
 1. Faça login enviando CLIENT_ID e CLIENT_SECRET:

  ```http
  POST /auth/token
  Authorization: Basic <base64(client_id:client_secret)>
  ```
 2. Resposta:

  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1...",
    "token_type": "bearer"
  }
  ```

 3. Use o token retornado no Authorization Header em todos endpoints:

  ```makefile
  Authorization: Bearer <token>
  ```

## Endpoints

###  Auth
| Método | Rota         | Descrição             |
|--------|-------------|-----------------------|
| `POST` | `/auth/token` | Gera token de acesso |

---

###  Customers
| Método  | Rota                 | Descrição                 |
|---------|----------------------|---------------------------|
| `POST`  | `/customers/`        | Cria um cliente           |
| `GET`   | `/customers/`        | Lista todos os clientes   |
| `GET`   | `/customers/{id}`    | Detalhes de um cliente    |
| `PUT`   | `/customers/{id}`    | Atualiza um cliente       |
| `DELETE`| `/customers/{id}`    | Remove um cliente         |



###  Favorites
| Método   | Rota                                  | Descrição                              |
| -------- | ------------------------------------- | -------------------------------------- |
| `POST`   | `/favorites/{client_id}`              | Adiciona produto aos favoritos         |
| `GET`    | `/favorites/{client_id}`              | Lista favoritos do cliente (com cache) |
| `DELETE` | `/favorites/{client_id}/{product_id}` | Remove um produto dos favoritos        |


### Collection do Postman dentro da pasta "postman" na raiz do projeto com todas as requições do projeto
