---
name: databricks-unity-catalog
description: Aplica governança Unity Catalog (grants, privilégios, row/column security, external locations, system tables) na Do Analytics. Use quando a demanda envolver acesso, governança ou observabilidade no UC.
---

# Databricks Unity Catalog

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Unity Catalog.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Quando usar

Conceder/revogar acesso (`GRANT`/`REVOKE`), modelo de privilégio e ownership (`ALTER ... OWNER TO`, `SHOW GRANTS`), segurança em nível de linha/coluna (row filter, column mask, view dinâmica com `current_user()`/`is_account_group_member()`), external location e storage credential, definição de catalog/schema/table/volume, "quem pode ler esta tabela", consulta a system tables (audit, lineage, billing), operação em arquivo de volume (`/Volumes/`).

## Gotchas

- Antes de rodar comando CLI de UC, confirmar versão (`databricks --version`, assume unified CLI ≥ v1.0.0) — subcomandos como `experimental aitools`, `system-schemas`, `external-lineage`, `grants` variam por versão/workspace. Se um subcomando faltar ou rejeitar flag, cair pra forma SQL ou Python SDK em vez de adivinhar.
- Menor privilégio real: conceder no nível mais estreito que resolve o pedido (schema/table específico), não `ALL PRIVILEGES` em catalog inteiro por conveniência.
- Row filter e column mask são objetos versionados e testáveis — registrar em evidência qual usuário/grupo cada regra afeta antes de aplicar.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Unity Catalog. Não acessar PROD, ampliar permissões além do solicitado, expor credenciais, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-unity-catalog](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-unity-catalog), instalável via `databricks aitools install`.
