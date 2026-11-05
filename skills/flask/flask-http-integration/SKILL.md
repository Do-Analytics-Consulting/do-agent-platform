---
name: flask-http-integration
description: Consumir APIs externas a partir de Flask com timeout, validação de resposta e destino autorizado. Use para integração de saída com repetição limitada conforme idempotência.
---

# Consumo HTTP em Flask

## Entrada

Operação/destino autorizado, biblioteca já instalada, esquema de resposta, orçamento de latência, credenciais externas e contrato de repetição.

## Procedimento técnico

1. Manter chamada fora da view em serviço/adaptador existente; injetar transporte quando necessário ao teste, sem criar wrapper genérico.
2. Usar destino de configuração allowlisted e parâmetros codificados. URL arbitrária de usuário exige controle de esquema/host/porta, resolução, redirects e egress; bloquear localhost, rede privada e metadata quando não autorizados.
3. Configurar timeouts de conexão/leitura compatíveis com orçamento. No Requests timeout não é prazo total de download; limitar também volume/tempo total conforme contrato.
4. Verificar status antes de confiar no corpo, limitar tamanho, validar mídia e esquema. JSON válido não prova sucesso HTTP nem formato esperado.
5. Classificar timeout, conexão, status, parse e domínio; mapear erro local estável sem ecoar upstream, token ou URL sensível. Credenciais vêm da fonte autorizada.
6. Repetir somente falhas/operacões com contrato seguro e limite/backoff. Timeout de escrita pode ocorrer após efeito; consultar idempotency key/estado ou reconciliar antes de reenviar.
7. Testar transporte controlado sem rede; registrar simulação separada de integração real. Não fazer chamada externa no import ou na factory.

## Exemplo mínimo ou ensaio de decisão

Ensaio: consulta GET no destino fixo aprovado tem timeout e erro de esquema; retorno 200 com array onde se espera objeto falha validação. Redirecionamento para 127.0.0.1 não é seguido quando fora da allowlist. POST enviado com timeout de leitura pode já ter sido processado; resposta local não o repete sem idempotency key e contrato do serviço. Mock cobre esses ramos, mas não comprova disponibilidade remota. Evitar URL livre torna o controle de destino menor e verificável.

## Verificação

Simular timeout, 500, JSON inválido, esquema incorreto, destino/redirecionamento proibido e escrita incerta; assert número de chamadas para garantir ausência de retry cego e ausência de segredo nos erros.

## Falhas e critérios bloqueantes

Bloquear requests sem timeout, verify=False, destino arbitrário, redirects não revalidados e retry infinito. Não fazer lookup de credencial ou testar serviço real sem autorização.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Saída HTTP da aplicação; API exposta → flask-api-design; operação de egress/DNS → Infra; política SSRF → segurança. Requests é referência, não dependência obrigatória. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F27 — quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts)
- [F28 — Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
