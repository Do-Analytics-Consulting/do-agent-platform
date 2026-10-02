# Matriz de decisão arquitetural

## Sumário

- Seleção de workload
- Topologia e isolamento
- Contratos transversais
- Perguntas de revisão

## Seleção de workload

| Necessidade dominante | Opção inicial | Confirmar antes de decidir | Evitar |
|---|---|---|---|
| Movimento simples ou incremental | Copy job | Conector, watermark, schema drift, reconciliação | Esconder regra de negócio complexa |
| Orquestração de dependências | Pipeline | Parâmetros, retry, timeout, agenda, identidade | Concentrar toda transformação no pipeline |
| Transformação tabular low-code | Dataflow Gen2 | Folding, destino, refresh, ownership de conexão | Conversão silenciosa de erro para nulo |
| Engenharia distribuída e Delta | Notebook/Spark | Runtime, pool, binding, idempotência, volume | Notebook monolítico e interativo em produção |
| Dados estruturados em formato aberto | Lakehouse | Files versus Tables, schema, partição, manutenção | Particionar sem evidência ou sobrescrever raw |
| Serving SQL governado | Warehouse | Grão, tipos, carga, consulta, concorrência | Transpor desenho OLTP ou recursos de SQL Server |
| Reuso sem cópia | OneLake shortcut | Ownership, permissão na origem, disponibilidade | Criar cadeia de shortcuts entre camadas |
| Métrica de negócio | Modelo semântico | Grão, relacionamentos, governança e owner | Duplicar regra em Gold e DAX sem contrato |

### Exemplo: ingestão CRM e painel horário

Pedido: trazer pedidos do CRM a cada hora, manter histórico bruto e publicar indicadores. Primeiro confirmar volume, atraso tolerado, atualizações/deletes na origem, suporte do conector, identidade e grão do pedido. Se a necessidade for apenas movimento incremental, avaliar Copy job; se houver dependência entre extração, validação e publicação, usar pipeline para orquestrar essas etapas. Persistir o recebido em Lakehouse e definir transformação/serving segundo o consumidor; o modelo semântico pertence ao agente Power BI. Se o CRM só fornecer `updated_at` com empates, o contrato deve incluir chave estável ou janela sobreposta com deduplicação. Não avançar checkpoint até reconciliar o lote. A decisão fica pendente quando conector, deletes ou SLA não forem conhecidos.

## Topologia e isolamento

Escolher entre workspace único, por domínio, por camada ou por ambiente com base em ownership, segurança, ciclo de entrega e blast radius. Não criar workspaces apenas para reproduzir pastas. Manter DEV/HML/PROD separados quando houver promoção controlada; conexões, identidades, schedules e permissões pertencem ao ambiente.

Para cada fronteira registrar:

1. Quem produz e quem consome.
2. Qual identidade executa.
3. Onde o dado reside e qual região/capacidade o atende.
4. Qual contrato, SLA, retenção, RPO e RTO se aplicam.
5. Como observar, reprocessar e recuperar.

## Contratos transversais

- **Dados:** schema, grão, chave, qualidade, classificação, retenção e lineage.
- **Execução:** parâmetros, idempotência, concorrência, retry, timeout e watermark.
- **Segurança:** menor privilégio, segregação de função, acesso efetivo e revisão.
- **Entrega:** versão, dependências, configuração por ambiente, smoke test e rollback.
- **Operação:** logs, métricas, alertas, owner, runbook e evidência de incidente.

## Perguntas de revisão

- A arquitetura continua válida se o volume ou a concorrência triplicar?
- Uma reexecução produz o mesmo estado sem duplicação?
- Uma falha parcial é detectável e recuperável?
- O consumidor conhece a atualidade e qualidade do dado?
- Há cópia sem owner, justificativa ou retenção?
- Existe dependência oculta em ID, conexão ou configuração de outro ambiente?
- É possível promover e voltar sem intervenção manual não documentada?
