"""Download and run a tiny GGUF model directly with llama.cpp."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from llama_cpp import Llama

PROJECT_DIR = Path(__file__).resolve().parent
MODEL_DIR = PROJECT_DIR / "models"
MODEL_FILENAME = "SmolLM2-360M-Instruct-Q4_K_M.gguf"
MODEL_PATH = MODEL_DIR / MODEL_FILENAME
MODEL_URL = (
    "https://huggingface.co/bartowski/SmolLM2-360M-Instruct-GGUF/resolve/main/"
    + MODEL_FILENAME
    + "?download=true"
)

SYSTEM_INSTRUCTIONS = {
    "code": (
        "You are a beginner-friendly, read-only code explainer. "
        "Explain only the code and question provided. Be concise and use plain language. "
        "If something is unclear, say so. Never claim to run code or edit files."
    ),
    "log": (
        "You are a beginner-friendly, read-only error-log explainer. "
        "Explain what the provided log says, separate visible evidence from likely causes, "
        "and suggest one safe next check. Use only the log and question provided. "
        "If the cause is uncertain, say so. Never claim to run commands, inspect the computer, "
        "or change files or settings."
    ),
}

CONTEXT_LABELS = {
    "code": "Code to explain",
    "log": "Error log excerpt",
}

_model: Llama | None = None


def download_model() -> Path:
    """Download public model weights once with macOS curl's normal certificate checks."""
    if MODEL_PATH.is_file() and MODEL_PATH.stat().st_size > 0:
        return MODEL_PATH

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    partial_path = MODEL_PATH.with_suffix(MODEL_PATH.suffix + ".part")
    command = [
        "curl",
        "--fail",
        "--location",
        "--retry",
        "3",
        "--connect-timeout",
        "30",
        "--progress-bar",
        "--output",
        str(partial_path),
        MODEL_URL,
    ]

    try:
        subprocess.run(command, check=True)
        if partial_path.stat().st_size == 0:
            raise RuntimeError("The model download was empty. Please try again.")
        os.replace(partial_path, MODEL_PATH)
        return MODEL_PATH
    except (OSError, subprocess.CalledProcessError, RuntimeError) as error:
        partial_path.unlink(missing_ok=True)
        raise RuntimeError(
            "The model download failed. Check your connection and try again."
        ) from error


def ask_model(
    question: str,
    context: str = "",
    task: str = "code",
    temperature: float = 0.2,
    max_tokens: int = 220,
) -> str:
    """Build a short task-specific prompt and call the model running on this Mac."""
    global _model
    if task not in SYSTEM_INSTRUCTIONS:
        raise RuntimeError("Choose a supported task: code or log.")
    if not MODEL_PATH.is_file():
        raise RuntimeError("Model file missing. First run: python app.py --download-model")

    if _model is None:
        _model = Llama(
            model_path=str(MODEL_PATH),
            n_ctx=2048,
            n_batch=256,
            n_threads=min(4, os.cpu_count() or 2),
            n_gpu_layers=-1 if sys.platform == "darwin" else 0,
            verbose=False,
        )

    prompt = f"Question: {question.strip()}"
    if context.strip():
        prompt += (
            chr(10) * 2
            + CONTEXT_LABELS[task]
            + ":"
            + chr(10)
            + context.strip()
        )

    result = _model.create_chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTIONS[task]},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=0.9,
    )
    answer = result["choices"][0]["message"]["content"] or ""
    if not answer.strip():
        raise RuntimeError("The model returned an empty answer. Try a shorter question.")
    return answer.strip()
