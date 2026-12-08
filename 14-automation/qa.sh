#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
python3 -m unittest discover -s 18-testing-qa -v
python3 14-automation/source_inventory.py --self-test
node 18-testing-qa/progress.test.mjs
node --test 18-testing-qa/r05-r08.test.mjs
node 18-testing-qa/r09-r24.test.mjs
node 18-testing-qa/r28-r31.test.mjs
