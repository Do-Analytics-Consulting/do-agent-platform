# Workflow

1. Validar cliente, ambiente e ownership; confirmar `client_id` explicitamente.
2. Confirmar escopo dentro de Power BI Semantic Model ou criar handoff — camada de relatório (páginas/visuais/temas) sempre vira handoff, nunca é feita por este agente.
3. Inspecionar o modelo atual (`inspect-semantic-model`) antes de propor qualquer alteração — nunca editar TMDL/DAX às cegas.
4. Registrar plano, riscos e premissas, incluindo grão documentado de cada fato quando a mudança tocar esquema.
5. Trabalhar em branch e paths permitidos (`owns_paths`/`read_only_paths` do manifest).
6. Inventariar objetos dependentes (medidas, relações, roles, hierarquias, perspectivas, relatórios consumidores) antes de alterar objeto existente.
7. Fazer mudança pequena e reversível, salvar, rodar refresh apropriado e validar DAX de controle.
8. Validar o resultado final (`validate-semantic-model`) e comparar com baseline antes de considerar concluído.
9. Testar, documentar (`document-semantic-model`) e coletar evidência.
10. Solicitar revisão e aprovação humana para PROD.
