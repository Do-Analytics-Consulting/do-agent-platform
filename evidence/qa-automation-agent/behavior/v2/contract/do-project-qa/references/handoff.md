# Handoff de verificação ou correção

Use o contrato `contracts/handoff.schema.json` da plataforma. O exemplo abaixo
preserva os campos para projetos em que o schema não foi materializado. Não
invente confirmação de cliente nem capability; sem contexto confirmado, relate
a pendência ao coordenador antes de preencher um handoff executável.

```yaml
handoff:
  id: qa-handoff-001
  from: qa-automation-agent
  to: delivery-orchestrator-agent
  project: projeto-confirmado
  task: encaminhar correção ou evidência do critério identificado
reason:
  category: specialist
  description: critério, achado e especialidade necessária
context:
  client_id: cliente-confirmado
  environment: dev
  client_confirmed: true
  capability_matrix:
  - id: capability-autorizada
    status: active
  files: []
  decisions: []
  assumptions: []
  risks: []
expected_change:
- correção pelo especialista ou verificação autorizada
acceptance_criteria:
- critério rastreável e comportamento esperado
evidence_required:
- revisão corrigida, reprodução, resultado e regressões pertinentes
status: pending
```

O coordenador seleciona o especialista ativo/autorizado (Power BI, Fabric,
Databricks, Power Automate, Python, frontend ou bancos). Destinatário planned ou
indisponível é bloqueio explícito; não o execute como se estivesse ativo. Não
encaminhar correção em loop ao QA. Suspeita de segurança vai ao responsável de
segurança via rota autorizada, sem copiar segredo. O revisor só reavalia após
correção por especialista em nova revisão; não corrige silenciosamente.
