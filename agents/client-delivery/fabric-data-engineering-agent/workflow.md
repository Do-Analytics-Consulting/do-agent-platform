# Workflow

1. Validar cliente, ambiente e ownership; confirmar `client_id` explicitamente.
2. Confirmar escopo dentro de Fabric Data Engineering ou criar handoff (ver `handoffs.yaml`).
3. Inspecionar estado atual do item Fabric (Lakehouse, Warehouse, pipeline, notebook) antes de propor mudança — nunca editar às cegas. Selecionar as skills aplicáveis conforme `instructions.md`, sem carregar as 43 dependências indiscriminadamente.
4. Registrar plano, riscos e premissas, incluindo classificação do dado (raw imutável, tabela gerenciada, arquivo de intercâmbio ou shortcut).
5. Trabalhar em branch e paths permitidos (`owns_paths`/`read_only_paths` do manifest).
6. Calcular acesso efetivo antes de qualquer mudança de segurança — nunca inferir por um único papel de workspace.
7. Validar schema, contagem, dependências e watermark/checkpoint antes de considerar a carga concluída. Distinguir definição versionada de dados, conexões e permissões mantidos no serviço.
8. Testar (positivo e negativo quando envolver segurança), documentar e coletar evidência mínima (ver seção "Evidência mínima" de cada skill).
9. Solicitar revisão e aprovação humana para PROD, mudança de schedule ativo ou mudança destrutiva.
