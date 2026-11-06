---
name: flask-documentation
description: Documentar contrato HTTP, configuração, testes e runbook reproduzível de uma app Flask. Use para entrega e revisão com evidências e limitações explícitas.
---

# Documentação de aplicação Flask

## Entrada

Commit revisado, contratos de rotas, configuração por nome, comandos realmente executados e resultados/pendências.

## Procedimento técnico

1. Reusar do-documentation e registrar arquitetura mínima, factory/import path e requisitos exatos do ambiente isolado.
2. Documentar método/path, autenticação, permissão, entrada, erro e efeito de cada rota pública; incluir exemplos sintéticos sem token real.
3. Criar tabela de variável: finalidade, obrigatoriedade, tipo e fonte autorizada; nunca copiar valores de segredos ou config inteira.
4. Separar comando de desenvolvimento local de servidor WSGI operacional. Runbook inclui saúde, logs, dados persistentes, migração e recuperação, com responsável.
5. Vincular requisito a comando, resultado e arquivo de evidência; rotular planejado, simulado, executado e bloqueado. Não apresentar status planned como capacidade ativa.
6. Entregar handoffs com entradas/saídas/aceite e revisão humana requerida; nenhum leitor deve depender de memória .specs ignorada para reproduzir.

## Exemplo mínimo ou ensaio de decisão

Ensaio documental: README de uma API informa factory package:create_app, nomes de variáveis e comando pytest focal; contrato lista 201/400/404 e autorização. Runbook descreve volume de dados e recuperação. Se teste Python passou mas Docker está indisponível, a matriz registra Python executado e HTTP/container não comprovado. O revisor consegue encontrar comando, commit e saída para cada alegação; ausência de qualquer um deixa a alegação pendente.

## Verificação

Percorrer documentos como novo operador em ambiente descartável; confrontar comandos com logs de execução e checar links locais e fontes oficiais. Roteiro documental não equivale a execução do comando.

## Falhas e critérios bloqueantes

Bloquear instrução que expõe segredo, usa flask run como serviço operacional ou promete recuperação nunca ensaiada.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Docs de Flask; identidade visual/editorial → documentação/UI; deploy → flask-deployment e Infra. Não gerar documentação de serviço inexistente como fato. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F01 — quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)
- [F11 — deploying](https://flask.palletsprojects.com/en/stable/deploying/)
