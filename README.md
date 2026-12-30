# API REST de Gestión Comercial con Python y FastAPI

## Descripción

Este proyecto consiste en el desarrollo de una API REST utilizando Python y FastAPI para la gestión de información comercial, integrada con una plataforma de atención al cliente basada en inteligencia artificial.

La API permite consultar y gestionar información de productos, incluyendo sus datos, precios y existencias, proporcionando una fuente centralizada de información para los agentes de IA.

La solución utiliza PostgreSQL como sistema de gestión de bases de datos y Docker Compose para facilitar la ejecución de los servicios.

## Arquitectura del proyecto

La API forma parte de una solución de integración que conecta un frontend Angular con un agente de inteligencia artificial desarrollado mediante n8n y OpenAI.

```mermaid
flowchart TD
    A[Frontend Angular] --> B[n8n Webhook]
    B --> C[AI Agent]
    C --> D[OpenAI]
    C --> E[HTTP Request Tools]
    E --> F[API REST FastAPI]
    F --> G[SQLAlchemy]
    G --> H[(PostgreSQL)]
    H --> G
    G --> F
    F --> E
    E --> C
    C --> B
    B --> A
```

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje de programación |
| FastAPI | Desarrollo de API REST |
| SQLAlchemy | ORM para acceso a datos |
| PostgreSQL | Base de datos relacional |
| Alembic | Gestión de migraciones |
| Pydantic Settings | Configuración de la aplicación |
| Docker | Contenedorización |
| Docker Compose | Orquestación de servicios |
| n8n | Automatización e integración con IA |
| OpenAI | Modelo de inteligencia artificial |

## Estructura del proyecto

```text
sales-business-service/
│
├── migrations/
├── src/
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── pyproject.toml
├── test_connection.py
└── README.md
```

## Requisitos previos

Antes de ejecutar el proyecto necesitas:

- Python 3.11 o superior.
- Docker Desktop.
- Docker Compose.
- Git.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/jorgesalaz1/ai-agent-fastApi-integration.git
```

### 2. Entrar al proyecto

```bash
cd ai-agent-fastApi-integration
```

### 3. Configurar las variables de entorno

Crear el archivo `.env` a partir del archivo de ejemplo:

```bash
copy .env.example .env
```

Configurar las variables de conexión:

```env
APP_ENV=development
DB_HOST=db
DB_PORT=5432
DB_NAME=sales_business_db
DB_USER=postgres
DB_PASSWORD=tu_password
```

Utiliza una contraseña propia para la base de datos.

### 4. Levantar los servicios con Docker

```bash
docker compose up --build -d
```

Este comando construye la imagen de la API y levanta los servicios configurados:

- API FastAPI.
- Base de datos PostgreSQL.

### 5. Verificar los contenedores

```bash
docker compose ps
```

### 6. Consultar los registros

```bash
docker compose logs -f api
```

## Acceso a la API

Una vez iniciados los servicios, puedes acceder a:

| Recurso | URL |
|---|---|
| API REST | http://localhost:8000 |
| Documentación Swagger | http://localhost:8000/docs |
| Documentación ReDoc | http://localhost:8000/redoc |
| PostgreSQL | localhost:5433 |

La documentación interactiva de FastAPI permite consultar los endpoints disponibles y probar las operaciones de la API.

## Integración con inteligencia artificial

La API está diseñada para integrarse con agentes de inteligencia artificial mediante solicitudes HTTP.

Dentro de la solución general:

1. El usuario realiza una consulta desde Angular.
2. n8n recibe la solicitud mediante un Webhook.
3. El agente de IA interpreta la intención del usuario.
4. El agente utiliza herramientas HTTP para consultar la API.
5. FastAPI obtiene la información desde PostgreSQL.
6. La respuesta regresa al agente y se presenta al usuario.

La API actúa como fuente de información para las consultas de productos, precios y existencias, evitando que el agente tenga que inventar información comercial.

## Objetivo del proyecto

Construir un backend escalable y organizado que permita integrar servicios empresariales con agentes de inteligencia artificial, automatizando consultas y procesos de atención al cliente mediante una arquitectura basada en APIs REST.

## Repositorios relacionados

**Backend – FastAPI**

https://github.com/jorgesalaz1/ai-agent-fastApi-integration

**Frontend – Angular**

https://github.com/jorgesalaz1/ai-agent-angular-n8n-webhock
