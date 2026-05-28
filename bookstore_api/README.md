# 📚 Bookstore API

API REST para gerenciamento de uma livraria, construída com **FastAPI**, **SQLAlchemy** e **Alembic**.

---

## Estrutura do projeto

```
bookstore_api/
├── app/
│   ├── core/
│   │   ├── config.py        # Configurações via variáveis de ambiente
│   │   └── security.py      # JWT, hashing, dependências de auth
│   ├── db/
│   │   └── database.py      # Engine, sessão e Base do SQLAlchemy
│   ├── models/              # Modelos SQLAlchemy
│   │   ├── book.py          # Book, Author, Category
│   │   └── user.py          # User, Customer, Admin (Joined Table Inheritance)
│   ├── schemas/             # Schemas Pydantic (request/response)
│   │   ├── book.py
│   │   ├── author.py
│   │   └── user.py
│   ├── repositories/        # Queries ao banco de dados
│   │   ├── book_repository.py
│   │   ├── author_repository.py
│   │   └── user_repository.py
│   └── routers/             # Endpoints FastAPI
│       ├── auth.py
│       ├── books.py
│       ├── authors.py
│       └── users.py
├── alembic/                 # Migrações de banco
├── main.py
├── requirements.txt
└── .env.example
```

---

## Instalação

```bash
# 1. Crie e ative o virtualenv
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env com suas configurações

# 4. Rode as migrações
alembic upgrade head

# 5. Inicie o servidor
uvicorn main:app --reload
```

---

## Endpoints principais

| Método | Rota | Acesso | Descrição |
|--------|------|--------|-----------|
| POST | `/auth/login` | Público | Login e geração de token JWT |
| POST | `/users/register` | Público | Cadastro de customer |
| GET | `/books/` | Público | Listar livros (com filtros) |
| GET | `/books/{id}` | Público | Detalhe do livro |
| POST | `/books/` | Admin | Cadastrar livro |
| PATCH | `/books/{id}/stock` | Admin | Atualizar estoque |
| POST | `/authors/` | Admin | Cadastrar autor |
| POST | `/categories/` | Admin | Cadastrar categoria |
| POST | `/users/admins` | Super Admin | Criar novo admin |

Documentação interativa disponível em: `http://localhost:8000/docs`

---

## Autenticação

A API usa **JWT Bearer Token**. Após o login, inclua o token no header:

```
Authorization: Bearer <seu_token>
```

### Níveis de permissão de Admin

| Nível | Descrição |
|-------|-----------|
| `stock_manager` | Pode alterar estoque dos livros |
| `catalog_manager` | Pode criar/editar livros, autores e categorias |
| `super` | Acesso total, incluindo criação de outros admins |
