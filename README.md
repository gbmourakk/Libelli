# Libelli

Nome do projeto:
LIBELLI.

Nome completo dos integrantes da equipe:
Anna Clara Rocha, Gabriel Henrique, Giovanni, Helena, Isadora, Pedro Arthur.

Stack utilizada no projeto, separando frontend, backend e banco de dados:
Em frontend seram ultilizados as ferramentas de: HTML, CSS e Java Script.
Em backend  seram ultilizados as ferramentas de: PHP e Python.
Em banco de dados sera ultilizado a ferramenta de: MySQL.



O **LIBELLI** é uma plataforma focada em otimizar a rotina estudantil de alunos, permitindo o armazenamento estruturado de matérias e o gerenciamento de resumos e revisões inteligentes gerados por Inteligência Artificial.

##  Arquitetura e Tecnologias
* **Frontend:** HTML5, CSS3, JavaScript (ES6 via Fetch API)
* **Backend:** Python (Flask) seguindo o padrão de projeto *Model-Service-Controller (MSC)* com *Repository Pattern*.
* **Banco de Dados:** MySQL persistido via ORM SQLAlchemy.

##  Camadas do Sistema (Padrão Utilizado)
* **Models:** Mapeamento declarativo das entidades e colunas do MySQL.
* **Repositories:** Camada isolada responsável por todas as consultas e persistências via ORM (`session.add`, `query`).
* **Services:** Concentração das regras de negócio do sistema e futuras integrações com IA.
* **Controllers:** Exposição de endpoints HTTP e serialização de dados em formato JSON.

## Rotas da API Disponibilizadas (CRUD)
* `POST /api/resumos` - Cadastra um novo resumo associado a uma matéria.
* `GET /api/resumos/materia/<id>` - Lista todos os resumos de uma determinada matéria.
* `GET /api/resumos/<id>` - Busca um resumo específico pelo ID.
* `PUT /api/resumos/<id>` - Altera o título ou conteúdo de um resumo existente.
* `DELETE /api/resumos/<id>` - Remove em cascata um resumo do banco de dados.

##  Como Executar o Projeto

### Pré-requisitos
* Python 3.10 ou superior instalado.
* Servidor MySQL ativo localmente.

### Passos de Instalação:
1. Execute o script contido em `backend/database/create_database.sql` no seu gerenciador MySQL para criar o banco de dados e as tabelas básicas.
2. Acesse o diretório do backend e instale as dependências necessárias:
   ```bash
   pip install flask flask-sqlalchemy pymysql
