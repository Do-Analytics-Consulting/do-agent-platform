$ErrorActionPreference = "Stop"

$uv = Get-Command uv -ErrorAction SilentlyContinue
if (-not $uv) {
    throw "do-agent requer uv disponível no PATH"
}

$pythonPath = $env:DO_AGENT_PYTHON
if (-not $pythonPath) {
    $codexPython = Join-Path $env:USERPROFILE ".cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
    if (Test-Path -LiteralPath $codexPython) {
        $pythonPath = $codexPython
    } else {
        $python = Get-Command python -ErrorAction SilentlyContinue
        if ($python) {
            $pythonPath = $python.Source
        }
    }
}

if (-not $pythonPath) {
    throw "do-agent não encontrou Python; defina DO_AGENT_PYTHON"
}

$env:UV_CACHE_DIR = Join-Path ([IO.Path]::GetTempPath()) "do-agent-uv-cache"
$scriptPath = Join-Path $PSScriptRoot "do_agent.py"
& $uv.Source run --no-project --python $pythonPath --with "PyYAML>=6.0,<7" --with "jsonschema>=4.23,<5" python $scriptPath @args
exit $LASTEXITCODE
