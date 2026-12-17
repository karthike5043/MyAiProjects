# Local Code Explainer

A small command-line learning project in the existing DataStructures GitHub repository. It reads a short code file and asks a local open-weight model to explain it. The tool is read-only: it does not edit or run the code.

## First business case

A developer learning a codebase can ask for a plain-language explanation of one small file. The intended benefit is less time spent getting oriented, while keeping the code and prompt on the computer.

## Model and runtime

- Model: SmolLM2 360M Instruct, quantized as Q4_K_M.
- The GGUF model file is about 0.27 GB.
- The upstream model card lists Apache 2.0: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- The quantized file is hosted publicly on Hugging Face: https://huggingface.co/bartowski/SmolLM2-360M-Instruct-GGUF
- llama.cpp runs inside Python through llama-cpp-python. No Ollama account or cloud API is used.

This model is deliberately tiny. Use it for short explanations and summaries, not complicated coding or autonomous agent work. The sample app includes at most 12,000 characters of a file and asks for at most 220 answer tokens. Actual memory use depends on the runtime and prompt length.

## Setup on macOS

In PyCharm's Terminal, from the DataStructures project folder, install the runtime into a separate local virtual environment:

    sh local_ai_assistant/setup_macos.sh

Download the model weights once:

    local_ai_assistant/.venv/bin/python local_ai_assistant/app.py --download-model

The weights are saved under local_ai_assistant/models/ and ignored by Git. Once the download finishes, inference runs directly on this computer; your question and code are not sent to an online service.

## Try the example

From the DataStructures project folder, run:

    local_ai_assistant/.venv/bin/python local_ai_assistant/app.py --file local_ai_assistant/example.py "Explain this code for a beginner."

You can ask about another short text file by changing the path and question.

## What the Python code teaches

- The system instruction gives the model a consistent role and boundaries.
- The prompt contains your question and optional code text.
- Temperature 0.2 makes answers more consistent; raise it for more variety.
- The maximum answer length is 220 tokens by default; change it with --max-tokens.

## Main files

- app.py reads the CLI arguments and selected code file.
- local_model.py downloads the public weights and calls llama.cpp locally.
- example.py is the small sample file used by the first command.
