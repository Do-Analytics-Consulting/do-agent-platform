# Checklist de segurança Python

## Entradas e execução

- Valide tipo, formato, tamanho e semântica antes de usar a entrada.
- Use `subprocess.run([...], shell=False, check=True)` quando subprocesso for inevitável; valide caminhos e argumentos.
- Não use `pickle`, `marshal`, `eval` ou `exec` para dados/código não confiáveis.

## Segredos e dependências

- Leia segredo somente da fonte autorizada; não grave em código, fixture, exceção ou log.
- Atualize/avalie dependências em fluxo revisável; mudanças de lockfile devem ser deliberadas.

## Fonte

- Python security considerations: https://docs.python.org/3/library/security_warnings.html
