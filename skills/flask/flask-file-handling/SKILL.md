---
name: flask-file-handling
description: Receber e servir arquivos Flask com limites, destino controlado e autorização. Use em multipart/download; nome sanitizado e extensão permitida não comprovam conteúdo seguro.
---

# Arquivos em Flask

## Entrada

Tipos/tamanho aceitos, destino autorizado, política de retenção/quarentena, identidade e regra de acesso ao objeto.

## Procedimento técnico

1. Definir limites de corpo e formulário compatíveis com app, servidor e proxy; MAX_CONTENT_LENGTH limita request, não apenas campo de arquivo.
2. Validar presença e nome; secure_filename pode produzir vazio. Gerar identificador interno para evitar colisão e não usar caminho enviado pelo usuário.
3. Salvar em diretório controlado fora de static, sem execução. Validar conteúdo segundo contrato; extensão/MIME declarado não provam tipo. Formatos ricos, arquivos compactados ou malware exigem política especializada.
4. Verificar autorização antes de upload/download e relacionar ID a caminho aprovado no servidor. Usar send_from_directory com diretório confiável; não usar send_file de caminho arbitrário de request.
5. Tratar gravação incompleta e falha de metadados com limpeza/compensação explícita. Definir colisão, quota e retenção antes de aceitar arquivo permanente.
6. Testar corpo excedido, nome vazio/traversal, acesso de outro usuário e arquivo inexistente sem escrever em destino real.

## Exemplo mínimo ou ensaio de decisão

Ensaio: corpo maior que limite retorna 413; nome ../../payload.txt jamais seleciona diretório pai; ID aleatório interno resolve para diretório autorizado. Nome que sanitiza para vazio recebe erro, não sobrescreve arquivo. Usuário B não baixa upload de A, mesmo conhecendo ID; arquivo ativo nunca fica sob static. Conteúdo que declara text/plain mas contém outro formato é tratado pela política escolhida, sem alegar antivírus por verificar extensão.

## Verificação

Usar tmp_path e multipart sintético, comparar diretório antes/depois das falhas e testar download negado sem conteúdo/headers sensíveis. Separar teste de limite Flask de limite do proxy.

## Falhas e critérios bloqueantes

Bloquear destino controlado por usuário, overwrite silencioso, download sem permissão ou armazenamento executável. Não extrair arquivo compactado sem proteção de expansão e caminhos.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração HTTP de arquivos; armazenamento/scan/retenção → Infra/segurança; permissão → flask-authorization. Não implementar antivírus nem abrir armazenamento real. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F07 — web-security](https://flask.palletsprojects.com/en/stable/web-security/)
- [F20 — fileuploads](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/)
