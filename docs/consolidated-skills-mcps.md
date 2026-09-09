# Consolidação de skills e MCPs

Esta entrega reúne os registros de MCPs locais, a ativação dos MCPs Fabric,
o aprofundamento de 15 skills Fabric e 10 skills Python e a nova skill
transversal `code-simplifier`, registrada como experimental.

## Origem e preservação

Os commits de origem foram integrados por merge na branch de manutenção:

| PR de origem | Commit preservado |
| --- | --- |
| #1 — MCPs locais | `cc003bcdc415218e7092b29048abf8e50e7d448f` |
| #5 — skills Fabric | `9c06de80004ca1f4c4b2174828ad2de73ddf8910` |
| #6 — skills Python | `3bcdf61039b8b6c2a1b80c6fb40009750276b0fb` |
| #7 — ativação Fabric | `ce6a5b39686dac446a4c6f515a0663c33609b373` |

O único conflito na sequência de integração ocorreu no `CHANGELOG.md`;
as entradas de Python e ativação Fabric foram mantidas. O catálogo e o
registry combinaram as alterações automaticamente.

## Uso e limites

Use `$code-simplifier` para revisar complexidade acidental e propor
simplificações. A implementação depende de aprovação do escopo, respeita
ownership e exige verificar comportamento antes e depois. APIs externas,
segurança e otimizações medidas não devem ser removidas sem fundamento.

A skill tem manifesto, metadados de interface e nove cenários nas cinco
categorias de avaliação da plataforma. O validador desses cenários verifica
o contrato do corpus; não executa avaliações comportamentais de um modelo.

## Validação e riscos

Executar os gates de `.github/workflows/validate.yml`: estrutura e catálogo,
ownership, corpus de avaliações, links, scan de segredos, pytest, Ruff e mypy.
O inventário esperado passa de 210 para 211 skills.

A ativação dos MCPs é um registro de governança herdado das PRs de origem;
esta consolidação não testa autenticação nem conectividade com serviços reais.
Não há implantação em produção. A revisão humana da PR permanece pendente.

As quatro branches substituídas podem ser removidas depois que a nova PR
estiver publicada e validada: os commits acima continuam recuperáveis pelo
histórico consolidado. Para rollback antes do merge na main, fechar a PR;
depois do merge, reverter a entrega por outra PR conforme a política do projeto.
