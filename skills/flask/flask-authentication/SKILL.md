---
name: flask-authentication
description: Integrar identidade, login e logout em Flask com mecanismo escolhido pelo projeto. Use para sessões ou provedor existente; autorização por recurso é uma etapa separada.
---

# Autenticação Flask

## Entrada

Fonte de usuários/provedor, política de sessão ou bearer token, fluxo de login, endpoints protegidos e restrições de credencial.

## Procedimento técnico

1. Identificar quem verifica a identidade: provedor aprovado ou cadastro local existente. Reusar verificador de senha do mecanismo escolhido, nunca comparar senha armazenada em texto.
2. Validar login na fronteira, aplicar proteção CSRF em credenciais automáticas e mensagem de falha que não confirme existência de conta.
3. Após sucesso, limpar estado anterior de sessão e guardar só identificador mínimo; carregar usuário atual pelo mecanismo escolhido. Tratar usuário removido/desabilitado como não autenticado.
4. Proteger rotas com comportamento apropriado ao consumidor: redirect de página ou 401 de API. Validar next/redirect por destino permitido, sem refletir URL arbitrária.
5. Logout invalida estado sob controle da aplicação; distinguir limpeza do cookie de revogação de token externo. Testar falha, sucesso e requisição após logout.

## Exemplo mínimo ou ensaio de decisão

Ensaio: navegador anônimo recebe redirect para login em rota de página; API equivalente recebe 401. Login com credencial inválida não cria sessão; válido limpa estado prévio e permite identificar o usuário. Logout seguido de GET protegido volta ao estado anônimo. Tentativa com next=https://destino-nao-autorizado.invalid não redireciona para esse host. Este roteiro não implementa SSO nem demonstra força bruta mitigada.

## Verificação

Usar usuários sintéticos e cliente de teste com sessão preservada; inspecionar somente chaves não sensíveis. Testar também conta desativada entre requisições e acesso direto à URL.

## Falhas e critérios bloqueantes

Bloquear senha em log, retorno de credenciais ao cliente, bypass de validação de token ou login remoto sem autorização. Não confundir autenticado com autorizado.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração de identidade. OAuth/SSO/MFA requer contrato do provedor e revisão de segurança; disponibilidade do provedor não é presumida. Sessão → flask-session-security; permissões → flask-authorization. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F06 — views](https://flask.palletsprojects.com/en/stable/tutorial/views/)
- [F07 — web-security](https://flask.palletsprojects.com/en/stable/web-security/)
