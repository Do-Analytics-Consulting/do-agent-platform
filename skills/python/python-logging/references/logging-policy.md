# Política de logging Python

## Níveis

- `DEBUG`: diagnóstico local, desativado por padrão em produção.
- `INFO`: evento operacional esperado e relevante.
- `WARNING`: condição recuperável que requer atenção.
- `ERROR`: operação falhou; inclua correlação e causa segura.
- `CRITICAL`: serviço ou controle essencial indisponível.

## Checklist de evento

Registre identificação não sensível, operação, resultado, duração, tentativa e correlação. Aplique allowlist de campos; não aposte em mascaramento posterior para proteger segredo.

## Fonte

- Python Logging HOWTO: https://docs.python.org/3/howto/logging.html
