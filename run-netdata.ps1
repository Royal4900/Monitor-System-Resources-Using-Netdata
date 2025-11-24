Param(
    [ValidateSet("start", "stop", "restart", "status")]
    [string]$Action = "start"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$compose = Join-Path -Path (Split-Path -Parent $MyInvocation.MyCommand.Path) -ChildPath "..\docker-compose.yml" | Resolve-Path

function Run-Compose($args) {
    Write-Host ">> docker compose $args"
    docker compose -f $compose $args
}

switch ($Action) {
    "start"   { Run-Compose "up -d" }
    "stop"    { Run-Compose "down" }
    "restart" {
        Run-Compose "down"
        Run-Compose "up -d"
    }
    "status"  { Run-Compose "ps" }
}

