---
name: databricks-core
description: Aplica Databricks Core (CLI, autenticação, seleção de perfil) na Do Analytics. Use antes de qualquer outra skill Databricks — pré-requisito de CLI e perfil autenticado.
---

# Databricks Core

Skill-base: toda outra skill Databricks depende desta pra CLI, autenticação e seleção de perfil. Carregar primeiro.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de qualquer ação Databricks.
2. Verificar CLI instalada e atualizada (`databricks --version`, ≥ v0.292.0). Se ausente ou desatualizada: parar, não contornar — apresentar comando de instalação pro usuário rodar no terminal dele (ambientes sandboxed bloqueiam instalação de fora do workspace).
3. Verificar autenticação (`databricks auth profiles`). Sem perfil: guiar `databricks auth login --profile <nome>`.
4. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff.

## Seleção de perfil — crítico

Nunca selecionar perfil sozinho. Listar todos com `databricks auth profiles`, apresentar workspace URLs, deixar o cliente escolher mesmo se só existir 1.

**Cada comando Bash roda em sessão separada** — `export DATABRICKS_CONFIG_PROFILE=x` numa chamada não persiste pra próxima. Ou usar `--profile <nome>` em cada comando, ou encadear com `&&` na mesma chamada.

## Exploração de dados

Preferir os comandos nativos da CLI a navegar catálogo manualmente:
```
databricks experimental aitools tools discover-schema catalog.schema.table --profile <PERFIL>
databricks experimental aitools tools query "SELECT * FROM tabela LIMIT 10" --profile <PERFIL>
```
Nomes de catalog/schema/table são literais — nunca normalizar hífen pra underscore. Nome com caractere especial precisa de backtick: `` `meu-catalog`.schema.table ``.

## Entrada

Objetivo, contexto do cliente, ambiente, perfil Databricks CLI a autenticar, restrições e critérios de aceite.

## Saída

CLI verificada e autenticada, perfil confirmado pelo cliente, evidências, riscos e premissas.

## Limites

Atuar apenas em setup de CLI/autenticação/perfil. Não escolher perfil sem confirmação humana, não acessar PROD, não expor credenciais, não modificar paths proibidos. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-core](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-core), instalável via `databricks aitools install` (Databricks CLI ≥0.292.0).
