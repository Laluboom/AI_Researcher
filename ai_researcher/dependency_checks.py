import os
import shutil
import subprocess
from dataclasses import dataclass


DEFAULT_OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")
BROWSER_ENV_VAR = "CHROME_BINARY_PATH"
CHROMEDRIVER_ENV_VAR = "CHROMEDRIVER_PATH"
KNOWN_BROWSERS = ("google-chrome", "chromium", "chromium-browser")


@dataclass
class DependencyStatus:
    label: str
    ok: bool
    detail: str


def _resolve_binary(env_var, binary_names):
    configured_path = os.getenv(env_var)
    if configured_path:
        if os.path.exists(configured_path):
            return configured_path, f"{env_var}={configured_path}"
        return None, f"{env_var} points to a missing path: {configured_path}"

    for binary_name in binary_names:
        binary_path = shutil.which(binary_name)
        if binary_path:
            return binary_path, f"found on PATH: {binary_path}"

    return None, f"not found via {env_var} or PATH"


def _list_ollama_models():
    ollama_binary = shutil.which("ollama")
    if not ollama_binary:
        return None, "ollama CLI not found on PATH"

    try:
        result = subprocess.run(
            [ollama_binary, "list"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        return None, f"ollama list failed: {exc}"

    models = []
    for raw_line in result.stdout.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("NAME"):
            continue
        parts = line.split()
        if parts:
            models.append(parts[0])

    return models, "ollama list succeeded"


def get_dependency_statuses(model_name=DEFAULT_OLLAMA_MODEL):
    chromedriver_path, chromedriver_detail = _resolve_binary(
        CHROMEDRIVER_ENV_VAR,
        ("chromedriver",),
    )
    browser_path, browser_detail = _resolve_binary(BROWSER_ENV_VAR, KNOWN_BROWSERS)
    models, ollama_detail = _list_ollama_models()

    statuses = [
        DependencyStatus(
            label="ChromeDriver",
            ok=bool(chromedriver_path),
            detail=chromedriver_detail,
        ),
        DependencyStatus(
            label="Chrome/Chromium",
            ok=bool(browser_path),
            detail=browser_detail,
        ),
        DependencyStatus(
            label="Ollama CLI",
            ok=models is not None,
            detail=ollama_detail,
        ),
    ]

    if models is None:
        statuses.append(
            DependencyStatus(
                label=f"Ollama model `{model_name}`",
                ok=False,
                detail="cannot verify model because ollama CLI check failed",
            )
        )
    else:
        statuses.append(
            DependencyStatus(
                label=f"Ollama model `{model_name}`",
                ok=model_name in models,
                detail="installed" if model_name in models else f"installed models: {', '.join(models) or 'none'}",
            )
        )

    return statuses
