# 🔎 Consulta de CEP com Python, ViaCEP e SQLite

Projeto desenvolvido em Python para consultar endereços a partir de um CEP utilizando a API ViaCEP e armazenar os resultados localmente em um banco de dados SQLite.

O projeto foi desenvolvido com foco em praticar integração com APIs, persistência de dados, organização de código e utilização de Git/GitHub.

## 🚀 Funcionalidades

- Consulta de CEP através da API ViaCEP
- Validação de CEP
- Aceita CEP com ou sem hífen
- Armazenamento dos endereços em SQLite
- Evita registros duplicados
- Consulta primeiro o banco local antes de chamar novamente a API
- Listagem dos endereços já consultados
- Filtro de endereços por UF
- Tratamento de CEP inválido ou inexistente
- Modo interativo pelo terminal

## 🛠️ Tecnologias utilizadas

- Python
- SQLite
- Requests
- API ViaCEP
- Git
- GitHub

## 📁 Estrutura do projeto

```text
consulta-cep-python/
├── cep_service.py
├── database.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### `main.py`

Responsável pela interface de linha de comando (CLI) e interação com o usuário.

### `cep_service.py`

Responsável pela validação e normalização do CEP, consulta à API ViaCEP e integração com a camada de dados.

### `database.py`

Responsável pela criação e acesso ao banco SQLite, armazenamento e consulta dos endereços.

## ⚙️ Como executar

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

## 🔍 Exemplos de uso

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

## 💻 Exemplo de resultado

```text
🔍 Consultando CEP 65683-000...
✅ CEP 65683000 encontrado:
   Cidade: Lagoa do Mato/MA
```

Outro exemplo:

```text
✅ CEP 01001000 encontrado:
   Rua: Praça da Sé
   Bairro: Sé
   Cidade: São Paulo/SP
```

## 🗄️ Banco de dados

Os CEPs consultados são armazenados localmente utilizando SQLite.

O banco funciona também como um cache: quando um CEP já está salvo, o programa pode recuperar as informações localmente sem precisar realizar novamente a mesma consulta à API.

Os arquivos `.db` não são enviados ao repositório, pois estão configurados no `.gitignore`.

## 📚 Aprendizados

Este projeto envolve conceitos importantes de desenvolvimento Python, como:

- consumo de APIs REST;
- requisições HTTP;
- manipulação de JSON;
- SQLite e SQL;
- validação de dados;
- tratamento de exceções;
- organização do código em módulos;
- ambientes virtuais;
- gerenciamento de dependências;
- Git e GitHub.

## 👨‍💻 Autor

**Julio Guimarães**

Projeto desenvolvido para estudo e prática de Python, APIs e banco de dados.