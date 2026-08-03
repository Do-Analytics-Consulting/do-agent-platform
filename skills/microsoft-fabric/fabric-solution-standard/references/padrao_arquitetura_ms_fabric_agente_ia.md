# Padrão de Arquitetura Microsoft Fabric para Agentes de IA

> **Finalidade:** este documento deve ser utilizado por agentes de IA para projetar, gerar, revisar, corrigir e validar soluções no Microsoft Fabric.
>
> **Prioridade:** as regras marcadas como **OBRIGATÓRIO** não podem ser ignoradas sem uma justificativa técnica explícita.
>
> **Objetivo:** garantir uma arquitetura simples, escalável, organizada, segura, idempotente e de fácil manutenção.

---

## 1. Escopo

Este padrão se aplica a:

- Workspaces do Microsoft Fabric.
- Lakehouses, Warehouses e bancos analíticos.
- Copy Jobs, Pipelines, Dataflows Gen2 e Notebooks.
- Processos de ingestão, transformação e orquestração.
- Arquitetura Bronze, Silver e Gold.
- Modelos semânticos e relatórios Power BI.
- Cargas Full Load, Incremental, CDC, Snapshot e SCD.
- Qualidade, monitoramento, versionamento e implantação.

---

## 2. Princípio central da arquitetura

### 2.1. Workspace representa a unidade de negócio

**OBRIGATÓRIO:** cada workspace deve representar uma unidade de negócio ou domínio funcional.

Exemplos:

```text
Comercial
Financeiro
Recursos Humanos
Logística
Operações
Marketing
Corporativo
```

O agente **não deve** criar workspaces separados apenas para etapas técnicas, como:

```text
Bronze
Silver
Gold
Ingestão
Transformação
Power BI
```

As etapas técnicas devem ser organizadas em pastas dentro do workspace da unidade de negócio.

### 2.2. Ambientes

O workspace continua representando a unidade de negócio mesmo quando existe separação por ambiente.

Modelo simplificado:

```text
Comercial
Financeiro
Recursos Humanos
```

Modelo governado:

```text
Comercial - DEV
Comercial - HML
Comercial - PRD

Financeiro - DEV
Financeiro - HML
Financeiro - PRD
```

**Regra para o agente:**

- Não criar ambientes adicionais sem necessidade.
- Não desenvolver diretamente no workspace produtivo quando houver DEV/HML/PRD.
- Parametrizar conexões, caminhos e configurações que mudam entre ambientes.
- Nunca inserir credenciais diretamente em notebooks, pipelines ou arquivos versionados.

---

## 3. Estrutura obrigatória de pastas

Cada workspace deve seguir esta estrutura:

```text
00 - Lakehouse
01 - Ingestão
02 - Transformação
03 - Orquestração
04 - Consumo
05 - Qualidade e Monitoramento
90 - Pilotos
99 - Administração
```

### 3.1. `00 - Lakehouse`

Armazena os itens de persistência de dados:

- Lakehouses.
- Warehouses.
- Mirrored Databases.
- Eventhouses.
- Bancos KQL.
- SQL Databases.
- Shortcuts estruturais.

Exemplo:

```text
00 - Lakehouse
├── lh_bronze
├── lh_silver
├── lh_gold
└── wh_analytics
```

### 3.2. `01 - Ingestão`

Armazena os objetos responsáveis por mover dados da origem até o Fabric:

- Copy Jobs.
- Pipelines de cópia.
- Notebooks de extração.
- Dataflows Gen2 de ingestão.
- Eventstreams.
- Processos de APIs.
- Processos de CDC.

### 3.3. `02 - Transformação`

Armazena os objetos que limpam, padronizam, integram e modelam os dados:

- Notebooks PySpark ou Spark SQL.
- Dataflows Gen2 de transformação.
- Spark Job Definitions.
- Procedures e scripts SQL.
- Construção das camadas Silver e Gold.
- Cargas de dimensões e fatos.

### 3.4. `03 - Orquestração`

Armazena somente os objetos que coordenam execuções:

- Pipeline principal.
- Pipeline diário.
- Pipeline intradiário.
- Pipeline de fechamento.
- Pipeline de reprocessamento.
- Pipeline de atualização de modelo semântico.

**OBRIGATÓRIO:** pipelines de orquestração não devem conter transformações complexas. Devem chamar objetos especializados.

### 3.5. `04 - Consumo`

Armazena:

- Modelos semânticos.
- Relatórios Power BI.
- Relatórios paginados.
- Aplicativos Power BI.
- Data Agents.
- Objetos de consumo analítico.

### 3.6. `05 - Qualidade e Monitoramento`

Armazena:

- Validações de qualidade.
- Reconciliações.
- Logs de execução.
- Relatórios de monitoramento.
- Alertas de falha e atraso.
- Controles de SLA e volume.

### 3.7. `90 - Pilotos`

Armazena provas de conceito e testes temporários.

Regras:

- Deve existir preferencialmente apenas em DEV.
- Todo piloto deve possuir responsável e objetivo.
- Objetos aprovados devem ser reconstruídos na pasta definitiva.
- Não publicar oficialmente relatórios diretamente desta pasta.
- Não utilizar nomes como `teste_final`, `novo_teste` ou `versao_certa`.

### 3.8. `99 - Administração`

Armazena:

- Variable Libraries.
- Environments.
- Configurações.
- Tabelas de controle.
- Bibliotecas reutilizáveis.
- Funções utilitárias.
- Objetos administrativos.

---

## 4. Arquitetura de dados

O padrão é a arquitetura Medallion:

```text
Origem
  ↓
Bronze
  ↓
Silver
  ↓
Gold
  ↓
Modelo semântico
  ↓
Relatório ou aplicação
```

### 4.1. Bronze

Objetivo: preservar o dado recebido da origem com o menor nível possível de transformação.

Regras:

- Preservar colunas da origem.
- Adicionar metadados técnicos.
- Não aplicar regra de negócio.
- Não renomear colunas sem necessidade técnica.
- Não remover registros apenas por estarem incorretos.
- Registros inválidos devem ser identificados e tratados na Silver.
- O processo deve permitir reprocessamento.

Metadados recomendados:

```text
_ingestion_timestamp
_source_system
_source_object
_pipeline_run_id
_source_file
_operation_type
_is_deleted
```

Possíveis formatos:

- Arquivos originais em `Files/landing`.
- Tabelas Delta raw.
- Histórico de eventos CDC.
- Espelho atual da origem, quando essa decisão estiver documentada.

### 4.2. Silver

Objetivo: disponibilizar dados limpos, deduplicados, tipados e integrados.

Regras:

- Corrigir tipos de dados.
- Padronizar datas, códigos e textos.
- Remover duplicidades de forma determinística.
- Aplicar regras técnicas de qualidade.
- Resolver chaves de negócio.
- Tratar registros excluídos.
- Não aplicar agregações específicas de relatórios.
- Manter granularidade equivalente à entidade tratada.

### 4.3. Gold

Objetivo: disponibilizar dados prontos para analytics e consumo.

Regras:

- Preferir modelo dimensional estrela.
- Declarar a granularidade de cada fato.
- Utilizar chaves substitutas em dimensões quando necessário.
- Centralizar regras de negócio reutilizáveis.
- Não criar uma tabela Gold diferente para cada visual.
- Evitar colunas sem utilização analítica.
- Preparar as tabelas para Power BI, principalmente Direct Lake.

Objetos esperados:

```text
fato_vendas
dim_cliente
dim_produto
dim_vendedor
dim_calendario
agg_vendas_mensal
bridge_vendedor_regiao
snap_estoque_diario
```

---

## 5. Padrão de nomenclatura

### 5.1. Regras gerais

**OBRIGATÓRIO:**

- Usar `snake_case` em objetos técnicos.
- Usar letras minúsculas.
- Não usar acentos.
- Não usar espaços em nomes técnicos.
- Não usar nomes de pessoas.
- Não usar sufixos vagos como `final`, `final2`, `novo`, `copia`, `certo`, `ajustado` ou `v2` sem versionamento formal.
- O nome deve indicar tipo, finalidade e entidade.
- Como o workspace já identifica a unidade de negócio, não repetir a unidade em todos os objetos.

Regex geral recomendada:

```regex
^(lh|wh|pl|cj|dfg2|nb|sj|sc|mir|es|eh|kql|sm|rpt|rptp|app|dsh|env|vl|da)_[a-z0-9]+(?:_[a-z0-9]+)*$
```

### 5.2. Prefixos dos objetos Fabric

| Objeto | Prefixo | Exemplo |
|---|---:|---|
| Lakehouse | `lh_` | `lh_bronze` |
| Warehouse | `wh_` | `wh_analytics` |
| Pipeline | `pl_` | `pl_orq_carga_diaria` |
| Copy Job | `cj_` | `cj_ing_erp_pedidos` |
| Dataflow Gen2 | `dfg2_` | `dfg2_ing_excel_metas` |
| Notebook | `nb_` | `nb_trf_silver_pedidos` |
| Spark Job | `sj_` | `sj_trf_gold_vendas` |
| Shortcut | `sc_` | `sc_adls_historico_vendas` |
| Mirrored Database | `mir_` | `mir_sqlserver_erp` |
| Eventstream | `es_` | `es_ing_pedidos_tempo_real` |
| Eventhouse | `eh_` | `eh_telemetria` |
| Banco KQL | `kql_` | `kql_eventos_operacionais` |
| Modelo semântico | `sm_` | `sm_vendas` |
| Relatório | `rpt_` | `rpt_visao_executiva` |
| Relatório paginado | `rptp_` | `rptp_comissao_vendedores` |
| Aplicativo | `app_` | `app_comercial` |
| Dashboard | `dsh_` | `dsh_monitor_comercial` |
| Environment | `env_` | `env_spark_padrao` |
| Variable Library | `vl_` | `vl_configuracoes` |
| Data Agent | `da_` | `da_assistente_comercial` |

### 5.3. Prefixos por processo

| Processo | Código |
|---|---:|
| Ingestão | `ing` |
| Transformação | `trf` |
| Orquestração | `orq` |
| Qualidade | `dq` |
| Monitoramento | `mon` |
| Utilitário | `util` |
| Machine Learning | `ml` |
| Inteligência Artificial | `ai` |
| Prova de conceito | `poc` |

### 5.4. Exemplos aprovados

```text
cj_ing_erp_pedidos
pl_ing_api_clientes
nb_ing_api_vendedores
nb_trf_silver_pedidos
nb_trf_gold_fato_vendas
pl_orq_carga_diaria
nb_dq_validacao_vendas
sm_vendas
rpt_visao_executiva
```

### 5.5. Exemplos reprovados

```text
Pipeline1
Notebook Novo
carga_final
clientes_v2
relatorio_certo
teste_joao
fabric_comercial_pipeline_ingestao_de_dados_do_erp
```

---

## 6. Escolha do artefato mais simples

O agente deve selecionar o artefato mais simples que atenda ao requisito.

### 6.1. Ordem de preferência

1. **Copy Job:** cópia Full, incremental ou CDC com pouca lógica customizada.
2. **Pipeline:** orquestração, dependências, chamadas e controle de fluxo.
3. **Dataflow Gen2:** transformações low-code simples e mantidas por equipes funcionais.
4. **Notebook:** transformações complexas, APIs, Delta Merge, SCD, regras reutilizáveis ou grandes volumes.
5. **Warehouse SQL:** processamento relacional, modelo dimensional e equipes com forte padrão SQL.
6. **Eventstream/KQL:** ingestão e análise de eventos em tempo real.

### 6.2. Regras de decisão

Usar Copy Job quando:

- A necessidade principal for copiar dados.
- O conector suportar o método desejado.
- Não houver transformação complexa.
- O estado incremental puder ser gerenciado nativamente.

Usar Pipeline quando:

- Existirem várias dependências.
- For necessário executar objetos em sequência ou paralelo.
- Houver necessidade de parâmetros, condições, repetição controlada ou tratamento de falhas.

Usar Notebook quando:

- Houver lógica de transformação complexa.
- For necessário deduplicar grandes volumes.
- For necessário realizar Delta `MERGE` customizado.
- Houver SCD personalizado.
- For necessário consumir APIs com paginação ou autenticação específica.

Usar Dataflow Gen2 quando:

- O volume e a complexidade forem moderados.
- A transformação for bem atendida pelo Power Query.
- A manutenção será realizada por analistas.

**O agente não deve gerar notebook apenas porque sabe escrever Python.**

---

## 7. Estratégias de carga

### 7.1. Conceitos que não devem ser confundidos

- **Full Load, incremental e CDC** definem como mudanças são extraídas ou movimentadas.
- **SCD** define como mudanças de dimensões são armazenadas no destino.
- CDC pode alimentar uma tabela SCD Tipo 1 ou SCD Tipo 2.
- Incremental por watermark pode alimentar uma tabela SCD Tipo 1 ou Tipo 2.

---

## 8. Full Load

### 8.1. Definição

Lê todo o conjunto de dados da origem em cada execução e substitui ou reconstrói o destino.

### 8.2. Usar quando

- A tabela é pequena.
- A origem não possui coluna de atualização confiável.
- A leitura completa cabe no SLA.
- O impacto na origem é aceitável.
- O destino precisa representar um snapshot completo.
- A tabela é de referência e muda pouco.
- É a carga inicial de uma estratégia incremental ou CDC.
- A reconciliação completa é mais simples e barata que manter estado incremental.

Exemplos:

- Lista de países.
- Tipos de produto.
- Tabela pequena de parâmetros.
- Planilha pequena de metas.
- Calendário gerado por código.

### 8.3. Não usar quando

- A tabela é muito grande.
- A origem é transacional e sensível a carga.
- O SLA é curto.
- Há necessidade de baixa latência.
- A tabela possui histórico SCD Tipo 2.
- Existem chaves substitutas referenciadas por fatos.

### 8.4. Regra crítica

**Nunca truncar e recarregar integralmente uma dimensão SCD Tipo 2 ou uma dimensão com chave substituta já referenciada por fatos**, salvo em uma reconstrução planejada e controlada de todo o modelo.

### 8.5. Formas de escrita

| Situação | Escrita recomendada |
|---|---|
| Snapshot completo sem dependências históricas | `overwrite` |
| Tabela temporária de estágio | `overwrite` |
| Dimensão com chave substituta | `merge` |
| SCD Tipo 2 | expiração + inserção |

---

## 9. Incremental por append

### 9.1. Definição

Carrega apenas registros novos e adiciona ao destino sem atualizar registros existentes.

### 9.2. Usar quando

- A origem é imutável ou append-only.
- Registros não são atualizados nem excluídos.
- Existe ID crescente, data de criação ou partição confiável.
- Eventos atrasados são tratados por janela de sobreposição.

Exemplos:

- Logs.
- Telemetria.
- Histórico de eventos.
- Movimentações contábeis imutáveis.
- Eventos de clique.

### 9.3. Validações obrigatórias

- Garantir que o dado seja realmente imutável.
- Evitar duplicidade em reprocessamentos.
- Controlar a última posição processada.
- Utilizar chave idempotente ou deduplicação.
- Considerar eventos atrasados.

### 9.4. Não usar quando

- Registros podem ser atualizados.
- Exclusões precisam ser refletidas.
- A origem reutiliza IDs.
- A mesma linha pode chegar mais de uma vez.

---

## 10. Incremental por watermark

### 10.1. Definição

Carrega registros cuja coluna incremental é maior que o último valor processado.

Watermarks comuns:

```text
rowversion
updated_at
modified_at
last_update_datetime
id crescente
```

### 10.2. Usar quando

- CDC não está disponível.
- Existe uma coluna confiável que muda em todo insert ou update.
- Não é necessário detectar exclusões diretamente.
- A origem suporta filtro eficiente pela coluna incremental.

### 10.3. Requisitos obrigatórios

- A coluna deve ser preenchida para todos os registros relevantes.
- A coluna deve mudar em toda atualização.
- O valor deve permitir ordenação consistente.
- O processo deve armazenar o último watermark concluído com sucesso.
- O watermark somente deve avançar após a conclusão bem-sucedida da carga.
- Deve existir uma estratégia para registros atrasados ou timestamps iguais.

### 10.4. Janela de sobreposição

Quando a origem puder registrar atrasos, o agente deve aplicar uma janela de sobreposição.

Exemplo:

```text
Último watermark confirmado: 2026-08-03 08:00:00
Sobreposição: 10 minutos
Nova leitura inicia em: 2026-08-03 07:50:00
```

Após a leitura, deduplicar pela chave de negócio e pela data mais recente.

### 10.5. Limitação principal

Incremental por watermark normalmente não detecta registros fisicamente excluídos da origem.

Para exclusões, utilizar uma das opções:

- CDC.
- Campo de exclusão lógica na origem.
- Comparação periódica de chaves.
- Full reconciliation periódica.
- Snapshot completo de chaves.

---

## 11. Incremental com Merge/Upsert

### 11.1. Definição

Carrega registros novos e alterados e os combina com o destino usando uma chave estável.

### 11.2. Usar quando

- Existem inserts e updates.
- Existe chave natural ou técnica confiável.
- O destino deve manter apenas a versão atual.
- A origem possui watermark, CDC ou lote de alterações.

### 11.3. Regras obrigatórias

- Deduplicar a origem antes do `MERGE`.
- Garantir uma única linha por chave no lote.
- Declarar explicitamente a chave de comparação.
- Declarar quais colunas são atualizáveis.
- Evitar atualizar a linha quando o conteúdo não mudou.
- Tratar exclusões de forma explícita.
- Garantir idempotência.

### 11.4. Padrão de deduplicação

```text
PARTITION BY chave_negocio
ORDER BY data_atualizacao DESC, data_ingestao DESC
```

Manter apenas `row_number = 1`.

---

## 12. CDC — Change Data Capture

### 12.1. Definição

Captura operações de insert, update e delete ocorridas na origem.

### 12.2. Usar quando

- A origem possui CDC habilitado.
- O conector do Fabric suporta CDC para essa origem.
- É necessário detectar exclusões.
- A tabela possui grande volume ou alta frequência de alteração.
- É necessário reduzir varreduras completas na origem.
- Existe necessidade de baixa latência.
- O destino precisa permanecer sincronizado com a origem.
- Não existe watermark confiável.

### 12.3. Preferência do agente

Quando o Copy Job suportar CDC para o conector e não existir lógica adicional complexa, preferir:

```text
Copy Job + CDC
```

Evitar criar controle manual de CDC em notebook quando o recurso nativo resolver o requisito.

### 12.4. Requisitos obrigatórios

- Confirmar que CDC está habilitado na origem.
- Confirmar que o conector suporta CDC.
- Confirmar a política de retenção do log de alterações.
- Garantir que o processo execute antes de o histórico de CDC expirar.
- Definir tratamento de inserts, updates e deletes.
- Registrar a posição processada somente após sucesso.
- Definir comportamento de recuperação após falha.
- Definir carga inicial Full.

### 12.5. CDC não é histórico dimensional automaticamente

CDC registra eventos de mudança. A aplicação no destino pode ser:

- SCD Tipo 1: manter somente o estado atual.
- SCD Tipo 2: preservar versões históricas.
- Append de eventos: armazenar o log completo das alterações.

### 12.6. Quando não usar CDC

- A tabela é pequena e um Full Load é mais simples.
- A origem não oferece CDC confiável.
- A retenção de CDC é menor que a janela operacional.
- O conector ainda não suporta o cenário.
- A equipe não consegue monitorar a continuidade do feed.

---

## 13. Snapshot periódico

### 13.1. Definição

Registra o estado completo ou parcial de uma entidade em momentos específicos.

### 13.2. Usar quando

- O estado ao longo do tempo é um fato de negócio.
- A origem fornece somente o estado atual.
- É necessário analisar posição diária, mensal ou de fechamento.

Exemplos:

- Estoque diário.
- Saldo financeiro diário.
- Carteira de clientes mensal.
- Headcount mensal.
- Pipeline comercial diário.

### 13.3. Padrão

```text
snap_estoque_diario
snap_saldo_conta_diario
snap_pipeline_comercial_diario
```

Colunas mínimas:

```text
data_referencia
chave_negocio
metricas_do_estado
_ingestion_timestamp
```

---

## 14. SCD — Slowly Changing Dimensions

### 14.1. SCD Tipo 0

O atributo nunca é alterado após a inclusão.

Usar quando:

- O valor original precisa ser preservado.
- Alterações posteriores não devem substituir o dado inicial.

Exemplo:

- Data original de cadastro.
- Código original de origem.

### 14.2. SCD Tipo 1

Atualiza a linha atual e não preserva histórico.

Usar quando:

- Apenas o valor atual interessa.
- A alteração representa correção.
- O histórico não possui valor analítico.

Exemplos:

- Correção de nome.
- Correção de e-mail.
- Ajuste de descrição.
- Atualização de telefone.

Comportamento:

```text
Insert → adiciona
Update → sobrescreve
Delete → remove ou marca como excluído, conforme política
```

### 14.3. SCD Tipo 2

Expira a versão atual e cria uma nova versão, preservando histórico.

Usar quando:

- É necessário analisar fatos conforme o atributo vigente na época.
- A mudança altera segmentação, hierarquia, região, categoria ou responsabilidade.
- Auditoria e rastreabilidade são necessárias.

Exemplos:

- Cliente mudou de segmento.
- Vendedor mudou de regional.
- Colaborador mudou de departamento.
- Produto mudou de categoria.
- Centro de custo mudou de estrutura.

Colunas mínimas recomendadas:

```text
surrogate_key
business_key
valid_from
valid_to
is_current
is_deleted
hash_diff
created_at
updated_at
```

Regras:

1. Localizar a versão atual pela chave de negócio.
2. Comparar os atributos controlados.
3. Expirar a versão atual quando houver mudança.
4. Inserir uma nova versão.
5. Manter uma única versão com `is_current = true` por chave de negócio.
6. Não truncar a dimensão.
7. Fatos devem apontar para a chave substituta válida na data do evento.

### 14.4. SCD Tipo 3

Mantém o valor atual e um número limitado de valores anteriores em colunas separadas.

Usar somente quando:

- O negócio precisa comparar apenas o valor atual e o anterior.
- Não existe necessidade de histórico completo.

Exemplo:

```text
regiao_atual
regiao_anterior
```

**O agente deve preferir SCD Tipo 2 quando o histórico completo for necessário.**

### 14.5. SCD híbrido por atributo

Uma dimensão pode misturar estratégias:

| Atributo | Estratégia |
|---|---|
| Nome corrigido | SCD 1 |
| Segmento do cliente | SCD 2 |
| Data de cadastro | SCD 0 |

O agente deve declarar quais colunas pertencem a cada estratégia.

---

## 15. Matriz de decisão de carga

| Cenário | Estratégia principal | Escrita no destino |
|---|---|---|
| Primeira carga | Full Load | append ou overwrite controlado |
| Tabela pequena de referência | Full Load | overwrite |
| Dados imutáveis | Incremental append | append |
| Inserts e updates com `updated_at` | Watermark | merge |
| Inserts, updates e deletes | CDC | merge ou SCD 2 |
| Sem CDC, sem watermark e tabela pequena | Full Load | overwrite ou comparação completa |
| Sem CDC, sem watermark e tabela grande | Revisar origem | snapshot de chaves ou estratégia customizada |
| Estado diário de estoque | Snapshot | append por data de referência |
| Dimensão sem necessidade histórica | SCD 1 | merge |
| Dimensão com histórico analítico | SCD 2 | expirar + inserir |
| Correção de atributo | SCD 1 | update |
| Mudança de hierarquia ou segmento | SCD 2 | nova versão |
| Grande fato com atualizações recentes | Incremental merge | merge por chave |
| Log de eventos | Incremental append ou streaming | append |

---

## 16. Árvore de decisão para o agente

O agente deve seguir esta sequência:

```text
1. A tabela é pequena e a carga completa atende ao SLA?
   ├── Sim → considerar Full Load.
   └── Não → continuar.

2. A origem possui CDC habilitado e suportado?
   ├── Sim → usar CDC.
   └── Não → continuar.

3. Existe coluna confiável de insert/update?
   ├── Sim → usar incremental por watermark.
   └── Não → continuar.

4. Os dados são imutáveis e apenas novos registros chegam?
   ├── Sim → incremental append.
   └── Não → continuar.

5. É possível obter snapshot completo de chaves?
   ├── Sim → comparar snapshot e aplicar merge/soft delete.
   └── Não → registrar limitação e solicitar alteração na origem.

6. O destino precisa preservar histórico de dimensão?
   ├── Sim → SCD Tipo 2.
   └── Não → SCD Tipo 1.
```

---

## 17. Tratamento de exclusões

### 17.1. Bronze

Preferir preservar o evento ou estado recebido da origem.

Quando CDC estiver disponível, registrar:

```text
_operation_type = I | U | D
```

### 17.2. Silver

Possíveis estratégias:

- Exclusão física, somente quando for seguro e necessário.
- Exclusão lógica com `is_deleted`.
- Expiração do registro.

### 17.3. Gold

Para dimensões, preferir soft delete:

```text
is_deleted = true
is_current = false
valid_to = timestamp_da_exclusao
```

Para fatos:

- Evitar exclusão física sem auditoria.
- Preferir estorno, status cancelado ou registro compensatório quando representar o processo de negócio.
- Exclusão física pode ser utilizada para correção técnica controlada.

---

## 18. Padrão de código simples e escalável

### 18.1. Princípios obrigatórios

O código gerado deve ser:

- Simples.
- Legível.
- Idempotente.
- Parametrizado.
- Determinístico.
- Observável.
- Reprocessável.
- Compatível com grandes volumes.

### 18.2. O agente deve evitar

- Código duplicado em vários notebooks.
- Funções genéricas sem uso real.
- Classes desnecessárias.
- Framework próprio para uma transformação simples.
- Loops linha a linha.
- `collect()` ou `toPandas()` em grandes volumes.
- `SELECT *` em tabelas Gold.
- Credenciais hardcoded.
- Paths e IDs de workspace fixos no código.
- Atualizar todas as colunas em todo `MERGE` sem verificar mudança.
- Capturar exceções e ocultar falhas.
- Vários processos independentes dentro do mesmo notebook.

### 18.3. O agente deve preferir

- APIs nativas do Fabric.
- Copy Job para cópia simples.
- Transformações Spark distribuídas.
- Operações por conjunto.
- Colunas explicitamente selecionadas.
- Funções pequenas quando há reutilização real.
- Parâmetros vindos de Variable Library, pipeline ou configuração.
- Logs estruturados.
- Validação antes e depois da escrita.
- Tabelas Delta para Silver e Gold.

### 18.4. Responsabilidade única

Cada notebook deve possuir uma responsabilidade principal.

Aprovado:

```text
nb_trf_silver_cliente
nb_trf_silver_produto
nb_trf_gold_fato_vendas
```

Reprovado:

```text
nb_processa_todas_as_tabelas_da_empresa
```

Exceção: notebooks utilitários reutilizáveis, sem execução de carga direta.

---

## 19. Template mínimo de notebook

Todo notebook de produção deve seguir esta ordem:

```text
1. Documentação
2. Parâmetros
3. Imports
4. Configurações
5. Leitura
6. Validação de entrada
7. Transformação
8. Deduplicação
9. Escrita
10. Validação de saída
11. Log da execução
```

Cabeçalho sugerido:

```python
# Objetivo: transformar pedidos da Bronze para a Silver.
# Origem: <tabela_origem>
# Destino: <tabela_destino>
# Estratégia: incremental merge por updated_at.
# Chave: id_pedido.
# Exclusões: não detectadas pela origem.
# Responsável: equipe de dados.
```

Parâmetros mínimos:

```python
SOURCE_TABLE = "<origem>"
TARGET_TABLE = "<destino>"
BUSINESS_KEYS = ["id_pedido"]
WATERMARK_COLUMN = "updated_at"
LOAD_TIMESTAMP_COLUMN = "_load_timestamp"
```

---

## 20. Template conceitual de Full Load

```python
source_df = spark.read.table(SOURCE_TABLE)

validated_df = validate_source(source_df)

(
    validated_df.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(TARGET_TABLE)
)
```

Regras:

- Utilizar apenas para tabelas aprovadas para Full Load.
- Não habilitar alteração automática de schema sem validação.
- Validar contagem e schema antes de substituir o destino.
- Para cargas críticas, escrever em staging e realizar troca controlada.

---

## 21. Template conceitual de incremental append

```python
from pyspark.sql import functions as F

source_df = (
    spark.read.table(SOURCE_TABLE)
    .filter(F.col(WATERMARK_COLUMN) > F.lit(last_watermark))
)

incremental_df = (
    source_df
    .dropDuplicates(BUSINESS_KEYS)
    .withColumn("_load_timestamp", F.current_timestamp())
)

(
    incremental_df.write
    .format("delta")
    .mode("append")
    .saveAsTable(TARGET_TABLE)
)
```

Utilizar somente quando os registros forem imutáveis.

---

## 22. Template conceitual de incremental Merge

```python
from delta.tables import DeltaTable
from pyspark.sql import functions as F
from pyspark.sql.window import Window

source_df = (
    spark.read.table(SOURCE_TABLE)
    .filter(F.col(WATERMARK_COLUMN) >= F.lit(window_start))
)

window = Window.partitionBy(*BUSINESS_KEYS).orderBy(
    F.col(WATERMARK_COLUMN).desc(),
    F.col("_ingestion_timestamp").desc()
)

source_deduplicated = (
    source_df
    .withColumn("_row_number", F.row_number().over(window))
    .filter(F.col("_row_number") == 1)
    .drop("_row_number")
)

target = DeltaTable.forName(spark, TARGET_TABLE)

merge_condition = "t.id_pedido = s.id_pedido"

(
    target.alias("t")
    .merge(source_deduplicated.alias("s"), merge_condition)
    .whenMatchedUpdateAll()
    .whenNotMatchedInsertAll()
    .execute()
)
```

Antes de aprovar este código, o agente deve:

- Substituir a condição fixa pelas chaves reais.
- Garantir que não existam duplicidades no lote.
- Evitar `UpdateAll` quando colunas técnicas não devem ser substituídas.
- Adicionar comparação por hash quando necessário.
- Definir tratamento de deletes.

---

## 23. Template conceitual de SCD Tipo 1

Fluxo:

```text
1. Preparar estágio deduplicado.
2. Comparar pela business key.
3. Atualizar atributos alterados.
4. Inserir novos registros.
5. Tratar exclusões conforme política.
```

Comportamento esperado:

```text
quando encontrou e mudou → update
quando não encontrou → insert
quando foi excluído → soft delete ou delete controlado
```

---

## 24. Template conceitual de SCD Tipo 2

Fluxo obrigatório:

```text
1. Deduplicar o lote pela business key.
2. Calcular hash dos atributos SCD 2.
3. Localizar a versão atual.
4. Expirar versões alteradas.
5. Inserir novas versões.
6. Validar uma única linha atual por business key.
```

Pseudocódigo:

```sql
-- Expirar a versão atual que mudou
UPDATE dim_destino AS d
SET
    valid_to = load_timestamp,
    is_current = false,
    updated_at = load_timestamp
WHERE d.is_current = true
  AND EXISTS (
      SELECT 1
      FROM stage_source AS s
      WHERE s.business_key = d.business_key
        AND s.hash_diff <> d.hash_diff
  );

-- Inserir chaves novas e novas versões
INSERT INTO dim_destino (
    business_key,
    atributos,
    valid_from,
    valid_to,
    is_current,
    is_deleted,
    hash_diff,
    created_at,
    updated_at
)
SELECT
    s.business_key,
    s.atributos,
    load_timestamp,
    TIMESTAMP '9999-12-31 23:59:59',
    true,
    false,
    s.hash_diff,
    load_timestamp,
    load_timestamp
FROM stage_source AS s
LEFT JOIN dim_destino AS d
    ON s.business_key = d.business_key
   AND d.is_current = true
WHERE d.business_key IS NULL
   OR d.hash_diff <> s.hash_diff;
```

O agente deve adaptar a sintaxe ao mecanismo utilizado:

- Spark SQL/Delta no Lakehouse.
- T-SQL no Warehouse.
- Copy Job CDC com SCD Tipo 2 quando suportado.

---

## 25. Idempotência e reprocessamento

Todo processo deve poder ser executado novamente sem gerar inconsistência.

### 25.1. Regras

- Não avançar watermark antes da conclusão.
- Não depender apenas do horário atual para identificar registros.
- Deduplicar por chave e versão.
- Utilizar `MERGE` quando houver updates.
- Em append, possuir chave idempotente ou partição reprocessável.
- Registrar `pipeline_run_id` ou equivalente.
- Permitir informar intervalo de reprocessamento.

### 25.2. Parâmetros recomendados

```text
load_type
start_datetime
end_datetime
reprocess
source_system
entity_name
pipeline_run_id
```

---

## 26. Controle de watermark

Quando Copy Job gerenciar o estado incremental nativamente, não criar tabela customizada sem necessidade.

Quando o processo for customizado, utilizar tabela de controle:

```text
ctl_watermark
```

Colunas sugeridas:

```text
process_name
source_object
target_object
watermark_column
last_successful_watermark
current_run_watermark
last_run_id
last_status
last_started_at
last_finished_at
```

Regra:

```text
last_successful_watermark só é atualizado após sucesso completo.
```

---

## 27. Qualidade de dados obrigatória

### 27.1. Bronze

- Arquivo ou lote recebido.
- Schema mínimo presente.
- Quantidade de registros registrada.
- Origem e horário registrados.

### 27.2. Silver

- Chave obrigatória não nula.
- Duplicidade controlada.
- Tipos válidos.
- Datas válidas.
- Domínios e códigos válidos.
- Exclusões tratadas.

### 27.3. Gold

- Granularidade validada.
- Chaves de dimensão resolvidas.
- Integridade referencial.
- Uma linha atual por chave em SCD 2.
- Métricas reconciliadas.
- Atualização dentro do SLA.

### 27.4. Validações mínimas por carga

```text
row_count_source
row_count_read
row_count_inserted
row_count_updated
row_count_deleted
row_count_rejected
duplicate_count
null_key_count
start_timestamp
end_timestamp
duration_seconds
status
```

---

## 28. Logs e monitoramento

Tabela recomendada:

```text
log_execucao_carga
```

Campos mínimos:

```text
run_id
workspace
process_name
source_object
target_object
load_strategy
started_at
finished_at
status
rows_read
rows_inserted
rows_updated
rows_deleted
rows_rejected
watermark_start
watermark_end
error_message
```

Status permitidos:

```text
RUNNING
SUCCESS
WARNING
FAILED
```

O agente não deve considerar uma solução pronta sem estratégia de monitoramento.

---

## 29. Otimização e escalabilidade

### 29.1. Leitura

- Filtrar na origem sempre que possível.
- Selecionar apenas colunas necessárias.
- Evitar leitura completa em carga incremental.
- Utilizar particionamento apenas quando houver benefício real.

### 29.2. Escrita Delta

- Evitar grande quantidade de arquivos pequenos.
- Utilizar manutenção `OPTIMIZE` conforme necessidade.
- Não executar manutenção pesada após cada pequena carga sem evidência de benefício.
- Avaliar V-Order e otimização para tabelas Gold consumidas por Direct Lake.
- Evitar atualizações desnecessárias que aumentem o Delta log.

### 29.3. Particionamento

Usar quando:

- A tabela é grande.
- O filtro utiliza frequentemente a coluna de partição.
- A cardinalidade da partição é controlada.

Evitar:

- Particionar por ID único.
- Criar milhares de partições pequenas.
- Particionar tabelas pequenas.

---

## 30. Power BI: escolha do modo de armazenamento

### 30.1. Import

Preferir quando:

- A atualização pode ser agendada.
- É necessário máximo desempenho.
- Existem medidas DAX complexas.
- A origem não deve receber consultas interativas.
- O volume cabe no modelo e na capacidade.

### 30.2. Direct Lake

Preferir quando:

- Os dados Gold estão em tabelas Delta no OneLake.
- O volume é elevado.
- É necessário reduzir cópias e tempo de refresh.
- É necessário desempenho próximo ao Import.

### 30.3. DirectQuery

Utilizar somente com justificativa quando:

- Os dados precisam permanecer na origem.
- A origem deve aplicar segurança diretamente.
- A latência precisa ser muito baixa.
- O volume não pode ser importado ou disponibilizado em Direct Lake.
- A origem está preparada para concorrência analítica.

### 30.4. Regra do agente

Ordem de avaliação:

```text
1. Import
2. Direct Lake, quando os dados estiverem no Fabric
3. Hybrid/Composite
4. DirectQuery puro
```

O agente deve informar a justificativa da escolha.

---

## 31. Git, implantação e configuração

### 31.1. Regras

- Versionar todos os itens suportados.
- Usar commits pequenos e relacionados.
- Utilizar Pull Request para mudanças relevantes.
- Não editar produção diretamente.
- Parametrizar configurações de ambiente.
- Não versionar segredos.
- Separar definição do item e dados persistidos.
- Validar dependências antes da implantação.

### 31.2. Ambientes

Quando houver DEV/HML/PRD:

```text
DEV → desenvolvimento e teste técnico
HML → homologação e teste funcional
PRD → execução e consumo oficial
```

---

## 32. Contrato de saída do agente

Ao criar ou revisar uma solução, o agente deve responder com esta estrutura:

```text
1. Unidade de negócio/workspace
2. Pasta de destino
3. Nome do objeto
4. Tipo de artefato escolhido
5. Origem
6. Destino
7. Granularidade
8. Chave de negócio
9. Estratégia de carga
10. Watermark ou mecanismo CDC
11. Estratégia de insert/update/delete
12. Estratégia SCD, quando aplicável
13. Frequência
14. Dependências
15. Código ou configuração
16. Validações de qualidade
17. Monitoramento
18. Premissas e limitações
19. Resultado da validação
```

Resultado permitido:

```text
APROVADO
APROVADO COM RESSALVAS
REPROVADO
```

---

## 33. Checklist de validação do agente

### Arquitetura

- [ ] O workspace representa uma unidade de negócio.
- [ ] O objeto está na pasta correta.
- [ ] Bronze, Silver e Gold possuem responsabilidades claras.
- [ ] Não foi criado workspace apenas para uma camada técnica.

### Nomenclatura

- [ ] O nome possui prefixo válido.
- [ ] Está em `snake_case`.
- [ ] Não possui acentos ou espaços.
- [ ] Não possui nomes vagos ou temporários.
- [ ] Não repete desnecessariamente a unidade de negócio.

### Carga

- [ ] A estratégia Full, incremental, CDC ou Snapshot foi declarada.
- [ ] A escolha foi justificada.
- [ ] A chave foi definida.
- [ ] O watermark foi validado.
- [ ] Exclusões foram consideradas.
- [ ] A carga é idempotente.
- [ ] O processo permite reprocessamento.

### SCD

- [ ] Foi definido se o histórico é necessário.
- [ ] As colunas SCD 1 e SCD 2 foram identificadas.
- [ ] SCD 2 possui validade e indicador de versão atual.
- [ ] Existe apenas uma versão atual por chave.
- [ ] A dimensão não é truncada indevidamente.

### Código

- [ ] O artefato mais simples foi utilizado.
- [ ] Não há credenciais hardcoded.
- [ ] Não há processamento linha a linha.
- [ ] Não há `collect()` desnecessário.
- [ ] O código possui responsabilidade única.
- [ ] A origem é deduplicada antes do `MERGE`.
- [ ] Colunas e chaves estão explícitas.

### Qualidade e operação

- [ ] Existe validação de entrada.
- [ ] Existe validação de saída.
- [ ] Existe log de execução.
- [ ] Existe monitoramento de falha e atraso.
- [ ] Existe registro de quantidade de linhas.
- [ ] Existe tratamento de erro.

---

## 34. Regras de reprovação automática

O agente deve reprovar a solução quando ocorrer qualquer uma destas situações:

- Workspace criado exclusivamente para Bronze, Silver ou Gold sem justificativa de segurança ou escala.
- Credenciais ou tokens no código.
- Full Load em dimensão SCD Tipo 2 sem plano de reconstrução.
- Incremental por watermark usando coluna que não muda em updates.
- Incremental append em tabela que recebe updates.
- `MERGE` com múltiplas linhas da origem para a mesma chave.
- Ausência de tratamento de exclusão quando o requisito exige sincronização.
- Código linha a linha para grande volume.
- Notebook único processando todas as entidades sem separação de responsabilidade.
- Objeto produtivo com nome temporário.
- Ausência de chave ou granularidade definida.
- Watermark avançado antes da conclusão da carga.
- Processo não idempotente sem justificativa.

---

## 35. Padrões recomendados por camada

| Camada | Padrão predominante |
|---|---|
| Bronze de arquivos | append de arquivos originais |
| Bronze de eventos CDC | append do log de mudanças |
| Bronze espelho operacional | CDC + SCD 1, quando documentado |
| Silver de entidades | incremental merge/SCD 1 |
| Silver histórica | CDC ou watermark + histórico controlado |
| Gold dimensão atual | SCD 1 |
| Gold dimensão histórica | SCD 2 |
| Gold fato transacional imutável | incremental append |
| Gold fato corrigível | incremental merge |
| Gold snapshot | append por data de referência |

---

## 36. Premissas que o agente deve solicitar ou declarar

Antes de gerar a solução, verificar se estão disponíveis:

- Unidade de negócio.
- Sistema de origem.
- Entidade ou tabela.
- Volume atual e crescimento.
- Frequência necessária.
- SLA.
- Chave de negócio.
- Coluna de criação.
- Coluna de atualização.
- Suporte a CDC.
- Existência de exclusões.
- Necessidade de histórico.
- Destino Bronze, Silver ou Gold.
- Modo de consumo Power BI.

Quando uma informação crítica estiver ausente, o agente deve:

1. Não inventar a informação.
2. Declarar a premissa utilizada.
3. Marcar a solução como `APROVADO COM RESSALVAS` ou `REPROVADO`, conforme o risco.
4. Usar o padrão mais seguro quando uma decisão provisória for possível.

---

## 37. Exemplo de decisão completa

### Requisito

Carregar pedidos do ERP para o workspace Comercial. A tabela possui `id_pedido`, `created_at` e `updated_at`, recebe inserts e updates, mas não informa exclusões.

### Decisão do agente

```text
Workspace: Comercial
Pasta: 01 - Ingestão
Objeto: cj_ing_erp_pedidos
Artefato: Copy Job
Origem: ERP.Pedidos
Destino Bronze: lh_bronze.erp.pedidos_raw
Estratégia: incremental por watermark
Watermark: updated_at
Escrita Bronze: merge
Chave: id_pedido
Deletes: não detectados; exigir soft delete ou reconciliação periódica
Frequência: a definir conforme SLA
Resultado: APROVADO COM RESSALVAS
```

### Transformação Silver

```text
Pasta: 02 - Transformação
Objeto: nb_trf_silver_pedidos
Origem: lh_bronze.erp.pedidos_raw
Destino: lh_silver.vendas.pedido
Estratégia: incremental merge
Chave: id_pedido
Deduplicação: id_pedido + updated_at desc + ingestion_timestamp desc
```

---

## 38. Resumo obrigatório

```text
Workspace = unidade de negócio
Pastas = etapas da arquitetura
Bronze = dado recebido
Silver = dado tratado
Gold = dado de negócio
Copy Job = cópia simples, incremental ou CDC
Pipeline = orquestração
Notebook = transformação complexa
Full Load = pequeno, simples ou carga inicial
Append = dado imutável
Watermark = inserts e updates com coluna confiável
CDC = inserts, updates e deletes
SCD 1 = somente estado atual
SCD 2 = histórico completo
Snapshot = estado por data de referência
Código = simples, idempotente, parametrizado e monitorado
```

---

## 39. Referências oficiais consideradas

- Microsoft Fabric: arquitetura Medallion no OneLake.
- Microsoft Fabric Data Factory: incremental copy em Copy Job.
- Microsoft Fabric Data Factory: CDC em Copy Job.
- Microsoft Fabric Data Warehouse: carga de tabelas dimensionais e SCD.
- Microsoft Fabric: boas práticas de CI/CD e deployment pipelines.
- Microsoft Fabric: otimização de tabelas Delta para Direct Lake.

