# Matriz de validação Fabric

## Estados

- `pass`: controle verificado com evidência.
- `fail`: comportamento ou estado viola o critério.
- `not_applicable`: justificativa explícita.
- `not_verifiable`: capacidade, acesso ou evidência ausente; bloqueia quando o controle é obrigatório.

## Controles

| Área | Controle | Evidência esperada |
|---|---|---|
| Contexto | Cliente, repo, ambiente e escopo coincidem | Contexto propagado e paths |
| Versão | Artefato testado é o que será promovido | Commit/hash/definição |
| Dependência | Itens e ordem de deploy estão completos | Grafo/inventário |
| Configuração | IDs, conexões, parâmetros e schedules pertencem ao ambiente | Valores mascarados e resolução |
| Dados | Schema, grão, chave, contagem e qualidade atendem contrato | Queries/métricas de reconciliação |
| Reexecução | Mesmo lote não duplica nem perde registros | Dois runs controlados |
| Falha | Erro é observável, classificado e retomável | Run/log/runbook |
| Segurança | Menor privilégio e acesso efetivo foram verificados | Matriz e teste negativo |
| Capacidade | Janela e concorrência são suportadas | Métricas e duração |
| Entrega | Smoke test e rollback são reproduzíveis | Resultado e comando/plano |
| Documentação | Owner, SLA, lineage e operação estão atuais | Documento versionado |

## Severidade

- **Crítica:** exposição de segredo/dado, cliente ou ambiente incorreto, escrita PROD não aprovada.
- **Alta:** perda/duplicação, acesso excessivo, rollback impossível, contrato incompatível.
- **Média:** observabilidade, documentação ou performance insuficiente sem impacto imediato.
- **Baixa:** melhoria de clareza/manutenção sem risco operacional atual.

## Testes mínimos

1. Validar definição e referências.
2. Executar caso representativo autorizado.
3. Reexecutar o mesmo lote e reconciliar.
4. Introduzir falha segura de entrada/contrato e verificar bloqueio acionável.
5. Verificar usuário/grupo sem acesso esperado.
6. Executar smoke test após promoção em ambiente não produtivo.
7. Exercitar ou revisar rollback conforme risco.

## Formato do relatório

Registrar controle, estado, evidência, observação, severidade, owner e próxima ação. Fatos observados, inferências e premissas devem ficar separados. Não declarar “validado” quando a conclusão veio apenas de inspeção estática.

### Exemplo de decisão

Definição, dependências e smoke test de um pipeline passam. Não há identidade de teste sem acesso para o controle de segurança, e o destino contém um lote cujo run terminou após timeout sem reconciliação. Marcar segurança `not_verifiable` e reexecução `fail`; decisão técnica `fail`, mesmo que o pipeline mostre `Succeeded` em uma execução posterior. Solicitar teste negativo com a identidade real e reconciliar o lote ambíguo antes de repetir a validação. Não preencher lacunas com inferências.
