# Capability Database Engineering

**Status:** Proposed

## Problema

As skills de banco já cobrem SQL Server, PostgreSQL e práticas de modelagem,
mas o agente de engenharia de banco continua `planned`; projetos desse domínio
não podem ser compostos pelo fluxo governado.

## Objetivo

Ativar a capability `database` para projetos SQL Server e PostgreSQL, com
descoberta, composição isolada e entrega sem acesso direto a serviços.

## Histórias de usuário

### P1 — Compor engenharia de banco

Como responsável por um projeto SQL, quero que a plataforma proponha e componha
somente a capability `database`, para receber o agente e as skills de banco
adequadas sem ativar tecnologias vizinhas.

**Teste independente:** criar um projeto temporário com migration SQL,
confirmar `database` e verificar os artefatos materializados.

### P2 — Manter operação sem acesso ao banco

Como revisor de segurança, quero que a capability entregue análise e artefatos
locais sem conexão ou credenciais, para manter o menor privilégio.

**Teste independente:** resolver uma tarefa de banco e verificar que não há
MCP, token ou configuração de serviço exigidos.

## Requisitos

- **DB-01:** `database-engineering-agent` deve estar `active` com as skills de
  banco aplicáveis a SQL Server e PostgreSQL.
- **DB-02:** descoberta com evidência de SQL ou migrations deve propor somente
  a capability `database`, sujeita à confirmação explícita.
- **DB-03:** `compose` deve materializar o agente e as skills resolvidas sem
  ativar Fabric ou Databricks por proximidade tecnológica.
- **DB-04:** validações devem provar descoberta e composição em projeto
  temporário, além dos gates existentes da plataforma.
- **DB-05:** a capability não deve declarar MCP nem exigir conexão, credencial
  ou configuração de banco.

## Fora do escopo

- MCP, conexão, credenciais ou escrita em SQL Server/PostgreSQL.
- Reativar ou alterar as capabilities Fabric e Databricks já entregues.
- Acesso a PROD ou publicação automática.

## Aceite

- Um projeto com migration SQL é descoberto como `database`.
- Após confirmação, `compose` materializa somente `database` e as capabilities
  base.
- Os testes de regressão, validadores, scans de segredo, Ruff e mypy passam.

## Rastreabilidade

| Requisito | História | Status |
| --- | --- | --- |
| DB-01 | P1 | Pending |
| DB-02 | P1 | Pending |
| DB-03 | P1 | Pending |
| DB-04 | P2 | Pending |
| DB-05 | P2 | Pending |
