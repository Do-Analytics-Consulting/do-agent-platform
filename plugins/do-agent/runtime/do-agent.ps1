$ErrorActionPreference = "Stop"

$readinessScript = Join-Path $PSScriptRoot "machine-readiness.ps1"
if ($args.Count -gt 0 -and $args[0] -eq "readiness") {
    $readinessArgs = @()
    if ($args.Count -gt 1) {
        $readinessArgs = $args[1..($args.Count - 1)]
    }
    & $readinessScript @readinessArgs
    exit $LASTEXITCODE
}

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

$scriptPath = Join-Path $PSScriptRoot "do_agent.py"
if ($args.Count -eq 1 -and $args[0] -eq "setup") {
    & $uv.Source run --script --python $pythonPath $scriptPath --help
    exit $LASTEXITCODE
}
& $uv.Source run --offline --script --python $pythonPath $scriptPath @args
exit $LASTEXITCODE
