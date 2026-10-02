---
name: operational-reporting
description: Desenha dados de relatórios operacionais com frescor, consistência e isolamento de carga de escrita explícitos.
---

# Operational Reporting

## Decisão

Atender decisões do dia a dia com frescor e semântica verificáveis sem degradar o sistema transacional. Use para fila de pedidos, posição de estoque e acompanhamento operacional; exploração histórica ampla pertence ao workload analítico.

## Procedimento

1. Identificar usuário, ação tomada, filtros, detalhe necessário, volume, p95 e atraso máximo tolerado.
2. Definir significado de cada estado e métrica, janela temporal, fuso, atualização tardia e momento em que o dado está disponível.
3. Comparar consulta direta, projeção de leitura, réplica ou produto analítico por frescor, consistência, custo de escrita e falha observada; não presumir que réplica elimina todos os efeitos de carga.
4. Declarar como detectar atraso, divergência e lacunas entre fonte e leitura, com comportamento visível ao usuário quando o dado estiver velho.
5. Medir consulta e escrita sob carga representativa; encaminhar índices, réplica, CDC, BI visual e infraestrutura às especialidades responsáveis.

## Exemplo de decisão

Uma equipe acompanha pedidos pendentes a cada minuto. O painel precisa de estado atual e ligação para o pedido, não de anos de histórico. Se uma projeção assíncrona atende o atraso máximo de dois minutos, mostrar horário da última atualização e alertar quando o limite for excedido. Se o estado guia uma ação irreversível, revalidá-lo na fonte transacional antes da ação; um contador atrasado não é prova de disponibilidade atual.

## Entregável e aceite

Contrato de leitura com granularidade, frescor, p95, semântica das métricas, arquitetura escolhida e alternativa rejeitada. Aceitar quando atraso e divergência são observáveis, a ação crítica revalida o estado e a carga de relatório não viola o SLO de escrita.

## Limites e referências

Não construir visual ou configurar réplica/índice sem tecnologia e ambiente autorizados. Ver [Microsoft: OLTP](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-transaction-processing) para impacto de agregações na carga transacional e [Microsoft: OLAP](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-analytical-processing) para o recorte analítico.
