---
name: foreign-key-strategy
description: Decide relações referenciais e ações de exclusão a partir do ciclo de vida dos dados.
---

# Foreign Key Strategy

## Decisão

Aplicar FK quando a relação precisa de integridade referencial garantida pelo armazenamento; definir ação de mudança pelo ciclo de vida do negócio, não por conveniência.

## Procedimento

1. Registrar tabela referenciante, referenciada, cardinalidade, opcionalidade e chave-alvo.
2. Escolher `RESTRICT`, `NO ACTION`, `CASCADE`, `SET NULL` ou equivalente com justificativa de negócio.
3. Verificar dados órfãos, volume, ordem de carga e consulta na chave referenciante antes da migration.
4. Planejar validação, rollback e comportamento durante coexistência de versões.
5. Fornecer decisão e cenários; encaminhar DDL e semântica física à tecnologia selecionada.

## Exemplo de decisão

`pedido.cliente_id` referencia `cliente.id`. Se pedidos devem permanecer auditáveis após a saída do cliente, `CASCADE` na exclusão do cliente viola o requisito; avaliar restrição da exclusão ou anonimização governada, mantendo a relação íntegra. Antes da FK, contar pedidos órfãos e verificar o tratamento de `cliente_id` nulo; escolher a ação para atualização e exclusão separadamente. Se os dados existentes violarem a regra, bloquear a validação até reconciliar os órfãos.

## Entrada

Relações, cardinalidade, opcionalidade, ciclo de vida e volume.

## Saída

Matriz de FKs, política de ação, checagem de órfãos, riscos e plano de reversão.

## Limites

Encaminhar índices e comportamento físico à tecnologia selecionada. Não acessar PROD, credenciais ou conexão.

## Referências

- [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) e [SQL Server Primary and Foreign Key Constraints](https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints): ações referenciais e índices têm detalhes próprios por engine.
