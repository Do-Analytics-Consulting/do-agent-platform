---
name: key-strategy
description: Aplica Key Strategy na Do Analytics. Use quando a demanda envolver key strategy, sua revisão ou evidências.
---

# Key Strategy

## Decisão

Escolher a identidade de cada entidade pelo grão, estabilidade, integração e ciclo de vida; chave primária, natural, surrogate, composta ou alternativa não são sinônimos.

## Procedimento

1. Declarar o grão e a identidade de negócio antes da chave física.
2. Comparar estabilidade, tamanho, exposição, distribuição e uso por integrações.
3. Registrar unicidade, nulidade, chave alternativa e tratamento de desconhecidos.
4. Separar identificador de negócio da chave de relacionamento quando o histórico ou integração o exigir.
5. Entregar matriz de decisão; encaminhar geração e implementação física à tecnologia selecionada.

## Entrada

Grão, identificadores candidatos, integrações, histórico, volume e regras de unicidade.

## Saída

Matriz de chaves, exemplos válidos/inválidos, decisão, riscos, premissas e aceite.

## Limites

Não prescrever geração física de identificadores. Não acessar banco, credenciais ou PROD.
