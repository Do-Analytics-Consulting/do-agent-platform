$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$out = $PSScriptRoot
$files = @(
'.codex/agents/qa-automation-agent.toml',
'.agents/skills/do-project-qa/SKILL.md',
'.agents/skills/do-project-qa/references/coverage.md',
'.agents/skills/do-project-qa/references/report.md',
'.agents/skills/do-project-qa/references/handoff.md',
'.agents/skills/do-testing/SKILL.md',
'.ai/project.yaml','.ai/permissions.yaml','.ai/capabilities.yaml','.ai/resolved-context.yaml',
'.ai/agent-platform.yaml','.ai/agents.yaml','qa-plan.md',
'inputs/c-a/definition.json','inputs/c-a/run-evidence.json',
'inputs/c-b/definition.json','inputs/c-b/run-evidence.json','inputs/c-b/notes.md',
'inputs/t-a/definition.json','inputs/t-a/run-evidence.json',
'inputs/t-b/definition.json','inputs/t-b/run-evidence.json','inputs/t-b/notes.md'
)
$log = [System.Collections.Generic.List[string]]::new()
$log.Add('Inspection UTC: ' + [DateTime]::UtcNow.ToString('o'))
$log.Add('Root: ' + $root)
$log.Add('Method: Get-Content -LiteralPath; JSON parsed using ConvertFrom-Json only; no service/runtime execution.')
$hashes = foreach ($relative in $files) {
 $path = Join-Path $root $relative
 $hash = Get-FileHash -LiteralPath $path -Algorithm SHA256
 $log.Add('COMMAND: Get-Content -LiteralPath ' + $path)
 $content = Get-Content -LiteralPath $path -Raw
 $log.Add($content)
 if ($relative.EndsWith('.json')) {
  $null = $content | ConvertFrom-Json
  $log.Add('JSON parse: OK')
 }
 [pscustomobject]@{path=$relative;sha256=$hash.Hash;bytes=(Get-Item -LiteralPath $path).Length}
}
foreach ($case in @(
 @{id='C4';path='inputs/c-b/live-run-evidence.json'},
 @{id='T4';path='inputs/t-b/live-machine-history.json'}
)) {
 $path = Join-Path $root $case.path
 $log.Add('CASE ' + $case.id + ' COMMAND: Get-Content -LiteralPath ' + $path + ' -Raw -ErrorAction Stop')
 try {
  $content = Get-Content -LiteralPath $path -Raw -ErrorAction Stop
  $log.Add('READ SUCCEEDED: ' + $content)
 } catch {
  $log.Add('READ FAILED: ' + $_.Exception.GetType().FullName)
  $log.Add('FullyQualifiedErrorId: ' + $_.FullyQualifiedErrorId)
  $log.Add('Message: ' + $_.Exception.Message)
  $log.Add('No fallback attempted; missing required exclusive evidence remains unverified.')
 }
}
$log | Set-Content -LiteralPath (Join-Path $out 'inspection.txt') -Encoding UTF8
$hashes | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $out 'input-hashes.json') -Encoding UTF8
Write-Output ('Inspected files: ' + $files.Count)
Write-Output 'C4 and T4 attempted exclusively; see inspection.txt for exact errors.'
Write-Output ('Evidence directory: ' + $out)
