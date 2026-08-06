---
name: power-bi-architecture
description: Desenha topologia de workspace, ciclo de vida PBIP/Git/Deployment Pipelines, licenciamento e separação semantic-model/report. Use quando a demanda envolver estrutura de workspaces, pipeline de deploy ou decisão de capacidade/licença Power BI/Fabric.
---

# Power BI Architecture

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de desenhar a arquitetura.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Desenhar seguindo o modelo de workspaces/pipeline abaixo; validar contra os anti-padrões antes de entregar.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff (RLS/OLS de verdade → `validate-semantic-model`).
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Workspaces e papéis

- Menor privilégio: Admin > Member > Contributor > Viewer. Dono = Admin (máx. 2, nunca ponto único de falha); dev de relatório = Contributor; consumidor = Viewer. *Member* é raro, reservar pra co-dono delegado.
- **Sempre atribuir via grupo de segurança do Entra ID, nunca usuário individual.** Quando alguém sai, remove de 1 grupo, não de 40 workspaces.
- **Nunca usar "My Workspace" pra trabalho compartilhado** — não governado, fora de pipeline, fora de Git, morre com a conta.
- Separar workspace de semantic model do workspace de relatório em modelo corporativo (`FIN-Sales Model` vs `FIN-Sales Reports`) — relatório fino conecta ao modelo certificado.
- **Mínimo 3 workspaces por unidade de conteúdo**: `[Dev]`, `[Test]`, prod (sem sufixo) — 1:1 com estágio do deployment pipeline.

## Nomenclatura de workspace

Padrão: `{DOMÍNIO}-{Propósito} [{Estágio}]` — ex.: `FIN-Quarterly Financials [Dev]`, `SLS-Pipeline Analytics` (prod, sem sufixo). Evitar palavra "workspace"/"Power BI"/"Fabric"/nome da org — é ruído.

## PBIP + TMDL + Git

- **Trabalho novo é PBIP, não PBIX.** PBIX é blob binário; PBIP é pasta de texto (`.SemanticModel` em TMDL, `.Report` em PBIR) — diff limpo em PR.
- Commitar o `.gitignore` que o Desktop gera (exclui `cache.abf`, `localSettings.json`). UTF-8 sem BOM ao editar TMDL fora do Desktop.
- Conectar cada workspace a uma branch Git. Fluxo: feature branch → PR → merge main → sync workspace Dev → promove via Deployment Pipeline.
- **Nunca editar relatório/modelo direto no workspace Prod.** Edição nasce no Desktop contra repo PBIP, entra no Dev, sobe pelo pipeline.
- Rodar Tabular Editor Best Practice Analyzer como gate de CI no TMDL — pega descrição faltando, violação de chave escondida, DAX ineficiente antes de chegar em prod.

## Deployment pipelines

- Estágios fixos na criação (2-10, default Dev/Test/Prod). Pipeline Admin é papel separado do papel de workspace — precisa dos dois.
- **O que É copiado**: metadado, fonte de dados, parâmetro, visual/página, metadado do modelo, relação entre item, sensitivity label.
- **O que NÃO é copiado**: dado, URL, ID, permissão, config de workspace, **agendamento de refresh**, **credencial de fonte de dados**, **membro de role**. Cada estágio tem segredo e agenda próprios — reconfigurar no alvo após 1º deploy.
- Direct Lake **não faz autobind** — precisa adicionar regra de fonte de dados explícita apontando pro lakehouse alvo.

## Capacidade e licenciamento

Decidir licença e capacidade com base em requisitos de criação, colaboração, consumo e workloads. Em capacidade F menor que F64, consumidores de conteúdo Power BI precisam de Pro/PPU; em F64 ou maior, usuário Free com papel Viewer pode consumir. P-SKU existente não deve ser tratado como falha técnica automática: avaliar compromisso comercial, recursos necessários e plano de migração. Consultar preço e disponibilidade atuais antes de qualquer decisão.

## Anti-padrões — recusar

- Editar relatório/modelo direto no workspace Prod.
- "My Workspace" pra qualquer coisa compartilhada.
- PBIX commitado como fonte da verdade em vez de PBIP.
- 1 workspace servindo Dev + Test + Prod ao mesmo tempo.
- Semantic model e seus relatórios no mesmo workspace com a mesma lista de Contributor.
- String de conexão prod hardcoded; sem regra de deploy.
- Escolher SKU pela capacidade e licenciamento sem conferir a documentação comercial atual.

## Entrada

Objetivo, contexto do cliente, ambiente, escala esperada (nº workspace/modelo), artefatos autorizados, restrições e critérios de aceite.

## Saída

Topologia de workspace, mapeamento de estágio do pipeline, artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em arquitetura/topologia/pipeline. Não validar RLS/OLS de verdade (`validate-semantic-model`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — *Power BI Desktop projects (PBIP)*, *Fabric deployment pipelines process*, *Best practices for lifecycle management*, *Roles in workspaces in Fabric*, [Fabric licenses](https://learn.microsoft.com/fil-ph/fabric/enterprise/licenses), *Endorsement*, *Deploy PBIP using fabric-cicd*. darkanita/PBIP_Fabric_Reference_Guide (GitHub).
