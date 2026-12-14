param(
    [string]$BootstrapPythonCmd = "python",
    [string]$PythonExe = ".venv/Scripts/python.exe",
    [string]$OutputRoot = "dist_nuitka",
    [switch]$RecreateVenv,
    [switch]$SkipBootstrap,
    [switch]$SkipVerify,
    [switch]$NoZip,
    [switch]$NoChecksum,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptRoot

function Invoke-Phase {
    param(
        [string]$Name,
        [int]$FailureExitCode,
        [scriptblock]$Action
    )

    try {
        Write-Host "== $Name ==" -ForegroundColor Cyan
        & $Action
        Write-Host "PASS: $Name" -ForegroundColor Green
    } catch {
        Write-Host "FAIL: $Name" -ForegroundColor Red
        Write-Host $_.Exception.Message -ForegroundColor Red
        exit $FailureExitCode
    }
}

Write-Host "== PROII_Export Portable Release ==" -ForegroundColor Green
Write-Host "Project root: $scriptRoot"

if (-not $SkipBootstrap) {
    Invoke-Phase -Name "Bootstrap environment" -FailureExitCode 10 -Action {
        $bootstrapArgs = @("-PythonCmd", $BootstrapPythonCmd)
        if ($RecreateVenv) { $bootstrapArgs += "-RecreateVenv" }
        & "$scriptRoot\bootstrap_nuitka_env.ps1" @bootstrapArgs
        if ($LASTEXITCODE -ne 0) {
            throw "bootstrap_nuitka_env.ps1 exited with code $LASTEXITCODE"
        }
    }
} else {
    Write-Host "Skipping bootstrap phase." -ForegroundColor Yellow
}

if (-not $SkipVerify) {
    Invoke-Phase -Name "Pre-build verification" -FailureExitCode 20 -Action {
        & "$scriptRoot\verify_nuitka_build.ps1" -PythonExe $PythonExe
        if ($LASTEXITCODE -ne 0) {
            throw "verify_nuitka_build.ps1 exited with code $LASTEXITCODE"
        }
    }
} else {
    Write-Host "Skipping verify phase." -ForegroundColor Yellow
}

Invoke-Phase -Name "Build portable package" -FailureExitCode 30 -Action {
    & "$scriptRoot\build_nuitka_portable.ps1" -PythonExe $PythonExe -Clean:$Clean -Zip:(!$NoZip)
    if ($LASTEXITCODE -ne 0) {
        throw "build_nuitka_portable.ps1 exited with code $LASTEXITCODE"
    }
}

if (-not $NoChecksum) {
    Invoke-Phase -Name "Write SHA256 checksum" -FailureExitCode 40 -Action {
        $resolvedOutputRoot = Join-Path $scriptRoot $OutputRoot
        $targetPath = if ($NoZip) {
            Join-Path $resolvedOutputRoot "main.dist/PROII_Export.exe"
        } else {
            Join-Path $resolvedOutputRoot "PROII_Export-portable.zip"
        }

        & "$scriptRoot\write_sha256.ps1" -TargetPath $targetPath
        if ($LASTEXITCODE -ne 0) {
            throw "write_sha256.ps1 exited with code $LASTEXITCODE"
        }
    }
} else {
    Write-Host "Skipping checksum phase." -ForegroundColor Yellow
}

Write-Host "Release pipeline completed successfully." -ForegroundColor Green
exit 0