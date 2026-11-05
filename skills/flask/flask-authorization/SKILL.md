---
name: flask-authorization
description: Aplicar permissão por ação e recurso em views Flask antes de ler ou escrever dados protegidos. Use para impedir acesso cruzado mesmo com usuário autenticado.
---

# Autorização Flask

## Entrada

Matriz ação/recurso/identidade, regra de propriedade ou tenancy, comportamento 403/404 e locais de acesso a dados.

## Procedimento técnico

1. Localizar todos os caminhos que leem ou modificam o recurso, incluindo download, listagem, comandos e tarefas.
2. Carregar identidade confiável do mecanismo de autenticação; não aceitar owner_id ou role fornecidos pelo corpo como prova de permissão.
3. Restringir consulta ao escopo autorizado ou verificar objeto carregado antes de retornar conteúdo e antes da mutação.
4. Definir política consistente: 401 quando sem identidade; 403 ou 404 para acesso negado conforme risco de revelar existência. Filtrar também coleções.
5. Negar por padrão ação sem regra; criar teste com dois usuários e provar estado anterior/depois em negação.

## Exemplo mínimo ou ensaio de decisão

Ensaio: recurso 7 pertence a A. A pode consultar/editar; B autenticado conhece /items/7, mas recebe 404 pela política deste projeto; anônimo recebe 401. B envia owner_id=A no JSON e continua sem permissão. A listagem de B não contém o recurso. Um snapshot do conteúdo antes/depois da tentativa de B deve ser idêntico. A decisão 404 aqui é local e não requisito universal de Flask.

## Verificação

Testar permissão por objeto e ação separadamente: leitor não escreve; proprietário de outro tenant não lê. O teste compara resposta e banco, sem depender de botão oculto.

## Falhas e critérios bloqueantes

Bloquear se regra não tiver dono ou se só houver restrição no frontend. Não autorizar após realizar efeito externo ou commit.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Política aplicada no backend; modelo de papéis corporativo requer segurança/arquitetura. Reusar autenticação, sem duplicar login. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F08 — blog](https://flask.palletsprojects.com/en/stable/tutorial/blog/)
