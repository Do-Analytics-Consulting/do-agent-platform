---
name: foreign-key-strategy
description: Aplica Foreign Key Strategy na Do Analytics. Use quando a demanda envolver foreign key strategy, sua revisão ou evidências.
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

## Entrada

Relações, cardinalidade, opcionalidade, ciclo de vida e volume.

## Saída

Matriz de FKs, política de ação, checagem de órfãos, riscos e plano de reversão.

## Limites

Encaminhar índices e comportamento físico à tecnologia selecionada. Não acessar PROD, credenciais ou conexão.
