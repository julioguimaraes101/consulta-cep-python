# 🔎 Consulta de CEP — Python, FastAPI, ViaCEP e SQLite

Aplicação completa para consulta de endereços a partir de CEPs brasileiros, utilizando a API ViaCEP.

O projeto começou como uma aplicação de linha de comando em Python e evoluiu para uma aplicação com **API REST desenvolvida em FastAPI**, persistência em **SQLite** e uma **interface web responsiva desenvolvida com HTML, CSS e JavaScript**.

O objetivo do projeto é praticar conceitos de desenvolvimento backend, integração com APIs externas, banco de dados, criação de APIs REST e integração entre frontend e backend.

---

## 🚀 Funcionalidades

- 🔎 Consulta de CEP através da API ViaCEP
- ✅ Validação de CEP
- 🔢 Aceita CEP com ou sem hífen
- 💾 Armazenamento dos endereços em SQLite
- 🚫 Evita registros duplicados
- ⚡ Consulta o banco local antes de realizar uma nova requisição externa
- 📋 Histórico de CEPs consultados
- 🗑️ Exclusão individual de registros do histórico
- 🧹 Limpeza completa do histórico
- 🗺️ Filtro de endereços por UF na versão CLI
- ⚠️ Tratamento de CEP inválido ou inexistente
- 💻 Interface de linha de comando (CLI)
- 🌐 Interface web para consulta de CEP
- 🔌 API REST desenvolvida com FastAPI
- 📖 Documentação automática da API com Swagger

---

## 🛠️ Tecnologias utilizadas

### Backend

- Python
- FastAPI
- Uvicorn
- Requests
- SQLite
- API ViaCEP

### Frontend

- HTML5
- CSS3
- JavaScript
- Fetch API

### Ferramentas

- Git
- GitHub
- VS Code

---

## 📁 Estrutura do projeto

```text
consulta-cep-python/
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── api.py
├── cep_service.py
├── database.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### `api.py`

Responsável pela API REST desenvolvida com FastAPI.

Disponibiliza endpoints para consulta de CEPs, leitura do histórico e exclusão de registros.

### `cep_service.py`

Responsável pela validação e normalização dos CEPs, comunicação com a API ViaCEP e integração com a camada de dados.

### `database.py`

Responsável pela persistência dos dados utilizando SQLite, incluindo armazenamento, consulta e exclusão de registros.

### `main.py`

Mantém a versão de linha de comando (CLI), permitindo utilizar o projeto diretamente pelo terminal.

### `frontend/`

Contém a interface web da aplicação.

O JavaScript utiliza `fetch()` para consumir os endpoints disponibilizados pelo backend FastAPI.

---

## 🔌 Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está funcionando |
| GET | `/cep/{cep}` | Consulta um CEP |
| GET | `/historico` | Retorna o histórico de consultas |
| DELETE | `/historico` | Remove todo o histórico |
| DELETE | `/historico/{cep}` | Remove um CEP específico |

---

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/julioguimaraes101/consulta-cep-python.git
```

Entre na pasta:

```bash
cd consulta-cep-python
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

# 🌐 Executando a API

Com o ambiente virtual ativado, execute:

```bash
uvicorn api:app --reload
```

A API estará disponível localmente em:

```text
http://127.0.0.1:8000
```

---

## 📖 Swagger

O FastAPI gera automaticamente uma documentação interativa da API.

Depois de iniciar o servidor, acesse:

```text
http://127.0.0.1:8000/docs
```

No Swagger é possível visualizar e testar os endpoints diretamente pelo navegador.

---

# 🖥️ Executando a interface web

Com a API em execução, abra a pasta:

```text
frontend/
```

e execute o arquivo:

```text
index.html
```

Também é possível utilizar uma extensão como **Live Server** no VS Code.

A interface permite:

- pesquisar CEPs;
- visualizar os dados do endereço encontrado;
- consultar o histórico;
- excluir um CEP individualmente;
- limpar todo o histórico.

---

# 💻 Utilização pelo terminal

O projeto também mantém sua versão CLI.

Consultar um CEP:

```bash
python main.py 65683000
```

Também é possível utilizar o CEP com hífen:

```bash
python main.py 65683-000
```

Listar os endereços salvos:

```bash
python main.py --listar
```

Filtrar por estado:

```bash
python main.py --listar --uf SP
```

Executar no modo interativo:

```bash
python main.py --interativo
```

---

## 🗄️ Banco de dados

Os CEPs consultados são armazenados localmente utilizando SQLite.

O banco também funciona como cache: quando um CEP já está armazenado, a aplicação pode recuperar as informações localmente sem realizar novamente uma requisição à API externa.

O campo `cep` possui restrição de unicidade, evitando registros duplicados.

Os arquivos `.db` não são enviados ao GitHub, pois estão configurados no `.gitignore`.

---

## 🔄 Fluxo da aplicação

```text
Usuário
   │
   ▼
Interface Web
HTML + CSS + JavaScript
   │
   │ HTTP / Fetch
   ▼
FastAPI
   │
   ├────► SQLite
   │       │
   │       └── CEP encontrado
   │
   └────► ViaCEP
           │
           └── Consulta endereço
                  │
                  ▼
               SQLite
```

A aplicação consulta primeiro os dados disponíveis localmente. Quando necessário, realiza a consulta externa ao ViaCEP e persiste o endereço no banco SQLite.

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto foram trabalhados conceitos como:

- consumo de APIs REST;
- criação de API REST com FastAPI;
- métodos HTTP (`GET` e `DELETE`);
- requisições HTTP;
- manipulação de JSON;
- integração frontend/backend;
- Fetch API;
- CORS;
- SQLite e SQL;
- persistência de dados;
- cache local;
- validação de dados;
- tratamento de exceções;
- organização do código em módulos;
- documentação automática com Swagger;
- ambientes virtuais;
- gerenciamento de dependências;
- Git e GitHub.

---

## 🔮 Próximas melhorias

Algumas evoluções possíveis para o projeto:

- adicionar testes automatizados com Pytest;
- adicionar modelos de validação com Pydantic;
- melhorar o tratamento global de erros;
- realizar deploy da API;
- publicar a interface web;
- adicionar paginação ao histórico;
- adicionar busca e filtros na interface;
- criar testes para os endpoints da API.

---

## 👨‍💻 Autor

**Julio Guimarães**

Projeto desenvolvido para estudo e prática de desenvolvimento Python, APIs REST, FastAPI, banco de dados e integração frontend/backend.