---
name: flask-observability
description: Integrar logs Python, correlação e endpoints de saúde em Flask sem expor segredos. Use para diagnóstico de requests e falhas; coleta, retenção e auditoria durável requerem contrato próprio.
---

# Observabilidade de Flask

## Entrada

Destino autorizado de log, campos permitidos, política de correlação, dependências críticas e diferença entre liveness/readiness.

## Procedimento técnico

1. Configurar logging antes de acessar app.logger para evitar handler padrão duplicado. Reusar python-logging e padrão estruturado do projeto.
2. Definir campos mínimos: evento, rota/template de rota, status, duração e ID de correlação seguro. Não registrar corpo, Cookie, Authorization, query completa ou config por padrão.
3. Gerar identificador no servidor ou aceitar formato/tamanho limitado de origem confiável; não deixar input arbitrário criar linhas de log ou dimensões ilimitadas.
4. Registrar falhas em nível adequado sem duplicação e manter diagnóstico sensível somente no destino controlado. Integrar contexto disponível; logger também funciona fora de request.
5. Distinguir liveness de readiness: saúde básica sem dados/config; dependência crítica indisponível pode negar readiness com 503 conforme contrato. Timeouts evitam probe bloqueante.
6. Medir duração com relógio monotônico, registrar erro sanitizado e correlacionar resposta/log. Alertas, métricas exportadas, retenção e auditoria de negócio exigem aceite e responsável.

## Exemplo mínimo ou ensaio de decisão

Ensaio: request com Authorization e Cookie sintéticos produz evento com rota, status e ID, sem os valores sensíveis. ID recebido com quebra de linha é recusado ou substituído. Erro interno retorna 500 genérico e gera diagnóstico no destino restrito com mesmo ID. /health contém só estado; /ready pode retornar 503 quando dependência crítica controlada falha, sem DSN ou versão de segredo. Log normal não é auditoria durável de transação.

## Verificação

Capturar log em teste, afirmar ausência dos marcadores sensíveis e CR/LF injetados e presença do ID no evento/resposta. Testar saúde sem contexto de usuário e readiness com falha/timeout simulado.

## Falhas e critérios bloqueantes

Bloquear payload/token em logs, endpoint de saúde que revela config ou handler duplicado. Não prometer alerta/retenção sem provar coleta.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração Flask; coleta/alertas/retenção → observability-agent e Infra conforme disponibilidade; revisão de dados sensíveis → segurança. Métricas reais e auditoria exigem implementação e prova próprias. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F05 — errorhandling](https://flask.palletsprojects.com/en/stable/errorhandling/)
- [F26 — logging](https://flask.palletsprojects.com/en/stable/logging/)
