$scriptPath = Join-Path $PSScriptRoot "..\machine-readiness.ps1"
. $scriptPath

Describe "Machine Readiness" {
    BeforeEach {
        $env:OS = "Windows_NT"
    }

    It "reports a missing command without invoking winget" {
        Mock Get-ReadinessCommand { $null } -ParameterFilter { $Name -eq "node" }

        $result = Get-MachineReadiness -RequestedDependency nodejs

        $result.dependencies[0].state | Should Be "missing"
        Assert-MockCalled Get-ReadinessCommand -ParameterFilter { $Name -eq "winget" } -Times 0
    }

    It "uses the Codex embedded Python when python is not on PATH" {
        $originalUserProfile = $env:USERPROFILE
        try {
            $env:USERPROFILE = $TestDrive
            $runtimePython = Join-Path $TestDrive ".cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
            New-Item -ItemType File -Path $runtimePython -Force | Out-Null
            Mock Get-ReadinessVersion { [version]"3.12.14" }

            $result = Get-MachineReadiness -RequestedDependency python

            $result.dependencies[0].state | Should Be "ready"
            $result.dependencies[0].version | Should Be "3.12.14"
        } finally {
            $env:USERPROFILE = $originalUserProfile
        }
    }

    It "preserves a DO_AGENT_PYTHON command override" {
        $originalOverride = $env:DO_AGENT_PYTHON
        try {
            $env:DO_AGENT_PYTHON = "custom-python"

            (Get-ReadinessCommand -Name python).Source | Should Be "custom-python"
        } finally {
            $env:DO_AGENT_PYTHON = $originalOverride
        }
    }

    It "does not fall back when DO_AGENT_PYTHON is invalid" {
        $originalOverride = $env:DO_AGENT_PYTHON
        try {
            $env:DO_AGENT_PYTHON = "missing-custom-python"
            Mock Get-ReadinessVersion { $null }

            $result = Get-MachineReadiness -RequestedDependency python

            $result.dependencies[0].state | Should Be "unverified"
        } finally {
            $env:DO_AGENT_PYTHON = $originalOverride
        }
    }

    It "omits winget when no installation is needed" {
        Mock Get-ReadinessCommand { [pscustomobject]@{ Source = "node" } } -ParameterFilter { $Name -eq "node" }
        Mock Get-ReadinessVersion { [version]"20.0.0" }

        $result = Get-MachineReadiness -RequestedDependency nodejs

        ($result.dependencies.id -contains "winget") | Should Be $false
    }

    It "includes winget when an installable dependency is missing" {
        Mock Get-ReadinessCommand { $null } -ParameterFilter { $Name -eq "node" }

        $result = Get-MachineReadiness -RequestedDependency nodejs

        ($result.dependencies.id -contains "nodejs") | Should Be $true
        ($result.dependencies.id -contains "winget") | Should Be $true
    }

    It "reports an unsupported Node version" {
        Mock Get-ReadinessCommand { [pscustomobject]@{ Source = "node" } } -ParameterFilter { $Name -eq "node" }
        Mock Get-ReadinessVersion { [version]"16.20.0" }

        $result = Get-MachineReadiness -RequestedDependency nodejs

        $result.dependencies[0].state | Should Be "unsupported-version"
        $result.dependencies[0].version | Should Be "16.20.0"
    }

    It "reports an unverifiable command" {
        Mock Get-ReadinessCommand { [pscustomobject]@{ Source = "uv" } } -ParameterFilter { $Name -eq "uv" }
        Mock Get-ReadinessVersion { $null }

        (Get-MachineReadiness -RequestedDependency uv).dependencies[0].state | Should Be "unverified"
    }

    It "rejects unknown installation IDs before calling winget" {
        $threw = $false
        try { Invoke-MachineReadinessInstall -RequestedDependency unknown -Approval unknown } catch { $threw = $true }
        $threw | Should Be $true
    }

    It "requires exact approval before calling winget" {
        $threw = $false
        try { Invoke-MachineReadinessInstall -RequestedDependency nodejs -Approval python } catch { $threw = $true }
        $threw | Should Be $true
    }

    It "refuses installation without ready winget" {
        Mock Get-ReadinessItem { [pscustomobject]@{ state = "missing" } } -ParameterFilter { $Definition.Id -eq "winget" }

        $threw = $false
        try { Invoke-MachineReadinessInstall -RequestedDependency nodejs -Approval nodejs } catch { $threw = $true }
        $threw | Should Be $true
    }

    It "runs the allowlisted package and rechecks after a simulated installation" {
        $script:nodeChecks = 0
        $probe = {
            param($Definition)
            if ($Definition.Id -eq "winget") {
                return [pscustomobject]@{ state = "ready"; id = "winget" }
            }
            $script:nodeChecks++
            if ($script:nodeChecks -eq 1) { return [pscustomobject]@{ state = "missing"; id = "nodejs" } }
            return [pscustomobject]@{ state = "ready"; id = "nodejs" }
        }
        $resolver = { param($Name) [pscustomobject]@{ Source = "winget" } }
        $installer = {
            param($Command, $PackageId)
            $script:installedPackage = $PackageId
            return 0
        }

        $result = Invoke-MachineReadinessInstall -RequestedDependency nodejs -Approval nodejs -Probe $probe -CommandResolver $resolver -Installer $installer

        $result.dependency.state | Should Be "ready"
        $script:installedPackage | Should Be "OpenJS.NodeJS.LTS"
        $script:nodeChecks | Should Be 2
    }
}
