# Local AI Task Router

A small command-line learning project stored in the `local_ai_assistant` folder. Choose a code-explanation or error-log-explanation task; both run through the same local open-weight model. It is read-only and does not edit or execute the files you provide.

## First business case

A developer learning a codebase can ask for a plain-language explanation of a short code file or error log. The goal is to get oriented faster while keeping the input on the computer.

## Model and runtime

- Model: SmolLM2 360M Instruct, quantized as Q4_K_M.
- The GGUF model file is about 0.27 GB.
- The upstream model card lists Apache 2.0: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- The quantized file is hosted publicly on Hugging Face: https://huggingface.co/bartowski/SmolLM2-360M-Instruct-GGUF
- llama.cpp runs inside Python through llama-cpp-python. No Ollama account or cloud API is used.

This model is deliberately tiny. Use it for short explanations and summaries, not complicated coding or autonomous agent work. The sample app includes at most 12,000 characters of a file and asks for at most 220 answer tokens. Actual memory use depends on the runtime and prompt length.

## Setup on macOS

Run these commands in PyCharm's Terminal from the root of the repository. This creates a separate local virtual environment:

    sh local_ai_assistant/setup_macos.sh

Download the model weights once:

    local_ai_assistant/.venv/bin/python local_ai_assistant/app.py --download-model

The weights are saved under local_ai_assistant/models/ and ignored by Git. Once the download finishes, inference runs directly on this computer; your question and file contents are not sent to an online service.

## Try explaining code

From the root of the repository, run:

    local_ai_assistant/.venv/bin/python local_ai_assistant/app.py --file local_ai_assistant/example.py "Explain this code for a beginner."

The `code` task is the default, so `--task code` is optional.

## Try explaining an error log

Use `--task log` to switch to the error-log instruction:

    local_ai_assistant/.venv/bin/python local_ai_assistant/app.py --task log --file local_ai_assistant/example_error.log "Explain this error and suggest one safe next check."

The log task describes what the log shows, distinguishes evidence from a likely cause, and suggests one safe next check. It does not run commands or change files.

## What the Python code teaches

- The CLI's `--task` option chooses the task-specific system instruction.
- The user prompt contains your question and selected file text.
- Temperature 0.2 makes answers more consistent; raise it for more variety.
- The maximum answer length is 220 tokens by default; change it with `--max-tokens`.

## Main files

- `app.py` reads the CLI arguments and selected code or log file.
- `local_model.py` downloads the public weights and calls llama.cpp locally with the chosen task instruction.
- `example.py` and `example_error.log` are small sample inputs.
