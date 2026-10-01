# Database Foundation: prontidão

A capability `database` entrega decisões lógicas e portáveis de Foundation em LOCAL, DEV e HML. A composição exige confirmação explícita do cliente e da capability. PostgreSQL, SQL Server, workloads, DDL, conexão e operações físicas continuam fora do escopo e exigem handoff.

## Matriz das 16 skills

| Skill | Decisão ou evidência que deve aparecer no entregável |
| --- | --- |
| [Database Architecture](../skills/database/foundation/database-architecture/SKILL.md) | Fronteiras, carga, consistência, donos e ADR para cada armazenamento proposto. |
| [Relational Modeling](../skills/database/foundation/relational-modeling/SKILL.md) | Grão, cardinalidade, opcionalidade, invariantes e modelo lógico. |
| [Dimensional Modeling](../skills/database/foundation/dimensional-modeling/SKILL.md) | Grão da fato, medidas aditivas, dimensões conformadas e histórico. |
| [Database Naming](../skills/database/foundation/database-naming/SKILL.md) | Convenção ligada ao glossário, exemplos e mapa de nomes legados. |
| [Key Strategy](../skills/database/foundation/key-strategy/SKILL.md) | Identidade de negócio separada da PK; candidatos comparados com evidência. |
| [Natural Key Strategy](../skills/database/foundation/natural-key-strategy/SKILL.md) | Escopo da unicidade, estabilidade e efeito de renumeração nas FKs. |
| [Surrogate Key Strategy](../skills/database/foundation/surrogate-key-strategy/SKILL.md) | Justificativa técnica, mapeamento e preservação da regra de negócio. |
| [Foreign Key Strategy](../skills/database/foundation/foreign-key-strategy/SKILL.md) | Ação referencial justificada, órfãos e nulidade antes da validação. |
| [Data Types](../skills/database/foundation/data-types/SKILL.md) | Domínio, precisão, semântica temporal e perdas na conversão. |
| [Constraints](../skills/database/foundation/constraints/SKILL.md) | Predicado, escopo, precheck de violações e validação por engine. |
| [Data Quality](../skills/database/foundation/data-quality/SKILL.md) | População, numerador, denominador, limiar, dono e ação de falha. |
| [Query Performance](../skills/database/foundation/query-performance/SKILL.md) | Baseline, plano, estimativas versus linhas reais e hipótese falsificável. |
| [Indexing Strategy](../skills/database/foundation/indexing-strategy/SKILL.md) | Ganho medido versus custo de escrita, incluindo opção sem índice. |
| [Partitioning Strategy](../skills/database/foundation/partitioning-strategy/SKILL.md) | Poda observada, retenção, unicidade e custo operacional comparados. |
| [Schema Evolution](../skills/database/foundation/schema-evolution/SKILL.md) | Contratos simultâneos, fonte de verdade, reconciliação e gate de contração. |
| [Migration Safety](../skills/database/foundation/migration-safety/SKILL.md) | Runbook com checkpoints, parada, reversão e recuperação testada. |

## Aceite para disponibilização

1. As 16 skills e o agente constam como `active` nos manifestos e no catálogo; o agente depende de todas as 16 e de nenhuma skill de engine ou workload.
2. A descoberta mostra Database Foundation como `ready`; `compose` confirmado materializa as 16 skills e o agente; `resolve` retorna esse mesmo contexto. O projeto exige nova tarefa do Codex para carregar os artefatos.
3. Casos situacionais cobrem as decisões e limites das skills; validação de YAML, catálogo, links, ownership e testes do runtime passam. O runner de avaliações valida o corpus, não simula a qualidade de respostas do agente.
4. Nenhuma skill de PostgreSQL, SQL Server ou workload é promovida ou copiada pela capability; nenhuma operação em PROD ou instalação de MCP é exigida.

O runtime do plugin usa um snapshot da `main`; a mudança de catálogo chega a instalações existentes na próxima consulta. Projetos existentes continuam exigindo descoberta, confirmação e composição explícitas.
