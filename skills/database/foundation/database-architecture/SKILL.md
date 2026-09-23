---
name: database-architecture
description: Define fronteiras, responsabilidades e evidências de uma arquitetura de dados portável.
---

# Database Architecture

## Decisão

Definir as fronteiras entre dados operacionais, analíticos e integrações; o responsável deve justificar cada armazenamento pela carga, latência, retenção, consistência e consumidores esperados.

## Entradas

- domínio, entidades e eventos de negócio;
- consumidores, consultas críticas, volume, crescimento e SLA;
- classificação de dados, retenção, RPO/RTO e ambientes autorizados;

## Procedimento

1. Registrar contexto, fronteiras e donos de cada conjunto de dados.
2. Separar sistema de registro, réplicas de leitura, integração e consumo analítico somente quando a carga ou isolamento justificar.
3. Declarar consistência, atualização, retenção e recuperação por fronteira.
4. Listar decisões em aberto, especialmente volume e janela de manutenção.
5. Encaminhar decisão de workload, tecnologia, autorização, rede e execução à skill ou responsável adequado.

## Evidências e aceite

- diagrama de contexto e inventário de dados, fluxos e responsáveis;
- ADR com alternativas, decisão, premissas e risco residual;
- estimativa de volume e carga que suporte cada separação proposta;
- aceite quando não houver acesso, segredo, conexão ou mudança em PROD.

## Riscos e limites

- não duplicar dados ou introduzir sincronização sem dono e reconciliação;
- não presumir que um padrão de armazenamento é adequado a todas as cargas;
- regras de lock, backup, alta disponibilidade e particionamento pertencem à tecnologia e workload selecionados.
