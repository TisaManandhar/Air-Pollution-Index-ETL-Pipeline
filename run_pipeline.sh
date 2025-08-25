#!/usr/bin/env bash
set -e
source venv/bin/activate
echo "==> Extract"
python extract/execute.py ./output/Biomes.csv ./output
echo "==> Transform"
python transform/execute.py ./output ./transformed
echo "==> Load"
python load/execute.py ./transformed
echo "✅ ETL complete."
