# EcoTrack Pro - API de Gestão de Ativos (Back-End)

API REST desenvolvida para o gerenciamento de ativos industriais, fornecendo os serviços necessários para o CRUD completo do sistema EcoTrack Pro.

## ⚙️ Tecnologias Utilizadas
* **Linguagem:** Python 3.x.
* **Framework:** Flask.
* **Documentação:** Swagger (Flasgger).
* **Banco de Dados:** SQLite (Persistência em arquivo).
* **Container:** Docker.

## 🛣️ Endpoints Principais
* `GET /ativos`: Lista todos os ativos registrados.
* `POST /ativo`: Registra um novo ativo no sistema.
* `PUT /ativo/<id>`: Alterna o status operacional da máquina.
* `DELETE /ativo/<id>`: Remove um ativo do banco de dados.

## 📦 Como Executar
1. Na raiz deste repositório, execute:

# 1. Entre na pasta do back-end
cd backend-api

# 2. rode o build
docker build -t ecotrack-api .

# 3. Depois de terminar o build, rode o container
docker run -d -p 5000:5000 --name api-container ecotrack-api
