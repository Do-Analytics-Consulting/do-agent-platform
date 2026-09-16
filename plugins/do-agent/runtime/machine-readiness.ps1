[CmdletBinding()]
param(
    [ValidateSet("check", "install")]
    [string]$Mode = "check",
    [string[]]$Dependency,
    [string]$ApproveDependency
)

$ErrorActionPreference = "Stop"

# This list is deliberately small.  It is the only software this script can
# install and is kept here (rather than accepting package IDs as input) so the
# preflight never becomes a generic software installer.
$script:ReadinessCatalog = @(
    [pscustomobject]@{ Id = "python"; Command = "python"; MinimumVersion = [version]"3.12"; WingetId = "Python.Python.3.12"; Reason = "Executa o runtime do Do Agent" }
    [pscustomobject]@{ Id = "uv"; Command = "uv"; MinimumVersion = $null; WingetId = "Astral.uv"; Reason = "Prepara e executa dependencias Python isoladas" }
    [pscustomobject]@{ Id = "git"; Command = "git"; MinimumVersion = $null; WingetId = "Git.Git"; Reason = "Usado pelo MCP local do Databricks" }
    [pscustomobject]@{ Id = "nodejs"; Command = "node"; MinimumVersion = [version]"18.0"; WingetId = "OpenJS.NodeJS.LTS"; Reason = "Executa MCPs locais de Fabric e Power BI" }
    [pscustomobject]@{ Id = "npx"; Command = "npx"; MinimumVersion = $null; WingetId = $null; Reason = "Inicia pacotes MCP Node sem instalacao global" }
    [pscustomobject]@{ Id = "winget"; Command = "winget"; MinimumVersion = $null; WingetId = $null; Reason = "Canal Windows permitido para instalar runtimes-base" }
)

function Get-ReadinessCommand {
    param([Parameter(Mandatory)][string]$Name)

    if ($Name -eq "python") {
        if ($env:DO_AGENT_PYTHON) {
            return [pscustomobject]@{ Source = $env:DO_AGENT_PYTHON }
        }
        if ($env:USERPROFILE) {
            $codexPython = Join-Path $env:USERPROFILE ".cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
            if (Test-Path -LiteralPath $codexPython -PathType Leaf) {
                return [pscustomobject]@{ Source = $codexPython }
            }
        }
    }

    Get-Command $Name -ErrorAction SilentlyContinue | Select-Object -First 1
}

function Get-ReadinessVersion {
    param([Parameter(Mandatory)][object]$Command)

    try {
        $raw = & $Command.Source --version 2>&1
        if ($LASTEXITCODE -ne 0 -or -not $raw) {
            return $null
        }

        $match = [regex]::Match(($raw -join " "), "(?<!\d)(\d+(?:\.\d+){0,3})(?!\d)")
        if (-not $match.Success) {
            return $null
        }
        return [version]$match.Groups[1].Value
    } catch {
        return $null
    }
}

function Invoke-ReadinessWinget {
    param(
        [Parameter(Mandatory)][object]$Command,
        [Parameter(Mandatory)][string]$PackageId
    )

    & $Command.Source install --id $PackageId --exact --accept-source-agreements --accept-package-agreements
    return $LASTEXITCODE
}

function Get-ReadinessItem {
    param([Parameter(Mandatory)][object]$Definition)

    if (-not ($env:OS -eq "Windows_NT" -or $IsWindows)) {
        return [pscustomobject]@{
            id = $Definition.Id; state = "unverified"; version = $null
            command = $Definition.Command; minimum_version = if ($Definition.MinimumVersion) { $Definition.MinimumVersion.ToString() } else { $null }
            winget_package = $Definition.WingetId; reason = $Definition.Reason
            detail = "Machine Readiness inicial suporta somente Windows."
        }
    }

    $command = Get-ReadinessCommand -Name $Definition.Command
    if (-not $command) {
        return [pscustomobject]@{
            id = $Definition.Id; state = "missing"; version = $null
            command = $Definition.Command; minimum_version = if ($Definition.MinimumVersion) { $Definition.MinimumVersion.ToString() } else { $null }
            winget_package = $Definition.WingetId; reason = $Definition.Reason
            detail = "Comando '$($Definition.Command)' nao foi encontrado no PATH desta sessao."
        }
    }

    $version = Get-ReadinessVersion -Command $command
    if (-not $version) {
        return [pscustomobject]@{
            id = $Definition.Id; state = "unverified"; version = $null
            command = $Definition.Command; minimum_version = if ($Definition.MinimumVersion) { $Definition.MinimumVersion.ToString() } else { $null }
            winget_package = $Definition.WingetId; reason = $Definition.Reason
            detail = "O comando foi encontrado, mas a versao nao pode ser verificada."
        }
    }

    $state = "ready"
    $detail = "Pronto para uso."
    if ($Definition.MinimumVersion -and $version -lt $Definition.MinimumVersion) {
        $state = "unsupported-version"
        $detail = "Versao $version encontrada; requer $($Definition.MinimumVersion) ou superior."
    }

    [pscustomobject]@{
        id = $Definition.Id; state = $state; version = $version.ToString()
        command = $Definition.Command; minimum_version = if ($Definition.MinimumVersion) { $Definition.MinimumVersion.ToString() } else { $null }
        winget_package = $Definition.WingetId; reason = $Definition.Reason; detail = $detail
    }
}

function Get-MachineReadiness {
    param([string[]]$RequestedDependency)

    $definitions = $script:ReadinessCatalog | Where-Object Id -ne "winget"
    if ($RequestedDependency) {
        $unknown = $RequestedDependency | Where-Object { $_ -notin $script:ReadinessCatalog.Id }
        if ($unknown) {
            throw "Dependencia desconhecida: $($unknown -join ', ')."
        }
        $definitions = $script:ReadinessCatalog | Where-Object { $_.Id -in $RequestedDependency }
    }

    $dependencies = @($definitions | ForEach-Object { Get-ReadinessItem -Definition $_ })
    $installableIds = @($definitions | Where-Object WingetId | ForEach-Object Id)
    $needsWinget = $dependencies | Where-Object { $_.state -ne "ready" -and $_.id -in $installableIds }
    if ("winget" -notin $definitions.Id -and $needsWinget) {
        $wingetDefinition = $script:ReadinessCatalog | Where-Object Id -eq "winget"
        $dependencies += Get-ReadinessItem -Definition $wingetDefinition
    }

    [pscustomobject]@{
        mode = "check"
        platform = if ($env:OS -eq "Windows_NT" -or $IsWindows) { "windows" } else { "unsupported" }
        dependencies = $dependencies
    }
}

function Invoke-MachineReadinessInstall {
    param(
        [Parameter(Mandatory)][string]$RequestedDependency,
        [Parameter(Mandatory)][string]$Approval,
        [scriptblock]$Probe = ${function:Get-ReadinessItem},
        [scriptblock]$CommandResolver = ${function:Get-ReadinessCommand},
        [scriptblock]$Installer = ${function:Invoke-ReadinessWinget}
    )

    if ($RequestedDependency -ne $Approval) {
        throw "A instalacao requer aprovacao explicita para o identificador '$RequestedDependency'."
    }

    $definition = $script:ReadinessCatalog | Where-Object Id -eq $RequestedDependency
    if (-not $definition -or -not $definition.WingetId) {
        throw "Dependencia '$RequestedDependency' nao pode ser instalada pelo Machine Readiness."
    }

    $winget = & $Probe ($script:ReadinessCatalog | Where-Object Id -eq "winget")
    if ($winget.state -ne "ready") {
        throw "winget nao esta pronto; instale ou habilite o App Installer e repita o check."
    }

    $before = & $Probe $definition
    if ($before.state -eq "ready") {
        return [pscustomobject]@{ mode = "install"; installed = $false; dependency = $before; detail = "A dependencia ja esta pronta." }
    }

    $wingetCommand = & $CommandResolver "winget"
    $exitCode = & $Installer $wingetCommand $definition.WingetId
    if ($exitCode -ne 0) {
        throw "winget falhou ao instalar '$($definition.Id)' (exit code $exitCode)."
    }

    $after = & $Probe $definition
    [pscustomobject]@{
        mode = "install"; installed = $true; dependency = $after
        detail = if ($after.state -eq "ready") { "Instalacao concluida e revalidada." } else { "Instalacao executada, mas a dependencia ainda nao esta pronta nesta sessao. Abra um novo terminal e rode check." }
    }
}

if ($MyInvocation.InvocationName -ne ".") {
    if ($Mode -eq "check") {
        Get-MachineReadiness -RequestedDependency $Dependency | ConvertTo-Json -Depth 5
        exit 0
    }

    if (-not $Dependency -or $Dependency.Count -ne 1) {
        throw "O modo install exige exatamente uma dependencia allowlisted."
    }
    Invoke-MachineReadinessInstall -RequestedDependency $Dependency[0] -Approval $ApproveDependency | ConvertTo-Json -Depth 5
}
