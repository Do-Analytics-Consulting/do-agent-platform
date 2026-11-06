---
name: flask-persistence
description: Integrar conexão/sessão por contexto, transações, rollback e migração na aplicação Flask. Use para consistência de escrita; engine e modelagem física continuam no domínio Database.
---

# Persistência integrada a Flask

## Entrada

Engine e biblioteca já escolhidas, unidade de trabalho, contrato de migração/recuperação e dados sintéticos isolados.

## Procedimento técnico

1. Identificar início/fim da unidade de trabalho e todas as operações que precisam ser atômicas. Evitar commit em cada helper.
2. Integrar recurso ao contexto Flask: conexão preguiçosa em g com teardown, ou extensão existente via init_app e seu scoped session. Não compartilhar conexão entre workers.
3. Usar parâmetros SQL ou ORM; validar entrada e autorização antes de mutar. Commit só após concluir unidade; em exceção rollback e nova propagação/mapeamento do erro.
4. Fechar/remover recurso mesmo na falha, distinguindo close de commit. Testar sessão reutilizável apenas conforme contrato da biblioteca após rollback.
5. Versionar migração no gestor existente: revisar upgrade/downgrade, constraints, dados e backup/restore. create_all não é ferramenta de evolução de schema.
6. Ensaiar upgrade em fixture com linhas anteriores, verificar leitura/escrita e recuperação. Downgrade destrutivo não substitui restauração; operações reais exigem Database e ambiente autorizado.

## Exemplo mínimo ou ensaio de decisão

Bloco sqlite3 em memória prova atomicidade da unidade de trabalho de uma fixture, não integração ORM nem migração. Ensaio adicional: schema v1 com uma linha → v2 adiciona coluna nullable → ler linha preservada → recuperar snapshot v1 e comparar contagem/valores. Registrar comandos e resultado real quando executar, sem afirmar que documentação comprovou migração.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table item (id integer primary key, name text not null)")
try:
    with db:
        db.execute("insert into item values (?, ?)", (1, "first"))
        db.execute("insert into item values (?, ?)", (1, "duplicate"))
except sqlite3.IntegrityError:
    pass
assert db.execute("select count(*) from item").fetchone()[0] == 0
with db:
    db.execute("insert into item values (?, ?)", (2, "valid"))
assert db.execute("select name from item where id = ?", (2,)).fetchone() == ("valid",)
db.close()
```

## Verificação

Executar asserts de rollback e sucesso; no projeto provar teardown e migração/recuperação. F23 usa documentação SQLAlchemy 2.1, compatível com a série 2.1.8 selecionada para o ensaio; o bloco sqlite3 não demonstra integração ORM.

## Falhas e critérios bloqueantes

Bloquear escrita parcial, rollback omitido, SQL concatenado, migração automática no startup ou recuperação sem evidência. Nenhum ensaio SQLite comprova concorrência/DDL de engine corporativa.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração Flask da persistência; modelo físico/performance/DDL → Database; regras de migração reutilizam migration-safety. Não escolher ORM por padrão. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F17 — database](https://flask.palletsprojects.com/en/stable/tutorial/database/)
- [F18 — quickstart](https://flask-sqlalchemy.palletsprojects.com/en/stable/quickstart/)
- [F23 — session_transaction.html](https://docs.sqlalchemy.org/en/21/orm/session_transaction.html)
- [F24 — tutorial.html](https://alembic.sqlalchemy.org/en/latest/tutorial.html)
