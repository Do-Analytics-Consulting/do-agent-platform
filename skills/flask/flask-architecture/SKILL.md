---
name: flask-architecture
description: Escolher API JSON, páginas Jinja ou combinação e distribuir responsabilidades HTTP, domínio e integrações em projetos Flask. Use antes de estruturar ou revisar uma aplicação.
---

# Arquitetura Flask

## Entrada

Objetivo, consumidores, latência/volume esperados, estado persistente, identidade, ambiente e paths autorizados; registrar desconhecidos que impedem a decisão.

## Procedimento técnico

1. Inventariar rotas e consumidores: navegador com navegação completa, cliente programático, upload, tarefa demorada. Documentar critérios antes de escolher extensões.
2. Mapear a passagem HTTP → validação → serviço → persistência/integração. A view traduz entrada e resposta; regra reutilizável recebe dados explícitos, sem importar request.
3. Escolher factory para montagem/configuração e blueprints por capacidade coesa. Não criar camada ou repositório sem responsabilidade observável.
4. Separar trabalho curto síncrono de trabalho durável. async em WSGI não aumenta sozinho a capacidade de workers; não usar create_task como fila.
5. Registrar decisão, alternativa descartada, impacto em testes e handoffs com destinatário, entrada, saída e aceite. Confirmar disponibilidade de capacidades planned.

## Exemplo mínimo ou ensaio de decisão

Ensaio de duas demandas: A) consulta JSON por cliente programático, sem login por cookie: factory + blueprint API, contrato HTTP e teste de entrada/erro; não acrescentar templates ou CSRF de formulário. B) cadastro operado em navegador: factory + blueprint com Jinja, sessão e formulário protegido; preparar handoff UI para aparência e Database para evolução de dados. Em ambas, uma chamada externa fica fora da view. O ensaio é aprovado se cada componente tem demanda explícita e os handoffs têm aceite; faltando identidade, não inventar um provedor.

## Verificação

Revisar mapa de rotas contra consumidores e justificar cada dependência. Usar duas configurações e testes de serviço sem contexto HTTP. Contrastar A/B para detectar arquitetura universal imposta.

## Falhas e critérios bloqueantes

Bloquear se projeto/ambiente ou limite de domínio não estiver definido. Não prometer isolamento entre clientes apenas por separar blueprints.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Estrutura e decisões Flask. UI/UX → agentes UI/frontend; topologia/TLS → Infra; modelo físico → Database. Handoff não ativa destinatário planned. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F01 — quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)
- [F02 — appfactories](https://flask.palletsprojects.com/en/stable/patterns/appfactories/)
- [F19 — async-await](https://flask.palletsprojects.com/en/stable/async-await/)
