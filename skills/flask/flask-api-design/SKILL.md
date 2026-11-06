---
name: flask-api-design
description: Definir endpoints HTTP/JSON Flask, métodos, status, erros e paginação com contratos verificáveis. Use ao expor uma API; consumo externo pertence a flask-http-integration.
---

# Contratos de API Flask

## Entrada

Consumidores, exemplos de requisição/resposta, identidade, compatibilidade e política de paginação/erro requerida pelo projeto.

## Procedimento técnico

1. Escrever tabela de método/caminho, entrada, resposta, autorização e efeito persistente antes da view.
2. Distinguir JSON inválido de Content-Type incompatível e de objeto válido com campos inválidos; não mascarar tudo com get_json(silent=True).
3. Escolher status conforme efeito: criação, consulta, ausência, conflito e método proibido. Não devolver 200 para falha nem corpo JSON em resposta 204.
4. Limitar tamanho e paginação; definir ordenação estável e critério de continuação. Versionar mudanças incompatíveis conforme contrato do projeto.
5. Documentar erro estável sem detalhes internos e testar status, content-type, esquema e headers; CORS exige origens explícitas quando necessário.

## Exemplo mínimo ou ensaio de decisão

Ensaio de contrato: GET /api/items?limit=20 retorna 200 com items e next_cursor; limit fora de 1..100 retorna erro de campo 400 pela convenção deste projeto. POST exige application/json, gera 201 e Location na criação; JSON malformado → 400, tipo de mídia incompatível → 415, recurso ausente → 404, PUT não registrado → 405 com Allow. A política de envelope e paginação é decisão local, não padrão imposto por Flask.

## Verificação

Criar tabela de testes com uma requisição de cada ramo do ensaio, comparar corpo/status/Allow/Location e conferir que tentativa inválida não altera dados. Decidir política de HEAD/OPTIONS sem removê-los por acidente.

## Falhas e critérios bloqueantes

Bloquear contrato ambíguo ou retorno de exceção serializada. Uma lista sem limite e ordenação não atende paginação confiável.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Exposição HTTP; validação detalhada → flask-validation; integração remota → flask-http-integration. Não impor OpenAPI generator ou biblioteca REST. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F01 — quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)
- [F04 — javascript](https://flask.palletsprojects.com/en/stable/patterns/javascript/)
- [F05 — errorhandling](https://flask.palletsprojects.com/en/stable/errorhandling/)
