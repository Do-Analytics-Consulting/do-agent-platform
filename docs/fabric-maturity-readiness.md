# Microsoft Fabric: revisão de maturidade

A capability `microsoft-fabric` continua ativa e sujeita a confirmação explícita em LOCAL, DEV e HML. O agente distingue desenho, execução, migração e handoff. As 43 dependências declaradas permanecem disponíveis para clientes existentes: o runtime copia essa lista ao compor a capability, portanto removê-las agora retiraria skills do plugin. A instrução do agente passa a escolher e carregar apenas as skills pertinentes à tarefa.

## Cenários cobertos nesta revisão

| Situação | Decisão verificável |
| --- | --- |
| CRM incremental | Separar movimento, orquestração e armazenamento; esclarecer deletes e empate no watermark antes de fechar a arquitetura. |
| Lakehouse com resposta perdida | Consultar run, lote e destino; replay do mesmo lote mantém a mesma contagem e chaves. |
| Promoção de Lakehouse e notebook | Verificar suporte por item, binding e configuração do destino; Git não restaura dados. |
| Validação pré-promoção | `not_verifiable` em segurança obrigatória ou lote não reconciliado bloqueia o aceite técnico. |

## Evidência de composição

Piloto sintético LOCAL/DEV em projeto temporário, com snapshot da branch: `plan` propôs Fabric como `ready`; `init`, `compose`, `validate` e `resolve` concluíram; o projeto recebeu `fabric-data-engineering-agent`, 43 skills e as referências permitidas a `fabric-local` e `fabric-core`. A inspeção confirmou arquivos de todas as skills e o agente materializado. Isso verifica composição local, não autenticação MCP, execução de workload nem comportamento autônomo do agente.

Uma intenção que menciona `Microsoft Fabric` e `Lakehouse` também propõe `database-workloads`. Nesse caso, `resolve` exige confirmar as duas capabilities se a tarefa continuar citando ambas. A primeira tentativa do piloto parou nessa regra; a segunda, com tarefa específica de pipeline Fabric, concluiu.

## Limite e próximo passo

As avaliações YAML validam estrutura e registram critérios para revisão manual; o runner atual não pontua respostas de um agente. Reduzir as dependências materiais exige um mecanismo de seleção opcional ou capabilities menores com migração explícita para os projetos já compostos. Essa mudança deve ser tratada separadamente, com teste de compatibilidade; o presente corte preserva o acesso publicado.
