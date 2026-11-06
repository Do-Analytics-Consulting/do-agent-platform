---
name: flask-session-security
description: Definir cookies, segredo externo, duração e logout da sessão Flask. Use quando a aplicação emprega sessão; cookie assinado padrão não mantém conteúdo confidencial.
---

# Sessões seguras Flask

## Entrada

Mecanismo de sessão escolhido, ambientes HTTP local/HTTPS operacional, política de duração, revogação e sensibilidade dos dados.

## Procedimento técnico

1. Definir conteúdo mínimo como identificador e estado não confidencial. A sessão padrão assina o cookie; usuário pode ler conteúdo e revogação global exige estratégia própria.
2. Carregar SECRET_KEY de fonte externa autorizada, sem fallback operacional fixo. Planejar rotação compatível com versão instalada e invalidação conforme risco.
3. Em HTTPS operacional configurar SESSION_COOKIE_SECURE=True, HTTPONLY=True e SAMESITE conforme fluxo. SameSite não substitui CSRF. Usar domínio/caminho mínimos.
4. Definir se session.permanent é necessário e alinhar PERMANENT_SESSION_LIFETIME com política. Não tratar expiração como garantia de revogação de cookie roubado.
5. Limpar sessão na autenticação e logout, testar cookie emitido e acesso posterior. Diferenciar perfil HTTP local que não envia cookie Secure.

## Exemplo mínimo ou ensaio de decisão

Ensaio: configuração operacional com HTTPS emite Secure, HttpOnly e SameSite=Lax para o fluxo comum escolhido. Login armazena só user_id; logout limpa estado e a próxima rota protegida nega acesso. Reapresentar um cookie antigo é teste separado de revogação: sessão padrão não garante revogação individual. Se o requisito exigir encerramento imediato de todas as sessões, propor armazenamento/revogação no servidor, sem alegar que clear() resolve.

## Verificação

Inspecionar Set-Cookie no test client HTTPS e valores de config sem imprimir segredo. Testar duração escolhida e revogação se contratada; registrar diferenças do perfil DEV.

## Falhas e critérios bloqueantes

Bloquear segredo ausente ou dados confidenciais no cookie. Não desabilitar proteção de cookie operacional para contornar teste HTTP.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Política de sessão; configuração → flask-configuration; identidade → flask-authentication. Rotação e revogação exigem contrato e teste do mecanismo efetivamente usado. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F07 — web-security](https://flask.palletsprojects.com/en/stable/web-security/)
- [F09 — config](https://flask.palletsprojects.com/en/stable/config/)
