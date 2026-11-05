# Runbook — operação local do exemplo Flask

Exemplo sintético, não um serviço real. Segredos vêm do ambiente de quem executa, nunca do Git.
Os comandos abaixo só têm valor depois que `validation.md` registrar a execução real.

## Subir e recriar (Docker, loopback)

Em `evidence/flask-backend-agent/fixtures/web/`, com `SECRET_KEY` (32+ caracteres) e `DEMO_PASSWORD`
(12+ caracteres) definidos no shell:

```
docker compose build
docker compose run --rm web flask --app app init-db
docker compose up -d
curl http://127.0.0.1:8000/health
```

`init-db` aplica as migrações Alembic; nada migra sozinho na inicialização. Os dados ficam no volume
`reference-data`: `docker compose down` seguido de `up -d` preserva o banco, `down -v` o apaga.
Parar: `docker compose down`.

## Saúde, logs e correlação

- `GET /health` responde 200 `{"status": "ok"}` ou 503 `{"status": "unavailable"}` conforme o banco.
- Toda resposta traz `X-Request-ID`. Um valor do chamador só é aceito se casar com `[A-Za-z0-9._-]{8,64}`;
  caso contrário o servidor gera outro.
- O log de acesso registra método, caminho (sem query string), status e correlação. Cabeçalhos, cookies,
  corpos e senhas não são registrados. Erro interno registra só `internal_error correlation_id=...`.

## Quem alcança o serviço

O compose publica apenas em `127.0.0.1`. Isso não expõe o serviço a LAN, VPN ou internet.

- **LAN/VPN:** exigiria publicar em outra interface e decidir firewall e quem pode acessar. Decisão de
  infraestrutura, fora desta fixture.
- **Internet:** exige proxy reverso ou balanceador, nome, controle de acesso e monitoramento. Não fornecido.
- **HTTPS:** o Waitress serve HTTP. TLS termina num proxy confiável; só então faz sentido `APP_ENV=operational`,
  que ativa cookie `Secure`. Sem HTTPS, o login por cookie não deve sair do loopback.
- **Proxy:** cabeçalhos de encaminhamento só devem ser confiáveis vindos do proxy conhecido; a fixture não os
  interpreta. Limites de corpo do proxy precisam ser compatíveis com `MAX_CONTENT_LENGTH`.

Nenhuma rede real foi alterada por este exemplo.

## Limites

Sem backup automático, rotação de logs, escala, nem varredura de arquivos enviados. São decisões de Infra e
segurança por projeto.
