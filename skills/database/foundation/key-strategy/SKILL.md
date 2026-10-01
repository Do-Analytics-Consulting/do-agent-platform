---
name: key-strategy
description: Escolhe identidade de negócio, chave primária e chaves alternativas com evidência de estabilidade e unicidade.
---

# Key Strategy

## Decisão

Escolher a identidade de cada entidade pelo grão, estabilidade, integração e ciclo de vida; chave primária, natural, surrogate, composta ou alternativa não são sinônimos.

## Procedimento

1. Declarar o grão e distinguir identidade de negócio, chave primária, identificadores externos e chaves alternativas.
2. Para cada candidato, verificar unicidade na população e no escopo corretos, nulidade, mutabilidade, reutilização, exposição sensível e colisões entre fontes.
3. Comparar chave natural simples ou composta com surrogate; não escolher surrogate apenas por conveniência nem presumir que ela garante unicidade de negócio.
4. Se fontes externas podem mudar identificadores, definir mapeamento e reconciliação antes de publicar FKs ou migrar referências.
5. Registrar a regra de unicidade que continua obrigatória, exemplos que a violam, impacto em relacionamentos e plano de transição. Encaminhar geração, collation, nulidade e implementação física à engine.

## Exemplo de decisão

Dois CRMs enviam `cliente_id_externo`; o valor `42` pode existir em ambos e um CRM pode renumerá-lo:

| Candidato | Decisão e evidência necessária |
| --- | --- |
| `cliente_id_externo` | Rejeitar: `42` colide entre fontes. |
| `(fonte, cliente_id_externo)` | Identifica o registro de origem se o par não for reutilizado; verificar renumerações antes de usá-lo como PK. |
| Chave interna | Preferir para relacionar um cliente consolidado **somente se** houver regra homologada para reconhecer a mesma pessoa nas duas fontes. Manter mapeamento dos IDs externos e reconciliar renumerações. |

Sem regra de identidade entre fontes, manter os registros separados; uma surrogate não resolve a deduplicação. Em qualquer escolha, validar duplicatas, nulidade e o escopo da unicidade.

## Entrada

Grão, identificadores candidatos, integrações, histórico, volume e regras de unicidade.

## Saída

Matriz de candidatos com evidências de unicidade/estabilidade, grão, decisão, regra de negócio preservada, exemplos válidos/inválidos, riscos, premissas e aceite.

## Limites

Não prescrever geração física de identificadores. Não acessar banco, credenciais ou PROD.

## Referências

- [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) e [SQL Server Primary and Foreign Key Constraints](https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints): chaves primárias e compostas, unicidade e relacionamentos.
- [Kimball: Dimension Surrogate Keys](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/): histórico de dimensões é um caso específico para surrogate, não uma regra universal de Foundation.
