
$ErrorActionPreference = "Stop"

Push-Location $PSScriptRoot

try {
    New-Item -ItemType Directory -Path "reports" -Force | Out-Null

    $results = @()

    for ($i = 1; $i -le 3; $i++) {
        $number = "{0:D2}" -f $i
        $report = "reports/run_$number.html"

        Write-Host ""
        Write-Host "========================================" -ForegroundColor Cyan
        Write-Host "TEST RUN $i OF 3" -ForegroundColor Cyan
        Write-Host "========================================" -ForegroundColor Cyan

        python -m pytest -v "--html=$report" --self-contained-html

        $exitCode = $LASTEXITCODE

        $results += [PSCustomObject]@{
            Run = $i
            ExitCode = $exitCode
            Report = $report
        }

        if ($exitCode -eq 0) {
            Write-Host "RUN $i PASSED" -ForegroundColor Green
        }
        else {
            Write-Host "RUN $i FAILED" -ForegroundColor Red
        }
    }

    Write-Host ""
    Write-Host "FINAL TEST SUMMARY" -ForegroundColor Cyan

    $results | Format-Table -AutoSize

    $failed = $results | Where-Object { $_.ExitCode -ne 0 }

    if ($failed) {
        Write-Host "Some test runs failed. Check HTML reports." -ForegroundColor Red
        exit 1
    }
    else {
        Write-Host "All 3 test runs completed successfully." -ForegroundColor Green
        Write-Host "Check reports for 27 passed tests per run."
        exit 0
    }
}
finally {
    Pop-Location
}
