# Evidências — QA transversal

## Design, 2026-10-22

Escopo desta etapa: especificação e design. Agente continua `planned`; nenhuma
implementação, ativação ou avaliação comportamental executada. Nenhum projeto
cliente ou serviço externo foi avaliado.

Pesquisa somente leitura cobriu manifestos, ownership, políticas, skills, perfis
CI, composição e procedimento de avaliação existentes. Conclusões e paths estão
no [design](design.md), rastreado à [spec](spec.md).

Revisão independente encontrou duas questões: contexto ausente não pode apagar
falha já comprovada; requisitos integrais devem acompanhar a PR. Ambas foram
corrigidas no design e na publicação da spec. Nenhuma correção foi feita pelo
revisor.

| Verificação local Windows | Resultado |
| --- | --- |
| `python scripts/validate_all.py` | Passou: 34 agentes, 261 skills, 11 MCPs; YAML, schemas, catálogo, dependências e estruturas válidos. |
| `python scripts/check_links.py` | Passou para Markdown rastreado, incluindo spec e design. |
| Padrões existentes de `scripts/scan_secrets.py`, limitados aos documentos alterados | Sem ocorrências de alta confiança. |
| `git diff --cached --check` | Passou para spec, design e changelog. |

Python executado via `.venv/Scripts/python.exe`. O sandbox bloqueou inicialmente
a inicialização do Python; os checks foram repetidos com execução autorizada.
Esses resultados são gates documentais/estruturais e não comprovam comportamento.
Suíte de runtime e UAT não executadas: não houve mudança de código ou instruções
do agente. Gates da futura implementação e piloto continuam pendentes.

Cobertura QA por domínio: todas as frentes planejadas. Fixtures propostas:
Python + Fabric estático e projeto composto; projeto piloto DEV por escolher.
Risco principal: confundir estrutura e evidência de CI com aceite funcional;
mitigação definida no contrato do parecer.
