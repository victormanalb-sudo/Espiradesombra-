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

from aes_siv import AESSIVAuthenticationError, AESSIVError, AESSIVUnavailable, AES256SIV

TOKEN_PREFIX = "PIEOBF2."
PARAMETER_PREFIX = "PIEPARAM1."
TOKEN_VERSION = 2
DEFAULT_SEED = 0
MAX_SEED = (1 << 64) - 1
MAX_PASSWORD_BYTES = 1024
MAX_INPUT_BYTES = 8 * 1024 * 1024
MAX_TOKEN_BYTES = (MAX_INPUT_BYTES * 2) + 32_768
MAX_PARAMETER_TOKEN_BYTES = 16_384
KDF_ITERATIONS = 300_000
_PI_FIXED = 3_141_592_653_590
_E_FIXED = 2_718_281_828_459
_MAX_CONSTANT_SHIFT = 10**12
_DOMAIN = b"VMA-Pi-E-Obfuscator-v1\x00"
_DATA_MAC_DOMAIN = b"VMA-Pi-E-Obfuscator-Data-MAC-v2\x00"
_DATA_KDF_SALT = b"VMA-Pi-E-Obfuscator-Data-v2\x00"
_PARAMETER_KDF_SALT = b"VMA-Pi-E-Obfuscator-Parameters-v2\x00"
_PARAMETER_AAD_DOMAIN = b"VMA-Pi-E-Obfuscator-Parameter-Channel-v2\x00"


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


def _derive_key(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256", _password_bytes(password), salt, KDF_ITERATIONS, dklen=64
    )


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
    *,
    parameter_password: str,
) -> tuple[str, str]:
    """Return obfuscated bytes and an independently sealed parameter sidecar."""
    if not isinstance(plaintext, bytes):
        raise TypeError("plaintext debe ser bytes")
    if len(plaintext) > MAX_INPUT_BYTES:
        raise ValueError(f"El límite es {MAX_INPUT_BYTES} bytes")
    if not isinstance(config, ObfuscationConfig):
        raise TypeError("config debe ser ObfuscationConfig")
    if hmac.compare_digest(_password_bytes(password), _password_bytes(parameter_password)):
        raise ValueError("La clave del canal de parámetros debe ser distinta")
    transformed = _transform(plaintext, password, config.seed, inverse=False)
    parameter_key = _derive_key(parameter_password, _PARAMETER_KDF_SALT)
    parameter_header = {
        "version": TOKEN_VERSION,
        "length": len(plaintext),
    }
    parameter_aad = _PARAMETER_AAD_DOMAIN + _canonical_json(parameter_header)
    parameter_plaintext = _canonical_json({
        "seed": config.seed,
        "pi_scale": 12,
        "e_scale": 12,
    })
    with AES256SIV() as cipher:
        parameter_ciphertext, parameter_tag = cipher.encrypt(
            parameter_key, parameter_aad, parameter_plaintext
        )
    parameter_token = PARAMETER_PREFIX + _encode(_canonical_json({
        "header": parameter_header,
        "ciphertext": _encode(parameter_ciphertext),
        "tag": _encode(parameter_tag),
    }))
    parameter_digest = hashlib.sha256(parameter_token.encode("ascii")).hexdigest()

    data_header = {
        "version": TOKEN_VERSION,
        "length": len(plaintext),
        "parameters_digest": parameter_digest,
    }
    data_mac_key = _derive_key(password, _DATA_KDF_SALT)
    data_tag = hmac.new(
        data_mac_key,
        _DATA_MAC_DOMAIN + _canonical_json(data_header) + transformed,
        hashlib.sha256,
    ).digest()
    data_token = TOKEN_PREFIX + _encode(_canonical_json({
        "header": data_header,
        "data": _encode(transformed),
        "tag": _encode(data_tag),
    }))
    return data_token, parameter_token


def _decode_envelope(token: str, prefix: str, limit: int) -> dict[str, Any]:
    if not isinstance(token, str) or not token.startswith(prefix):
        raise InvalidToken("Prefijo de token desconocido")
    if len(token) > limit:
        raise InvalidToken("Token demasiado grande")
    raw = _decode(token[len(prefix):])
    try:
        envelope = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise InvalidToken("Contenido JSON no válido") from error
    if not isinstance(envelope, dict):
        raise InvalidToken("Sobre de token no válido")
    return envelope


def _decode_tag(value: Any, expected_size: int) -> bytes:
    if not isinstance(value, str):
        raise InvalidToken("Etiqueta no válida")
    tag = _decode(value)
    if len(tag) != expected_size:
        raise InvalidToken("Etiqueta de longitud incorrecta")
    return tag


def _parse_data_token(token: str) -> tuple[dict[str, Any], bytes, bytes]:
    envelope = _decode_envelope(token, TOKEN_PREFIX, MAX_TOKEN_BYTES)
    if set(envelope) != {"header", "data", "tag"}:
        raise InvalidToken("Sobre de token no válido")
    header = envelope["header"]
    if not isinstance(header, dict) or set(header) != {
        "version", "length", "parameters_digest",
    }:
        raise InvalidToken("Cabecera no válida")
    if type(header["version"]) is not int or header["version"] != TOKEN_VERSION:
        raise InvalidToken("Versión no compatible")
    if type(header["length"]) is not int or not 0 <= header["length"] <= MAX_INPUT_BYTES:
        raise InvalidToken("Longitud no válida")
    digest = header["parameters_digest"]
    if not isinstance(digest, str) or len(digest) != 64:
        raise InvalidToken("Digest del sidecar no válido")
    try:
        bytes.fromhex(digest)
    except ValueError as error:
        raise InvalidToken("Digest del sidecar no válido") from error
    if not isinstance(envelope["data"], str):
        raise InvalidToken("Campo data no válido")
    transformed = _decode(envelope["data"])
    if len(transformed) != header["length"]:
        raise InvalidToken("Longitud de datos incoherente")
    return header, transformed, _decode_tag(envelope["tag"], hashlib.sha256().digest_size)


def _parse_parameter_token(
    token: str,
    plaintext_length: int,
) -> tuple[dict[str, Any], bytes, bytes]:
    envelope = _decode_envelope(token, PARAMETER_PREFIX, MAX_PARAMETER_TOKEN_BYTES)
    if set(envelope) != {"header", "ciphertext", "tag"}:
        raise InvalidToken("Sobre del canal de parámetros no válido")
    header = envelope["header"]
    if not isinstance(header, dict) or set(header) != {"version", "length"}:
        raise InvalidToken("Cabecera del canal de parámetros no válida")
    if (
        type(header["version"]) is not int
        or header["version"] != TOKEN_VERSION
        or type(header["length"]) is not int
        or header["length"] != plaintext_length
    ):
        raise InvalidToken("El sidecar no corresponde a la longitud del token")
    if not isinstance(envelope["ciphertext"], str):
        raise InvalidToken("Ciphertext de parámetros no válido")
    ciphertext = _decode(envelope["ciphertext"])
    if len(ciphertext) > 1024:
        raise InvalidToken("Ciphertext de parámetros demasiado grande")
    return header, ciphertext, _decode_tag(envelope["tag"], 16)


def deobfuscate_bytes(
    token: str,
    password: str,
    parameter_token: str,
    *,
    parameter_password: str,
) -> bytes:
    """Authenticate the data token, open its separate sidecar, then reverse bytes."""
    header, transformed, tag = _parse_data_token(token)
    data_mac_key = _derive_key(password, _DATA_KDF_SALT)
    expected_tag = hmac.new(
        data_mac_key,
        _DATA_MAC_DOMAIN + _canonical_json(header) + transformed,
        hashlib.sha256,
    ).digest()
    if not hmac.compare_digest(expected_tag, tag):
        raise InvalidToken("Clave principal incorrecta o token alterado")

    try:
        parameter_bytes = parameter_token.encode("ascii")
    except (AttributeError, UnicodeEncodeError) as error:
        raise InvalidToken("Sidecar de parámetros no válido") from error
    actual_digest = hashlib.sha256(parameter_bytes).hexdigest()
    if not hmac.compare_digest(actual_digest, header["parameters_digest"]):
        raise InvalidToken("El sidecar no corresponde a este token")
    parameter_header, parameter_ciphertext, parameter_tag = _parse_parameter_token(
        parameter_token, header["length"]
    )
    parameter_key = _derive_key(parameter_password, _PARAMETER_KDF_SALT)
    parameter_aad = _PARAMETER_AAD_DOMAIN + _canonical_json(parameter_header)
    try:
        with AES256SIV() as cipher:
            parameter_plaintext = cipher.decrypt(
                parameter_key,
                parameter_aad,
                parameter_ciphertext,
                parameter_tag,
            )
    except AESSIVAuthenticationError as error:
        raise InvalidToken("Clave de parámetros incorrecta o sidecar alterado") from error
    try:
        parameters = json.loads(parameter_plaintext.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise InvalidToken("Parámetros descifrados no válidos") from error
    if (
        not isinstance(parameters, dict)
        or set(parameters) != {"seed", "pi_scale", "e_scale"}
        or parameters["pi_scale"] != 12
        or parameters["e_scale"] != 12
    ):
        raise InvalidToken("Parámetros descifrados no válidos")
    try:
        config = ObfuscationConfig(seed=parameters["seed"])
    except (TypeError, ValueError) as error:
        raise InvalidToken("seed descifrado no válido") from error
    return _transform(transformed, password, config.seed, inverse=True)


def obfuscate_text(
    text: str,
    password: str,
    config: ObfuscationConfig = ObfuscationConfig(),
    *,
    parameter_password: str,
) -> tuple[str, str]:
    if not isinstance(text, str):
        raise TypeError("text debe ser str")
    return obfuscate_bytes(
        text.encode("utf-8"),
        password,
        config,
        parameter_password=parameter_password,
    )


def deobfuscate_text(
    token: str,
    password: str,
    parameter_token: str,
    *,
    parameter_password: str,
) -> str:
    try:
        return deobfuscate_bytes(
            token,
            password,
            parameter_token,
            parameter_password=parameter_password,
        ).decode("utf-8")
    except UnicodeDecodeError as error:
        raise InvalidToken("El resultado no es texto UTF-8 válido") from error


def _read_limited(path: Path, limit: int) -> bytes:
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path} supera el límite de {limit} bytes")
    return data


def _write_outputs(
    source: Path,
    outputs: list[tuple[Path, bytes]],
    force: bool,
) -> None:
    source = source.resolve()
    destinations: list[Path] = []
    for destination, _ in outputs:
        if destination.is_symlink():
            raise ValueError("No se escribirá a través de un enlace simbólico")
        destination = destination.resolve()
        if destination == source:
            raise ValueError("La entrada y salida deben ser archivos distintos")
        if destination in destinations:
            raise ValueError("Cada canal debe escribirse en un archivo distinto")
        if destination.exists() and not destination.is_file():
            raise ValueError(f"La salida no es un archivo: {destination}")
        if destination.exists() and not force:
            raise FileExistsError(f"Ya existe {destination}; usa --force para reemplazarlo")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destinations.append(destination)

    staged: list[tuple[Path, Path]] = []
    installed: list[Path] = []
    backups: dict[Path, Path] = {}
    try:
        for (_, data), destination in zip(outputs, destinations):
            descriptor, temporary_name = tempfile.mkstemp(
                prefix=".pie-obf-", dir=destination.parent
            )
            temporary = Path(temporary_name)
            staged.append((temporary, destination))
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
        if force:
            for destination in destinations:
                if destination.exists():
                    descriptor, backup_name = tempfile.mkstemp(
                        prefix=".pie-obf-backup-", dir=destination.parent
                    )
                    os.close(descriptor)
                    backup = Path(backup_name)
                    backup.unlink()
                    os.replace(destination, backup)
                    backups[destination] = backup
            for temporary, destination in staged:
                os.replace(temporary, destination)
                installed.append(destination)
        else:
            try:
                for temporary, destination in staged:
                    os.link(temporary, destination)
                    installed.append(destination)
            except OSError:
                for destination in installed:
                    destination.unlink()
                installed.clear()
                raise
    except OSError:
        for destination in installed:
            if destination.exists():
                destination.unlink()
        for destination, backup in backups.items():
            if backup.exists():
                os.replace(backup, destination)
        raise
    else:
        for backup in backups.values():
            backup.unlink()
    finally:
        for temporary, _ in staged:
            if temporary.exists():
                temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Ofuscación didáctica reversible inspirada en π y e (no cifra)"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    obfuscate_parser = commands.add_parser(
        "obfuscate", help="Ofuscar un archivo y crear sidecar cifrado"
    )
    obfuscate_parser.add_argument("input", type=Path)
    obfuscate_parser.add_argument("output", type=Path)
    obfuscate_parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    obfuscate_parser.add_argument(
        "--params-output",
        type=Path,
        help="sidecar del seed (por defecto: <salida>.pieparams)",
    )
    obfuscate_parser.add_argument("--force", action="store_true")
    deobfuscate_parser = commands.add_parser(
        "deobfuscate", help="Revertir la ofuscación"
    )
    deobfuscate_parser.add_argument("input", type=Path)
    deobfuscate_parser.add_argument("output", type=Path)
    deobfuscate_parser.add_argument(
        "--params-input",
        type=Path,
        help="sidecar del seed (por defecto: <entrada>.pieparams)",
    )
    deobfuscate_parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.command == "obfuscate":
            password = getpass.getpass("Clave de ofuscación: ")
            parameter_password = getpass.getpass(
                "Clave distinta del canal de parámetros: "
            )
            config = ObfuscationConfig(seed=args.seed)
            plaintext = _read_limited(args.input, MAX_INPUT_BYTES)
            data_token, parameter_token = obfuscate_bytes(
                plaintext,
                password,
                config,
                parameter_password=parameter_password,
            )
            parameter_path = args.params_output or Path(f"{args.output}.pieparams")
            _write_outputs(
                args.input,
                [
                    (args.output, data_token.encode("ascii")),
                    (parameter_path, parameter_token.encode("ascii")),
                ],
                args.force,
            )
        else:
            token = _read_limited(args.input, MAX_TOKEN_BYTES).decode("ascii")
            header, _, _ = _parse_data_token(token)
            password = getpass.getpass("Clave de ofuscación: ")
            parameter_path = args.params_input or Path(f"{args.input}.pieparams")
            parameter_token = _read_limited(
                parameter_path, MAX_PARAMETER_TOKEN_BYTES
            ).decode("ascii")
            parameter_password = getpass.getpass(
                "Clave del canal de parámetros: "
            )
            result = deobfuscate_bytes(
                token,
                password,
                parameter_token,
                parameter_password=parameter_password,
            )
            _write_outputs(
                args.input, [(args.output, result)], args.force
            )
    except (OSError, ValueError, TypeError, AESSIVError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"Archivo procesado: {args.output}")
    if args.command == "obfuscate":
        print(f"Sidecar de parámetros: {parameter_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
