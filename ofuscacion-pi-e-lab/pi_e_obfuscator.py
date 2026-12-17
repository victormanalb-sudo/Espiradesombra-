#!/usr/bin/env python3
"""Exact reversible Pi/E-inspired obfuscation for education, not encryption."""

from __future__ import annotations

import argparse
import base64
import binascii
import getpass
import hashlib
import hmac
import json
import os
import struct
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

TOKEN_PREFIX = "PIEOBF1."
TOKEN_VERSION = 1
DEFAULT_SEED = 0
MAX_SEED = (1 << 64) - 1
MAX_PASSWORD_BYTES = 1024
MAX_INPUT_BYTES = 8 * 1024 * 1024
MAX_TOKEN_BYTES = (MAX_INPUT_BYTES * 2) + 32_768
_PI_FIXED = 3_141_592_653_590
_E_FIXED = 2_718_281_828_459
_MAX_CONSTANT_SHIFT = 10**12
_DOMAIN = b"VMA-Pi-E-Obfuscator-v1\x00"


class InvalidToken(ValueError):
    """Raised when an obfuscation token is malformed or inconsistent."""


@dataclass(frozen=True)
class ObfuscationConfig:
    """Public personalization value; altered constants depend on the key."""

    seed: int = DEFAULT_SEED

    def __post_init__(self) -> None:
        if type(self.seed) is not int or not 0 <= self.seed <= MAX_SEED:
            raise ValueError("seed debe ser un entero sin signo de 64 bits")


def _password_bytes(password: str) -> bytes:
    if not isinstance(password, str) or not password:
        raise ValueError("La clave debe ser texto no vacío")
    encoded = password.encode("utf-8")
    if len(encoded) > MAX_PASSWORD_BYTES:
        raise ValueError(f"La clave no puede superar {MAX_PASSWORD_BYTES} bytes UTF-8")
    return encoded


def _parameters(password: str, seed: int) -> tuple[int, int, int, int, int]:
    material = hmac.new(
        _password_bytes(password),
        _DOMAIN + struct.pack(">Q", seed),
        hashlib.sha512,
    ).digest()
    pi_shift = int.from_bytes(material[:8], "big") % (2 * _MAX_CONSTANT_SHIFT + 1)
    pi_shift -= _MAX_CONSTANT_SHIFT
    e_shift = int.from_bytes(material[8:16], "big") % (2 * _MAX_CONSTANT_SHIFT + 1)
    e_shift -= _MAX_CONSTANT_SHIFT
    altered_pi = _PI_FIXED + pi_shift
    altered_e = _E_FIXED + e_shift
    multiplier = material[16] | 1
    offset = (material[17] + altered_pi + altered_e) & 0xFF
    step = (material[18] + (altered_pi ^ altered_e)) & 0xFF
    return altered_pi, altered_e, multiplier, offset, step


def _transform(data: bytes, password: str, seed: int, inverse: bool) -> bytes:
    altered_pi, altered_e, multiplier, offset, step = _parameters(password, seed)
    factor = pow(multiplier, -1, 256) if inverse else multiplier
    output = bytearray(len(data))
    for index, value in enumerate(data):
        position = index + 1
        phase = (altered_pi * position + altered_e * position * position) & 0xFF
        bias = (offset + step * index + phase) & 0xFF
        if inverse:
            output[index] = (factor * (value - bias)) & 0xFF
        else:
            output[index] = (factor * value + bias) & 0xFF
    return bytes(output)


def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("ascii")


def _encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii")


def _decode(value: str) -> bytes:
    try:
        return base64.b64decode(
            value.encode("ascii"), altchars=b"-_", validate=True
        )
    except (UnicodeEncodeError, binascii.Error, ValueError) as error:
        raise InvalidToken("Base64 no válido en el token") from error


def obfuscate_bytes(
    plaintext: bytes,
    password: str,
    config: ObfuscationConfig = ObfuscationConfig(),
) -> str:
    """Return a deterministic token; this transformation provides no secrecy."""
    if not isinstance(plaintext, bytes):
        raise TypeError("plaintext debe ser bytes")
    if len(plaintext) > MAX_INPUT_BYTES:
        raise ValueError(f"El límite es {MAX_INPUT_BYTES} bytes")
    if not isinstance(config, ObfuscationConfig):
        raise TypeError("config debe ser ObfuscationConfig")
    transformed = _transform(plaintext, password, config.seed, inverse=False)
    envelope = {
        "version": TOKEN_VERSION,
        "seed": config.seed,
        "length": len(plaintext),
        "data": _encode(transformed),
    }
    return TOKEN_PREFIX + _encode(_canonical_json(envelope))


def deobfuscate_bytes(token: str, password: str) -> bytes:
    """Reverse a token exactly when given its original key."""
    if not isinstance(token, str) or not token.startswith(TOKEN_PREFIX):
        raise InvalidToken("Prefijo de token desconocido")
    if len(token) > MAX_TOKEN_BYTES:
        raise InvalidToken("Token demasiado grande")
    raw = _decode(token[len(TOKEN_PREFIX):])
    try:
        envelope = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise InvalidToken("Contenido JSON no válido") from error
    if not isinstance(envelope, dict) or set(envelope) != {
        "version", "seed", "length", "data",
    }:
        raise InvalidToken("Cabecera no válida")
    if type(envelope["version"]) is not int or envelope["version"] != TOKEN_VERSION:
        raise InvalidToken("Versión no compatible")
    try:
        config = ObfuscationConfig(seed=envelope["seed"])
    except (TypeError, ValueError) as error:
        raise InvalidToken("seed no válido") from error
    length = envelope["length"]
    if type(length) is not int or not 0 <= length <= MAX_INPUT_BYTES:
        raise InvalidToken("Longitud no válida")
    if not isinstance(envelope["data"], str):
        raise InvalidToken("Campo data no válido")
    transformed = _decode(envelope["data"])
    if len(transformed) != length:
        raise InvalidToken("Longitud de datos incoherente")
    return _transform(transformed, password, config.seed, inverse=True)


def obfuscate_text(
    text: str,
    password: str,
    config: ObfuscationConfig = ObfuscationConfig(),
) -> str:
    if not isinstance(text, str):
        raise TypeError("text debe ser str")
    return obfuscate_bytes(text.encode("utf-8"), password, config)


def deobfuscate_text(token: str, password: str) -> str:
    try:
        return deobfuscate_bytes(token, password).decode("utf-8")
    except UnicodeDecodeError as error:
        raise InvalidToken("El resultado no es texto UTF-8 válido") from error


def _read_limited(path: Path, limit: int) -> bytes:
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path} supera el límite de {limit} bytes")
    return data


def _write_output(source: Path, destination: Path, data: bytes, force: bool) -> None:
    if destination.is_symlink():
        raise ValueError("No se escribirá a través de un enlace simbólico")
    source = source.resolve()
    destination = destination.resolve()
    if source == destination:
        raise ValueError("La entrada y salida deben ser archivos distintos")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and not force:
        raise FileExistsError(f"Ya existe {destination}; usa --force para reemplazarlo")

    descriptor, temporary_name = tempfile.mkstemp(
        prefix=".pie-obf-", dir=destination.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        if force:
            os.replace(temporary, destination)
        else:
            os.link(temporary, destination)
            temporary.unlink()
    finally:
        if temporary.exists():
            temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Ofuscación didáctica reversible inspirada en π y e (no cifra)"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    obfuscate_parser = commands.add_parser("obfuscate", help="Ofuscar un archivo")
    obfuscate_parser.add_argument("input", type=Path)
    obfuscate_parser.add_argument("output", type=Path)
    obfuscate_parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    obfuscate_parser.add_argument("--force", action="store_true")
    deobfuscate_parser = commands.add_parser(
        "deobfuscate", help="Revertir la ofuscación"
    )
    deobfuscate_parser.add_argument("input", type=Path)
    deobfuscate_parser.add_argument("output", type=Path)
    deobfuscate_parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    try:
        password = getpass.getpass("Clave de ofuscación: ")
        if args.command == "obfuscate":
            config = ObfuscationConfig(seed=args.seed)
            plaintext = _read_limited(args.input, MAX_INPUT_BYTES)
            result = obfuscate_bytes(plaintext, password, config).encode("ascii")
        else:
            token = _read_limited(args.input, MAX_TOKEN_BYTES).decode("ascii")
            result = deobfuscate_bytes(token, password)
        _write_output(args.input, args.output, result, args.force)
    except (OSError, ValueError, TypeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"Archivo procesado: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
