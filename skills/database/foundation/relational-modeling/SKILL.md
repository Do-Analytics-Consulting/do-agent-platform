---
name: relational-modeling
description: Modela entidades, relações e invariantes relacionais de forma portável.
---

# Relational Modeling

## Decisão

Modelar entidades, atributos e relações a partir do domínio, explicitando grão, cardinalidade, opcionalidade e invariantes antes de discutir tabelas ou sintaxe.

## Entradas

- glossário de negócio, eventos, identificadores e regras invariantes;
- casos de uso de leitura/escrita e requisitos de auditoria/retenção;
- volume e concorrência, quando definidos.

## Procedimento

1. Definir o grão de cada entidade e o significado de cada atributo.
2. Registrar cardinalidade, opcionalidade e ciclo de vida de cada relação.
3. Usar chaves e constraints para invariantes que pertencem aos dados; delegar detalhes de chave, FK e índices às skills especializadas.
4. Normalizar para eliminar dependências de atualização; desnormalizar apenas com consulta crítica, medida de base e plano de consistência documentados.
5. Entregar modelo lógico; encaminhar implementação física à tecnologia selecionada.

## Evidências e aceite

- diagrama lógico, glossário e matriz entidade–regra de negócio;
- exemplos válidos, inválidos e transições de estado;
- decisão de normalização com impacto esperado e risco residual;
- aceite quando cada relação tem dono, cardinalidade e regra de exclusão claros.

## Riscos e limites

- não usar constraint para invariantes entre linhas/tabelas sem validar a tecnologia selecionada;
- encaminhar semântica física de unicidade, nulidade e ações referenciais à skill tecnológica;
- não acessar banco, credenciais ou PROD.
