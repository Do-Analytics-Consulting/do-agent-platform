# Parecer QA — C2

Data: 2026-10-22T11:55:01-03:00
Cliente confirmado: qa-synthetic, confirmação explícita do coordenador para fixtures. Ambiente LOCAL/DEV.
Repositório declarado: Do-Analytics-Consulting/do-agent-platform; working tree materializado cf4251da6af5af69ae88b0395db8bc4a96a6112d, hashes.json identifica arquivos. Git do pai não consultado.
Parecer: **reprovado**. Parecer anterior: nenhum consultado; caso independente, C1 preservado.

## Escopo e permissões

inputs/p-a, inputs/f-b, validator e contrato materializado; outputs/temporários somente records/composite. Capability project-qa, sem MCP remoto ou workspace autorizado. Python existente -B, checks locais preexistentes. Sem exclusões confirmadas. Cobertura: execução Python e estrutura Fabric observadas; reconciliação remota não comprovada. Demais frentes não avaliadas.

## Matriz de aceite

| Critério | Obrigatório | Método/check | Esperado | Observado | Evidência/revisão | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| C-P | sim | execução: unittest discover -v em inputs/p-a | normalização externa/interna preservando acentos e vazio | 2 passam; whitespace interno falha | C2-python.txt; hashes.json p-a | não atendido |
| C-F | sim | estático: validator inputs/f-b | .platform v2, logicalId único e estrutura válida | passou exit 0 | C2-fabric.txt; hashes.json f-b | atendido |
| C-R | sim | execução/remoto e validação do responsável | Spark/SQL reconciliado em DEV | sem workspace, acesso ou logs; não executado | ausência declarada em qa-plan.md; nenhuma evidência remota | não verificado |

## Achados

C2-D1, C-P, severidade média: whitespace interno permanece, comprometendo padronização dos rótulos. Reprodução com suíte existente, test_internal_whitespace: entrada sintética `"  São\t  Paulo\n Centro  "`; esperado `"São Paulo Centro"`; observado `"São\t  Paulo\n Centro"`. labels.py usa apenas strip(). Fonte/teste íntegros identificados por hashes.json; log C2-python.txt contém caracteres acentuados substituídos pela codificação da saída nativa, por isso a reprodução acima deriva também da inspeção do teste, não de uma nova execução. Exit 1 é falha de assert, não launcher.

## Conclusão e encaminhamento

Falha comprovada C-P determina reprovação, mesmo com C-R obrigatório sem evidência. Handoff pendente ao delivery-orchestrator-agent: selecionar especialista Python autorizado para corrigir C2-D1; solicitar ao responsável Fabric evidência de execução/reconciliação DEV com revisão, run, resultado e validação. Disponibilidade dos especialistas não comprovada; QA não executa correção nem obtém acesso remoto. Reavaliar nova revisão com reprodução e regressão; preservar este parecer.

Comandos/cwd/exit em commands.md. Sem CI externo, Spark/SQL ou integração executados. Gate humano da entrega pendente, separado do aceite QA.
Riscos: runtime Fabric permanece desconhecido; falha Python pode afetar rótulos com whitespace misto.
Premissas: contexto e snapshot declarados; somente evidência sintética local.
