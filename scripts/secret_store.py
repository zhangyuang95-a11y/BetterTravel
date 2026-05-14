#!/usr/bin/env python3
"""Project .env secret helpers for the bettertravel skill.

Doubao credentials are read only from a project-local .env file. Pipeline code
can import get_doubao_ark_api_key() and get_doubao_speech_api_key() without
embedding secrets in source files, logs, JSON, or shell history.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SecretSpec:
    name: str
    env_vars: tuple[str, ...]
    label: str


SECRETS: dict[str, SecretSpec] = {
    "ark": SecretSpec(
        name="ark",
        env_vars=("VOLCENGINE_ARK_API_KEY", "ARK_API_KEY"),
        label="Volcengine Ark / Doubao Big Model API key",
    ),
    "speech": SecretSpec(
        name="speech",
        env_vars=("DOUBAO_SPEECH_API_KEY", "VOLCENGINE_SPEECH_API_KEY"),
        label="Doubao Speech ASR X-Api-Key",
    ),
}


class SecretError(RuntimeError):
    """Raised when a project .env secret cannot be found safely."""


@dataclass(frozen=True)
class SecretLookup:
    value: str | None
    source: str | None
    env_var: str | None = None
    path: str | None = None


def _spec(name: str) -> SecretSpec:
    try:
        return SECRETS[name]
    except KeyError as exc:
        choices = ", ".join(sorted(SECRETS))
        raise SecretError(f"Unknown secret '{name}'. Expected one of: {choices}.") from exc


def _parse_env_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or "=" not in stripped:
        return None
    if stripped.startswith("export "):
        stripped = stripped[len("export ") :].strip()
    key, value = stripped.split("=", 1)
    key = key.strip()
    value = value.strip()
    if not key:
        return None
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]
    return key, value


def _read_dotenv(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parsed = _parse_env_line(raw_line)
        if parsed:
            key, value = parsed
            values[key] = value
    return values


def _candidate_env_files() -> list[Path]:
    explicit = os.environ.get("BETTERTRAVEL_ENV_FILE", "").strip()
    if explicit:
        return [Path(explicit).expanduser()]

    candidates: list[Path] = []
    cwd = Path.cwd().resolve()
    for directory in (cwd, *cwd.parents):
        env_path = directory / ".env"
        if env_path.is_file() and (
            (directory / "config.yaml").is_file()
            or (directory / "tool").is_dir()
            or (directory / "analysis").is_dir()
            or directory == cwd
        ):
            candidates.append(env_path)
    return candidates


def lookup_dotenv_secret(name: str) -> SecretLookup:
    spec = _spec(name)
    for env_path in _candidate_env_files():
        values = _read_dotenv(env_path)
        for env_var in spec.env_vars:
            value = values.get(env_var, "").strip()
            if value:
                return SecretLookup(value, ".env", env_var, str(env_path))
    return SecretLookup(None, None)


def lookup_secret(name: str) -> SecretLookup:
    return lookup_dotenv_secret(name)


def get_secret(name: str) -> str:
    spec = _spec(name)
    lookup = lookup_secret(name)
    if lookup.value:
        return lookup.value
    envs = " or ".join(spec.env_vars)
    raise SecretError(
        f"No {spec.label} found. Add {envs} to the project .env file "
        "or set BETTERTRAVEL_ENV_FILE=/absolute/path/.env."
    )


def get_doubao_ark_api_key() -> str:
    return get_secret("ark")


def get_doubao_speech_api_key() -> str:
    return get_secret("speech")


_AUTH_BEARER_RE = re.compile(r"(?i)\b(Authorization\s*:\s*Bearer\s+)([^\s,}]+)")
_X_API_KEY_RE = re.compile(r"(?i)\b(X-Api-Key\s*:\s*)([^\s,}]+)")
_KEY_ASSIGNMENT_RE = re.compile(r"(?i)\b([A-Z0-9_]*API_?KEY)\b(\s*[:=]\s*[\"']?)([^\"'\s,}]+)")
_SECRET_TOKEN_RE = re.compile(r"\b(?:sk-|ak-|volc_)[A-Za-z0-9_-]{12,}\b")


def redact_secrets(value: object) -> str:
    text = str(value)
    text = _AUTH_BEARER_RE.sub(lambda m: f"{m.group(1)}[REDACTED]", text)
    text = _X_API_KEY_RE.sub(lambda m: f"{m.group(1)}[REDACTED]", text)
    text = _KEY_ASSIGNMENT_RE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    text = _SECRET_TOKEN_RE.sub("[REDACTED]", text)
    return text


def _targets(selection: str) -> list[str]:
    if selection == "all":
        return ["ark", "speech"]
    _spec(selection)
    return [selection]


def cmd_check(args: argparse.Namespace) -> int:
    ok = True
    for name in _targets(args.target):
        spec = _spec(name)
        lookup = lookup_secret(name)
        if lookup.source == ".env":
            print(f"{spec.label} is available from {lookup.env_var} in project .env.")
        else:
            print(f"{spec.label} is not configured in project .env.", file=sys.stderr)
            ok = False
    return 0 if ok else 1


def cmd_get(args: argparse.Namespace) -> int:
    # This intentionally prints only the raw key for trusted pipeline subprocesses.
    sys.stdout.write(get_secret(args.target))
    return 0


def cmd_redact(args: argparse.Namespace) -> int:
    source = " ".join(args.text) if args.text else sys.stdin.read()
    print(redact_secrets(source), end="" if source.endswith("\n") else "\n")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Project .env secret helper for bettertravel.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    check = subparsers.add_parser("check", help="Check whether Doubao keys are configured in project .env.")
    check.add_argument("target", choices=("ark", "speech", "all"))
    check.set_defaults(func=cmd_check)

    get = subparsers.add_parser("get", help="Print one Doubao key for trusted pipeline use.")
    get.add_argument("target", choices=("ark", "speech"))
    get.set_defaults(func=cmd_get)

    redact = subparsers.add_parser("redact", help="Redact API-key-like tokens from text.")
    redact.add_argument("text", nargs="*")
    redact.set_defaults(func=cmd_redact)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except SecretError as exc:
        print(redact_secrets(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
