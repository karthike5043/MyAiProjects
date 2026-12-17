#!/bin/sh
set -eu

cd "$(dirname "$0")"

python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/metal -r requirements.txt

echo "Setup complete. Use .venv/bin/python app.py --download-model to fetch the local weights."
