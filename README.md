# teste-python

Teste Backend Python SouJunior.

## 📌 Sobre o Projeto
O desafio no qual esse projeto se baseia pode ser encontrado [aqui](./DESAFIO.md).

## 🛠️ Tecnologias Utilizadas
- **Python 3.9+**
- **FastAPI**: Framework web moderno e rápido.
- **Uvicorn**: Servidor ASGI de alta performance.
- **Pydantic**: Validação de dados e gerenciamento de schemas.
- **SQLAlchemy**: Mapeamento objeto-relacional para banco de dados.

## ⚙️ Instalação e Configuração

Siga os passos abaixo para configurar o ambiente de desenvolvimento em sua máquina:

### 1. Clonar o repositório
Projeto está no repositório [https://github.com/jailsonsf/teste-python](https://github.com/jailsonsf/teste-python)

```bash
git clone https://github.com/jailsonsf/teste-python.git
cd teste-python
```

### 2. Criar o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Rodando o projeto

```bash
uvicorn src.main:app --reload
```

### 5. Documentação
Agora que o projeto está rodando (Por padrão está rodando na porta 8000) acessar a documentação da API pelo Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 6. Estrutura de pastas
```
.
└── src
    ├── api
    │   └── routes
    ├── database
    ├── models
    ├── repositories
    ├── schemas
    └── services
```
