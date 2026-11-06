---
name: flask-deployment
description: Preparar WSGI, Docker, configuração externa, persistência e runbook Flask para operação autorizada. Use para ensaio local e handoff Infra, sem publicar serviço real.
---

# Entrega operacional de Flask

## Entrada

Factory/import path, servidor WSGI escolhido, artefato/versões fixadas, topologia de proxy, dados duráveis e ambiente autorizado.

## Procedimento técnico

1. Selecionar servidor WSGI compatível com plataforma e dependências aprovadas. flask run/debugger/reloader são apenas desenvolvimento, inclusive quando uso operacional é interno.
2. Validar config antes do bind; executar artefato sem segredos embutidos, usuário mínimo e diretórios graváveis explícitos. Separar migração da inicialização de cada worker.
3. Em Docker fixar base/dependências aprovadas, copiar só artefatos necessários e manter dados em volume fora da camada descartável. Não copiar .env ou cache de credenciais.
4. Publicação de porta de ensaio usa loopback no host; bind interno do container e bind publicado são decisões distintas. EXPOSE não publica porta.
5. Configurar ProxyFix somente com proxies confiáveis e contagem exata por cabeçalho/topologia; não confiar em X-Forwarded-* de cliente direto. Validar hosts conforme contrato.
6. Runbook define saúde, logs, timeout/concorrência, atualização, migração, backup/recuperação e parada. Encaminhar LAN/VPN/internet/TLS/DNS/firewall à Infra.
7. Registrar HTTP local e persistência após recriação, ou marcar não comprovado se Docker/daemon não estiver disponível. Não iniciar daemon nem abrir porta como efeito de preflight.

## Exemplo mínimo ou ensaio de decisão

Ensaio documental de implantação: app usa WSGI aprovado no container, escuta interface interna, e publicação proposta 127.0.0.1:8080:8080 restringe o teste ao host. GET /health responde sem dados sensíveis; gravar item, recriar container preservando volume e reler comprova persistência quando executado. localhost atende host; LAN exige rota/firewall; VPN acrescenta rede privada; internet exige exposição e TLS autorizados. ProxyFix sem proxy conhecido permanece desabilitado. Roteiro não comprova execução Docker.

## Verificação

Antes da operação confrontar imagem/config/runbook com ambiente. Ensaiar HTTP, logs e volume, anotando comandos/resultados. Ausência de Docker mantém teste e requisito operacional abertos.

## Falhas e critérios bloqueantes

Bloquear debugger operacional, segredo em imagem, volume ausente para dado durável ou ProxyFix confiando em cabeçalho arbitrário. Não usar teste Python como substituto de HTTP no container.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Preparação Flask e ensaio autorizado; Infra executa topologia, serviço, TLS/rede e backup. Sem instalação global, login, publicação em LAN/internet ou escrita PROD. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F11 — deploying](https://flask.palletsprojects.com/en/stable/deploying/)
- [F22 — proxy_fix](https://flask.palletsprojects.com/en/stable/deploying/proxy_fix/)
- [F25 — port-publishing](https://docs.docker.com/engine/network/port-publishing/)
