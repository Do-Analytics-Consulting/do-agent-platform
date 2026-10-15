# Skills — Power Automate

| Skill | Uso |
| --- | --- |
| `power-automate-architecture` | Classificar etapas Cloud/Desktop e definir o contrato entre elas. |
| `design-flow-cloud` | Desenhar e prototipar Cloud Flow com conectores, validação, preflight e evidência separada da execução. |
| `design-flow-desktop` | Gerar Robin por subfluxo; aplicar via MCP local em fluxo existente quando disponível ou entregar bloco copiável, com ajuste humano no PAD quando necessário. |
| `automate-ui-desktop` | Desenhar ações web e UI com seletores locais como placeholders e calibração no PAD. |
| `use-connectors-desktop` | Desenhar ações de conectores no PAD com Robin e referências de conexão observados. |
| `diagnose-flow-cloud` | Investigar gatilho, histórico, ações, conexões e efeitos de um Cloud Flow existente. |
| `diagnose-flow-desktop` | Investigar erro de design, fila, máquina, sessão e ação de um Desktop Flow existente. |
| `deliver-power-automate` | Preparar e verificar uma solução Power Automate entre ambientes, com gates de ALM. |

As oito estão `active` no catálogo da plataforma. O Do Agent pode propor Power Automate pela intenção ou pelos arquivos do projeto, mas só compõe e copia estas skills para `.agents/skills` quando o projeto confirmar a capability. Uma nova tarefa do Codex carrega as skills copiadas; o plugin instalado na máquina, por si, não ativa esta capability. O MCP Desktop requer instalação local em cada máquina, conforme o [guia do servidor](../../mcp/servers/power-automate-desktop/README.md).

## Cobertura pesquisada

| Área | Procedimento e fonte |
| --- | --- |
| Cloud: gatilhos, conectores, expressões, paginação, concorrência, falhas, testes e monitoramento | [Autoria Cloud e fontes Microsoft Learn](design-flow-cloud/references/autoria-cloud-oficial.md) |
| Desktop: Robin, subfluxos, elementos de UI, credenciais, erros, teste e execução attended/unattended | [Guia Desktop e fontes Microsoft Learn](design-flow-desktop/references/guia-operacional-desktop.md) |
| Catálogos PAD para descoberta: ações e operações de conectores, sem sintaxe Robin validada | [Ações](design-flow-desktop/references/catalogs/pad-actions/INDEX.md) e [conectores](design-flow-desktop/references/catalogs/pad-connectors/INDEX.md) |
| Transversal: solução e ALM, DLP, identidade, licença, máquina, capacidade e correlação | [Prontidão transversal e fontes Microsoft Learn](power-automate-architecture/references/prontidao-transversal.md) |
| Diagnóstico Cloud: execução ausente, falha, resultado errado e reenvio seguro | [Roteiro Cloud](diagnose-flow-cloud/references/diagnostico-cloud.md) |
| Diagnóstico Desktop: design, fila, máquina, ação e diferença entre logs locais e do portal | [Roteiro Desktop](diagnose-flow-desktop/references/diagnostico-desktop.md) |
| Entrega: dependências, referências, PAD v2, importação, estado e reversão | [Roteiro de solução](deliver-power-automate/references/entrega-solucao.md) |

Os [padrões Cloud sanitizados](design-flow-cloud/references/padroes-cloud-sanitizados.md) e o [contrato misto sanitizado](power-automate-architecture/references/contrato-misto-sanitizado.md) são evidência local de casos estudados. A pesquisa oficial amplia a cobertura para outros cenários; nenhum dos documentos substitui a verificação no tenant e um piloto executado.

## Divisão de responsabilidade

`design-flow-desktop` coordena Robin, subfluxos e gravação via `power-automate-desktop-authoring`; `automate-ui-desktop` cobre web/UI e `use-connectors-desktop` cobre conectores dentro do PAD. `design-flow-cloud` usa FlowAgent para fluxos Cloud. Diagnóstico e entrega têm skills próprias. A composição depende de confirmação da capability; os roteiros não substituem teste no tenant, calibração PAD e gates de publicação ou PROD.
