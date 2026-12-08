param([Parameter(Mandatory=$true)][string]$Workspace)
$ErrorActionPreference = 'Stop'
python (Join-Path $PSScriptRoot 'audit_workspace.py') --workspace $Workspace
exit $LASTEXITCODE
