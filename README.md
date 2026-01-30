# Star Wars Explorer API - PowerOfData Case

Esta é uma API desenvolvida em Python para o case técnico da PowerOfData. A solução atua como um wrapper inteligente sobre a [SWAPI](https://swapi.dev/), adicionando funcionalidades de segurança, ordenação e resolução de correlações.

## Funcionalidades

- **Consulta de Recursos**: Explore personagens, planetas, naves, filmes, espécies e veículos.
- **Filtros Dinâmicos**: Utilize o parâmetro `search` para filtrar resultados.
- **Ordenação Customizada**: Ordene os resultados por qualquer campo (ex: `height`, `name`, `release_date`) em ordem ascendente ou descendente.
- **Resolução de Correlações**: Transforme URLs de recursos relacionados em nomes legíveis automaticamente.
- **Segurança**: Proteção de endpoints via API Key.
- **Arquitetura Serverless**: Pronto para deploy no GCP Cloud Functions com API Gateway.

## Tecnologias Utilizadas

- **Linguagem**: Python 3.11
- **Framework**: Google Functions Framework
- **Bibliotecas**: Flask, Requests
- **Testes**: Unittest

## Como Executar Localmente

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute a aplicação:
   ```bash
   python app.py
   ```

3. A API estará disponível em `http://localhost:5000`.

## Deploy no Render

1. Crie um novo **Web Service** no Render.
2. Conecte seu repositório do GitHub.
3. O Render detectará automaticamente o `render.yaml` ou você pode configurar manualmente:
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`


## Exemplos de Uso

### 1. Listar Personagens com Ordenação
**GET** `/api/explore?resource=people&sort_by=height&order=desc`
*Retorna personagens ordenados do mais alto para o mais baixo.*

### 2. Buscar Filme Específico com Resolução de Personagens
**GET** `/api/explore?resource=films&id=1&resolve=characters`
*Retorna os detalhes do filme 1 e substitui as URLs dos personagens pelos seus nomes reais.*

### 3. Filtrar Planetas
**GET** `/api/explore?resource=planets&search=Tatooine`

> **Nota**: Todas as requisições devem incluir o cabeçalho `x-api-key: powerofdata-secret-key-2026`.

## Estrutura do Projeto

- `main.py`: Ponto de entrada da Cloud Function.
- `services/`: Lógica de integração com a SWAPI.
- `utils/`: Utilitários de autenticação e segurança.
- `tests/`: Suíte de testes unitários.
- `architecture_design.md`: Detalhamento técnico da infraestrutura GCP.
