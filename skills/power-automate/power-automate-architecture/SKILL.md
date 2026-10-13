---
name: power-automate-architecture
description: Classifica e integra etapas Power Automate Cloud e Desktop. Use para desenhar uma automação mista, seu contrato de troca, responsabilidades e evidências.
---

# Power Automate Architecture

## Procedimento

1. Confirmar objetivo, cliente, ambiente, entradas, saídas, restrições e aceite. Classificar cada etapa: **Cloud** para gatilhos e conectores de serviços; **Desktop** para ações no PAD e interação com aplicativos locais; **compartilhada** para o contrato, segurança, observabilidade e operação entre os lados. Uma solução pode ter as três classes. Encaminhar a autoria às skills Cloud e Desktop correspondentes.
2. Desenhar a sequência entre os lados e registrar **quem inicia cada troca**. Para cada fronteira, declarar gatilho, origem e destino lógico, esquema de entradas e saídas, identificador de correlação, identidade e permissão de cada lado, resposta esperada, timeout, repetição, falha e responsável pelo diagnóstico e pela correção. Definir como a mesma operação é reconhecida em uma repetição para evitar efeito duplicado. Não presumir que uma confirmação de recebimento prove que o trabalho terminou.
3. Separar cliente e LOCAL/DEV/HML/PROD em configurações, conexões, credenciais, destinos e evidências. Usar placeholders nos artefatos; validar no ambiente autorizado as identidades e permissões necessárias para cada lado. Não transportar endpoint, conexão, ID ou dado de outro cliente ou ambiente. Mudanças de permissão, publicação e PROD passam pelo gate humano.
   Antes de considerar a solução pronta, aplicar a [prontidão transversal](references/prontidao-transversal.md) ao ambiente e ao tenant autorizados. Registrar cada checagem como confirmada, pendente ou não aplicável, com evidência e responsável; não inferir prontidão a partir de um protótipo ou da licença de outra conta.
4. Desenhar o caminho de erro: origem registra uma falha sanitizada com correlação; destino acusa recebimento, classifica e encaminha ao responsável; falha de entrega tem retry limitado e escalonamento definido. Não incluir segredo, payload sensível ou dump de tela/log no aviso. Para um padrão de bot Desktop que relata erro a webhook Cloud e avisa no Teams, usar o [contrato misto sanitizado](references/contrato-misto-sanitizado.md) como modelo de desenho, não como implementação pronta.
5. Registrar evidências **separadas**: Cloud — definição validada, preflight, inspeção no designer e execução controlada; Desktop — Robin aceito na colagem, correções no designer e execução real; integração — troca com correlação observável, falha e notificação. Uma evidência não substitui outra. Entregar artefato, testes, documentação, riscos, premissas e pendências por lado.
6. Fazer handoff para o especialista Cloud ou Desktop quando a solução exigir autoria ou calibração; para segurança/infraestrutura quando exigir webhook, autenticação, rede ou permissão fora do escopo. O handoff leva o contrato e as pendências, sem credenciais.

## Entrada e saída

**Entrada:** objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

**Saída:** classificação das etapas; diagrama ou sequência; contrato de cada fronteira; responsáveis; plano de falhas e correlação; matriz de evidências; riscos, premissas e handoffs.

## Limites

Esta skill orienta arquitetura compartilhada. Autoria Cloud usa `design-flow-cloud`; autoria PAD usa `design-flow-desktop`, com Robin e calibração humana. FlowAgent não cria ações PAD por este procedimento. Contrato desenhado ou protótipo salvo não comprovam execução. Não executar em PROD, publicar, expor segredos ou ampliar permissões sem autorização. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
