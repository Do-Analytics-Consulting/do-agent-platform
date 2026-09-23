---
name: database-naming
description: Define convenções de nomes rastreáveis e portáveis para objetos de banco, sem produzir DDL.
---

# Database Naming

## Decisão

Estabelecer nomes previsíveis, estáveis e legíveis para schemas, tabelas, colunas, constraints e índices, preservando a linguagem do domínio e evitando dependência acidental de dialeto.

## Entradas

- glossário aprovado, idioma e termos reservados do domínio;
- objetos a nomear e identificadores já publicados;

## Procedimento

1. Usar nomes em `snake_case`, no singular para entidades e sem abreviações ambíguas; manter o mesmo termo para o mesmo conceito.
2. Nomear chaves, FKs, `UNIQUE`, `CHECK` e índices com tipo, tabela e colunas relevantes, preservando rastreabilidade em erros e migrações.
3. Tratar renomeação de objeto publicado como mudança compatível: mapear dependências, período de coexistência e rollback.
4. Encaminhar palavras reservadas, case folding, quoting e comprimento à tecnologia selecionada.
5. Fornecer convenção e lista de validações, sem gerar DDL.

## Evidências e aceite

- glossário e tabela de convenções com exemplos válidos/inválidos;
- inventário de objetos afetados e mapa de nomes legados quando houver;
- handoff de validação específica da tecnologia, quando necessário;
- aceite quando o nome identifica o conceito sem segredo, cliente ou ambiente.

## Riscos e limites

- não renomear objetos de produção nem alterar scripts existentes nesta skill;
- regras físicas de identificador pertencem à tecnologia selecionada;
- não usar nome físico para esconder regra de negócio que deve ser documentada.
