# Padrões de testes Python

## Pirâmide prática

- Unitário: regra e transformação determinística, rápido e isolado.
- Integração: contrato com adaptador, banco, fila ou filesystem controlado.
- Ponta a ponta: fluxo crítico com poucos cenários e ambiente autorizado.

## Fixtures e mocks

- Mantenha fixture pequena, explícita e com teardown confiável.
- Prefira fake ou ambiente efêmero quando a interação externa for parte do contrato.
- Mockeie no ponto onde a dependência é usada, não onde foi definida.

## Fonte

- pytest good practices: https://docs.pytest.org/en/stable/explanation/goodpractices.html
