# Testing Infrastructure

## Organização

- Testes Python ficam em `tests/test_*.py` e usam `tmp_path`/`monkeypatch` para
  isolar arquivos e ambiente.
- Testes PowerShell do preflight ficam em
  `plugins/do-agent/runtime/tests/MachineReadiness.Tests.ps1`.
- Avaliações declarativas ficam em cada agente e skill, nas categorias
  positive, negative, boundary, security e quality.

## Gates

| Nível | Comando |
| --- | --- |
| Focal | `pytest tests/test_do_agent_runtime.py -k <caso>` |
| Estrutural | `python scripts/validate_all.py` |
| Avaliações | `python scripts/run_evaluations.py` |
| Completo | `pytest`, `ruff check .`, `mypy`, `python scripts/scan_secrets.py` |
| CI | os gates acima, ownership e links em `.github/workflows/validate.yml` |

## Cobertura observada

| Camada | Tipo | Evidência |
| --- | --- | --- |
| Runtime Do Agent | unitário/integração por fixture | `tests/test_do_agent_runtime.py` |
| Contexto de cliente | unitário | `tests/test_client_preflight.py` |
| Catálogo e estrutura | validação | `scripts/validate_all.py` |
| Machine Readiness | Pester | `MachineReadiness.Tests.ps1` |
| Contratos de agentes/skills | corpus estrutural | `scripts/run_evaluations.py` |

Os testes são paralelizáveis quando executados pelo pytest porque usam
diretórios temporários; os testes que observam configuração global a substituem
por fixtures locais.

