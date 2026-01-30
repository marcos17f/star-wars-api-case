# Desenho de Arquitetura Técnica - Star Wars API Wrapper

Este documento descreve a arquitetura da solução proposta para o case técnico da PowerOfData. A solução foi projetada para ser escalável, segura e seguir as melhores práticas de desenvolvimento em nuvem utilizando o Render como plataforma de hospedagem gratuita.

## Componentes da Arquitetura

A solução utiliza uma abordagem serverless para minimizar a sobrecarga operacional e garantir escalabilidade automática.

| Componente | Descrição | Papel na Solução |
| :--- | :--- | :--- |
| **Render Web Service** | Hospedagem da aplicação Flask. | Gerencia o ambiente de execução, escalabilidade e HTTPS automático. |
| **Gunicorn** | Servidor HTTP WSGI para Python. | Lida com múltiplas requisições simultâneas de forma eficiente. |
| **Flask App** | Aplicação web em Python. | Executa a lógica de negócio, processa filtros, ordenação e integra com a SWAPI. |
| **SWAPI (External)** | API pública do Star Wars. | Fonte primária de dados sobre o universo Star Wars. |

## Fluxo de Dados

1. O usuário faz uma requisição para a URL do **Render** incluindo uma chave de API no cabeçalho.
2. O **Render** encaminha a requisição para o servidor **Gunicorn**.
3. A aplicação **Flask** recebe os parâmetros (filtros, ordenação, tipo de recurso).
4. A função consulta a **SWAPI** e recupera os dados brutos.
5. A lógica de negócio processa os dados:
   - Aplica filtros adicionais se necessário.
   - Realiza a ordenação dos resultados.
   - Resolve informações correlacionadas (ex: substitui URLs de personagens por nomes básicos ou detalhes).
6. A resposta formatada é retornada ao usuário via **Render**.

## Decisões Técnicas

- **Linguagem**: Python 3.11 pela sua robustez e vasta biblioteca para manipulação de dados.
- **Framework**: `Flask` com `Gunicorn` para garantir robustez e compatibilidade com o Render.
- **Autenticação**: Implementação de validação de `x-api-key` para demonstrar preocupação com segurança.
- **Tratamento de Erros**: Implementação de um middleware de erro global para garantir respostas JSON consistentes mesmo em falhas.
