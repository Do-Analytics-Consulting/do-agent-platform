---
name: deliver-power-automate
description: Prepara, revisa e verifica entrega de soluções Power Automate entre ambientes, incluindo dependências Cloud e Desktop, referências de conexão e estado após importação. Use para ALM e promoção; desenho de flow usa as skills de autoria.
---

# Deliver Power Automate

## Procedimento

1. Confirmar cliente, origem, destino, versão, componentes Cloud/Desktop, responsável, janela, critérios de aceite e autorização. Aplicar o [roteiro de entrega por solução](references/entrega-solucao.md) ao pacote real; marcar cada gate confirmado, pendente ou não aplicável.
2. Inventariar solução e dependências: flows, conectores, referências de conexão, variáveis de ambiente, identidades, máquina/grupo e, para PAD v2, binários necessários. Separar valores de cada ambiente e verificar DLP, licença e permissões no destino.
3. Antes de qualquer importação, registrar estado dos flows no destino, impacto de interrupção/religamento, plano de reversão e teste em ambiente autorizado. Inspecionar solução e pacote exportado; não assumir que importação mantém flows desligados.
4. Executar promoção somente no ambiente e janela autorizados. Mapear referências e variáveis sem inserir segredo no artefato; confirmar dono, conexões e estado após importar. Se um gate estiver pendente, entregar plano e handoff ao responsável em vez de declarar release pronta.
5. Verificar por componente: definição e dependências importadas, teste controlado, resultado funcional, histórico/correlação, estado final e capacidade de reversão. Registrar evidências, riscos, premissas e diferenças entre pacote validado e ambiente destino.

## Limites

Esta skill não concede autorização para publicar em PROD, ativar flow, alterar DLP/licença ou apagar componente. Managed/unmanaged e schema PAD exigem análise da solução existente; não aplicar migração destrutiva genérica. Handoff de implementação Cloud/Desktop aos especialistas correspondentes e de política/infraestrutura aos donos do tenant.
