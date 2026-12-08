$ErrorActionPreference = 'Stop'
Push-Location (Join-Path $PSScriptRoot '..')
try {
  python -m unittest discover -s 18-testing-qa -v
  if ($LASTEXITCODE -ne 0) { throw 'Python QA failed' }
  python 14-automation/source_inventory.py --self-test
  if ($LASTEXITCODE -ne 0) { throw 'Inventory QA failed' }
  node 18-testing-qa/progress.test.mjs
  if ($LASTEXITCODE -ne 0) { throw 'Progress QA failed' }
  node --test 18-testing-qa/r05-r08.test.mjs
  if ($LASTEXITCODE -ne 0) { throw 'Reference QA failed' }
  node 18-testing-qa/r09-r24.test.mjs
  if ($LASTEXITCODE -ne 0) { throw 'Governance QA failed' }
  node 18-testing-qa/r28-r31.test.mjs
  if ($LASTEXITCODE -ne 0) { throw 'Managers QA failed' }
} finally { Pop-Location }
