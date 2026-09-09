# Autoria e operação de notebooks

## Estrutura recomendada

1. Metadados: propósito, owner, entradas, saídas e contrato.
2. Configuração: parâmetros validados e contexto de execução.
3. Leitura: projeção/filtro precoce e schema explícito quando necessário.
4. Transformação: funções pequenas, determinísticas e testáveis.
5. Qualidade: assertions, rejeições e reconciliação.
6. Escrita: modo, chave, partição e transação declarados.
7. Evidência: métricas, watermark e resumo sem dados sensíveis.

## Contexto e binding

Descobrir workspace, item, Lakehouse e identidade pelo contexto de execução autorizado. Diferenciar notebook associado a Lakehouse, acesso explícito a outro item e execução disparada por pipeline. Validar que o binding foi persistido ao promover; não supor que vínculo, conexão ou parâmetro migrou com o conteúdo.

## Idempotência

- Atribuir batch ID e watermark determinísticos.
- Evitar append cego em reexecução.
- Para MERGE, validar unicidade da chave na origem antes da escrita.
- Registrar commit concluído separadamente da leitura do próximo watermark.
- Em falha parcial, descobrir a versão/estado escrito antes de retomar.

## Performance

Começar por plano, tamanho de entrada, shuffle, skew, arquivos e concorrência. Evitar `collect`, `toPandas`, UDF Python desnecessária, cache sem reuso e repartition arbitrário. Dimensionar recurso depois de confirmar que o código e o layout não são a causa.

## Diagnóstico de job

1. Resolver notebook, job e janela corretos.
2. Obter estado e histórico recente antes de agir.
3. Classificar: código/dados, dependência, permissão, capacidade/fila, runtime/biblioteca ou infraestrutura.
4. Consultar mensagem estruturada e logs mínimos suficientes; não despejar logs com segredos.
5. Comparar com última execução saudável e mudanças de volume/configuração.
6. Recomendar correção e teste isolado; não executar remediação destrutiva silenciosamente.

Indícios comuns:

- **OOM:** pressão de driver/executor, `collect`, skew ou partição inadequada.
- **Shuffle excessivo:** join/agregação ampla, skew, repartition ou ausência de filtro.
- **Fila longa:** concorrência/capacidade; não é automaticamente código lento.
- **Biblioteca ausente:** environment/runtime divergente entre ambientes.
- **Permissão:** identidade de execução ou acesso ao item/dado, não apenas papel do usuário.

## Promoção

Versionar definição suportada, código e dependências. Manter parâmetros, conexões, schedules e segredos como configuração do ambiente. Executar smoke test com dados controlados e validar binding, saída e observabilidade no destino.
