# API de Pessoas e Endereços - MVC

API em **FastAPI** com **SQLite em memória** para cadastrar pessoas e seus endereços, usando arquitetura **MVC** (Model-View-Controller).

## 📁 Estrutura do Projeto

```
├─ app/
│  ├─ main.py                      # Inicialização da aplicação
│  ├─ database.py                  # Engine SQLite, criação de tabelas e sessão
│  ├─ models.py                    # Modelos SQLModel e DTOs (Create/Update/Read)
│  ├─ controllers/
│  │  ├─ person_controller.py      # Rotas para Pessoa
│  │  └─ address_controller.py     # Rotas para Endereço
│  ├─ services/
│  │  ├─ person_service.py         # Regras de negócio para Pessoa
│  │  └─ address_service.py        # Regras de negócio para Endereço
│  └─ repositories/
│     ├─ person_repository.py      # Acesso ao BD (CRUD) para Pessoa
│     └─ address_repository.py     # Acesso ao BD (CRUD) para Endereço
├─ main.py                         # Ponto de entrada (importa app.main.app)
├─ requirements.txt                # Dependências
└─ README.md
```

## 🏗️ Arquitetura MVC

```
HTTP (FastAPI Router)
   ↓
Controller (rotas HTTP)
   ↓
Service (regras de negócio)
   ↓
Repository (acesso ao BD)
   ↓
Database (SQLModel + SQLite em memória)
```

### Fluxo:
1. **Controller** recebe requisição HTTP, injeta dependências
2. **Service** aplica regras de negócio (validações, verificações)
3. **Repository** executa operações CRUD via SQLModel
4. **Database** gerencia sessões e engine SQLite

## 📋 Requisitos

- Python 3.10+
- pip

## 🚀 Instalação e Execução

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar (Windows)
.venv\Scripts\activate

# Ativar (Linux/Mac)
source .venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Rodar servidor
uvicorn main:app --reload
```

Acesse:
- **API**: http://127.0.0.1:8000
- **Swagger Docs**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 📌 Endpoints

### Pessoas
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/pessoas` | Criar pessoa |
| GET | `/pessoas` | Listar pessoas com endereços |
| GET | `/pessoas/{pessoa_id}` | Obter pessoa com endereços |
| PATCH | `/pessoas/{pessoa_id}` | Atualizar pessoa |
| DELETE | `/pessoas/{pessoa_id}` | Deletar pessoa |

### Endereços
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/enderecos` | Criar endereço |
| GET | `/enderecos` | Listar endereços |
| GET | `/enderecos/{endereco_id}` | Obter endereço |
| GET | `/enderecos/pessoa/{pessoa_id}` | Listar endereços de uma pessoa |
| PATCH | `/enderecos/{endereco_id}` | Atualizar endereço |
| DELETE | `/enderecos/{endereco_id}` | Deletar endereço |

## 💡 Exemplos de Uso

### Criar Pessoa
```bash
curl -X POST http://127.0.0.1:8000/pessoas \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "idade": 30,
    "email": "joao@example.com"
  }'
```

### Criar Endereço
```bash
curl -X POST http://127.0.0.1:8000/enderecos \
  -H "Content-Type: application/json" \
  -d '{
    "logradouro": "Rua A",
    "numero": "123",
    "estado": "SP",
    "cidade": "São Paulo",
    "bairro": "Centro",
    "pessoa_id": 1
  }'
```

### Listar Pessoa com Endereços
```bash
curl http://127.0.0.1:8000/pessoas/1
```

### Listar Todas as Pessoas com Endereços
```bash
curl http://127.0.0.1:8000/pessoas
```

## ✨ Características

- ✅ **Arquitetura MVC limpa** - Separação de concerns
- ✅ **SQLite em memória** - Dados não persistem após reiniciar
- ✅ **Genéricos (TypeVar)** - Repository e Service reutilizáveis
- ✅ **DTOs** - Models separados para Create/Update/Read
- ✅ **Validações** - Email único, pessoa existe ao criar endereço
- ✅ **Tratamento de erros** - HTTPException com status codes
- ✅ **Injeção de dependência** - FastAPI Depends
- ✅ **Documentação automática** - Swagger e ReDoc

## 📝 Notas

- Base de dados em memória: dados são perdidos ao reiniciar o servidor
- Para usar banco persistente, altere `database.py`: `sqlite_url = "sqlite:///data.db"`
- Para PostgreSQL: `pip install psycopg[binary]` e altere `sqlite_url`
