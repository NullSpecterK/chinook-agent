# AgentChinook — Agente de Análise SQL

**Autor:** Kaiky Yoshio Ono Marins  
**Categoria:** Python · Agentes de IA · Banco de dados  
**Status:** Protótipo de estudo

## Visão geral

Agente de IA desenvolvido para responder perguntas sobre o banco de exemplo Chinook. A aplicação usa LangGraph e uma ferramenta Python para executar consultas SQL e devolver os resultados em linguagem natural.

## O que demonstra

- Leitura do esquema do banco SQLite.
- Integração de modelo de linguagem com ferramenta SQL.
- Consultas orientadas a leitura (`SELECT`).
- Tratamento de erros e apresentação dos resultados em português.

## Tecnologias

- Python
- LangGraph e LangChain
- SQLite
- SDK compatível com OpenAI
- NVIDIA NIM

## Banco de dados

O código referencia um arquivo local `Chinook.db`, que não está incluído neste repositório. Disponibilize o banco de exemplo localmente antes de executar.

## Material e segurança

O código original está em [MATERIAL-ORIGINAL.txt](./MATERIAL-ORIGINAL.txt). A instrução do agente limita o tipo de consulta solicitado, mas consultas devem ser revisadas e validadas antes de usar dados reais. Configure `NVIDIA_API_KEY` em variável de ambiente.

© 2026 Kaiky Yoshio Ono Marins.