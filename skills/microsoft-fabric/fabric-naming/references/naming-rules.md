# Regras de nomenclatura Fabric

## Componentes

Usar somente componentes necessários: organização/cliente quando permitido, domínio, produto, finalidade, camada e ambiente. Ordem e separador devem ser consistentes por tipo de item. Não impor a mesma fórmula a workspace, tabela e coluna.

## Vocabulário

- Manter glossário de abreviações aprovadas.
- Preferir termos de negócio estáveis.
- Diferenciar fato, dimensão, staging, snapshot e referência quando isso muda uso.
- Usar Bronze/Silver/Gold apenas quando o projeto adotar Medallion.
- Não codificar owner pessoal ou tecnologia substituível no nome.

## Validação

Para cada tipo, confirmar caracteres, tamanho, unicidade, case sensitivity e efeito em paths/APIs/Git. Testar exemplos com acento, espaço, hífen, underscore e nome longo conforme a superfície realmente usada.

## Rename seguro

1. Inventariar referências e consumers.
2. Criar mapa e janela de compatibilidade.
3. Atualizar produtores antes dos consumidores apenas quando compatível; caso contrário, publicar em paralelo.
4. Validar execução, lineage e acesso.
5. Remover nome antigo após evidência e aprovação.

## Antipadrões

- `final`, `new`, `v2_final` sem lifecycle.
- Sigla não documentada.
- Ambiente repetido e divergente.
- GUID ou timestamp usado como nome de negócio.
- Nome que revela cliente/dado em ambiente compartilhado.
