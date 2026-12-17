#!/usr/bin/env python3
"""Deterministic AES-SIV encryption with an optional geometric demo layer."""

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

from aes_siv import AESSIVAuthenticationError, AESSIVError, OpenSSLAESSIV, OpenSSLUnavailable

TOKEN_PREFIX = "GEOM3."
PARAMETER_PREFIX = "GEOMPARAM1."
TOKEN_VERSION = 3
TOKEN_MODE = "AES-256-SIV"
DEFAULT_WIDTH = 32
DEFAULT_ROUNDS = 6
DEFAULT_KDF_ITERATIONS = 600_000
MIN_KDF_ITERATIONS = 100_000
MAX_KDF_ITERATIONS = 2_000_000
MAX_WIDTH = 4096
MAX_ROUNDS = 64
MAX_PLAINTEXT_BYTES = 8 * 1024 * 1024
MAX_TRANSFORM_WORK = 64 * 1024 * 1024
MAX_TOKEN_BYTES = (MAX_PLAINTEXT_BYTES * 2) + 32_768
MAX_PASSWORD_BYTES = 1024
_KDF_SALT = b"VMA-Geometric-Cipher-Lab-v3\x00"
_DATA_AAD_DOMAIN = b"VMA-Geometric-Cipher-Lab-Data-Channel-v3\x00"
_PARAMETER_AAD_DOMAIN = b"VMA-Geometric-Cipher-Lab-Parameter-Channel-v3\x00"
_GEOMETRY_DOMAIN = b"VMA-Geometric-Cipher-Lab-Geometry-v3\x00"
_NO_GEOMETRY_FRAME = b"\x00"
MAX_PARAMETER_TOKEN_BYTES = 16_384


class InvalidToken(ValueError):
    """Raised when a token is malformed, altered, or made with another key."""


@dataclass(frozen=True)
class GeometryConfig:
    """Toroidal transform parameters, sealed in the separate geometry sidecar."""

    width: int = DEFAULT_WIDTH
    rounds: int = DEFAULT_ROUNDS
    seed: int = 0
    kdf_iterations: int = DEFAULT_KDF_ITERATIONS

    def __post_init__(self) -> None:
        if type(self.width) is not int or not 1 <= self.width <= MAX_WIDTH:
            raise ValueError(f"width debe estar entre 1 y {MAX_WIDTH}")
        if type(self.rounds) is not int or not 1 <= self.rounds <= MAX_ROUNDS:
            raise ValueError(f"rounds debe estar entre 1 y {MAX_ROUNDS}")
        if type(self.seed) is not int or not 0 <= self.seed < (1 << 64):
            raise ValueError("seed debe ser un entero sin signo de 64 bits")
        if (
            type(self.kdf_iterations) is not int
            or not MIN_KDF_ITERATIONS <= self.kdf_iterations <= MAX_KDF_ITERATIONS
        ):
            raise ValueError(
                f"kdf_iterations debe estar entre {MIN_KDF_ITERATIONS} "
                f"y {MAX_KDF_ITERATIONS}"
            )


def _password_bytes(password: str) -> bytes:
    if not isinstance(password, str) or not password:
        raise ValueError("La clave debe ser texto no vacío")
    encoded = password.encode("utf-8")
    if len(encoded) > MAX_PASSWORD_BYTES:
        raise ValueError(f"La clave no puede superar {MAX_PASSWORD_BYTES} bytes UTF-8")
    return encoded


def _derive_master_key(password: str, kdf_iterations: int) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        _password_bytes(password),
        _KDF_SALT,
        kdf_iterations,
        dklen=64,
    )


def _round_parameters(
    geometry_key: bytes,
    round_index: int,
    width: int,
    height: int,
) -> tuple[int, int, int, int, int, int, int, int]:
    message = _GEOMETRY_DOMAIN + struct.pack(">III", round_index, width, height)
    material = hmac.new(geometry_key, message, hashlib.sha256).digest()
    shear_x = int.from_bytes(material[0:4], "big") % width
    shear_y = int.from_bytes(material[4:8], "big") % height
    shift_x = int.from_bytes(material[8:12], "big") % width
    shift_y = int.from_bytes(material[12:16], "big") % height
    multiplier = material[16] | 1
    add_x, add_y, add_constant = material[17:20]
    return (
        shear_x,
        shear_y,
        shift_x,
        shift_y,
        multiplier,
        add_x,
        add_y,
        add_constant,
    )


def _transform_round(
    cells: bytes,
    width: int,
    height: int,
    parameters: tuple[int, int, int, int, int, int, int, int],
) -> bytes:
    shear_x, shear_y, shift_x, shift_y, multiplier, add_x, add_y, add_constant = parameters
    output = bytearray(len(cells))
    for y in range(height):
        row_offset = y * width
        for x in range(width):
            x1 = (x + shear_x * y + shift_x) % width
            y1 = (y + shear_y * x1 + shift_y) % height
            value_shift = (add_x * x + add_y * y + add_constant) & 0xFF
            value = (multiplier * (cells[row_offset + x] + value_shift)) & 0xFF
            output[y1 * width + x1] = value
    return bytes(output)


def _inverse_round(
    cells: bytes,
    width: int,
    height: int,
    parameters: tuple[int, int, int, int, int, int, int, int],
) -> bytes:
    shear_x, shear_y, shift_x, shift_y, multiplier, add_x, add_y, add_constant = parameters
    inverse_multiplier = pow(multiplier, -1, 256)
    output = bytearray(len(cells))
    for y1 in range(height):
        row_offset = y1 * width
        for x1 in range(width):
            y = (y1 - shear_y * x1 - shift_y) % height
            x = (x1 - shear_x * y - shift_x) % width
            value_shift = (add_x * x + add_y * y + add_constant) & 0xFF
            value = (inverse_multiplier * cells[row_offset + x1] - value_shift) & 0xFF
            output[y * width + x] = value
    return bytes(output)


def _grid_dimensions(length: int, width: int) -> tuple[int, int]:
    height = max(1, (length + width - 1) // width)
    cells = width * height
    if cells > MAX_PLAINTEXT_BYTES + MAX_WIDTH:
        raise ValueError("El tamaño del tablero supera el límite permitido")
    return width, height


def _validate_work(length: int, config: GeometryConfig) -> tuple[int, int]:
    width, height = _grid_dimensions(length, config.width)
    if width * height * config.rounds > MAX_TRANSFORM_WORK:
        raise ValueError("La combinación de tamaño y rondas supera el límite de trabajo")
    return width, height


def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("ascii")


def _b64encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii")


def _b64decode(text: str) -> bytes:
    try:
        return base64.b64decode(text.encode("ascii"), altchars=b"-_", validate=True)
    except (UnicodeEncodeError, binascii.Error, ValueError) as error:
        raise InvalidToken("Base64 no válido en el token") from error


def _geometry_key(master_key: bytes, seed: int) -> bytes:
    return hmac.new(
        master_key,
        b"geometry-transform-v3" + struct.pack(">Q", seed),
        hashlib.sha256,
    ).digest()


def _transform_geometry(
    cells: bytes,
    config: GeometryConfig,
    geometry_key: bytes,
    width: int,
    height: int,
) -> bytes:
    for round_index in range(config.rounds):
        parameters = _round_parameters(geometry_key, round_index, width, height)
        cells = _transform_round(cells, width, height, parameters)
    return cells


def _inverse_geometry(
    cells: bytes,
    config: GeometryConfig,
    geometry_key: bytes,
    width: int,
    height: int,
) -> bytes:
    for round_index in reversed(range(config.rounds)):
        parameters = _round_parameters(geometry_key, round_index, width, height)
        cells = _inverse_round(cells, width, height, parameters)
    return cells


def geometric_demo_transform(
    plaintext: bytes,
    password: str,
    config: GeometryConfig = GeometryConfig(),
) -> tuple[bytes, int]:
    """Return unauthenticated geometric output and its original length for teaching."""
    if not isinstance(plaintext, bytes):
        raise TypeError("plaintext debe ser bytes")
    if len(plaintext) > MAX_PLAINTEXT_BYTES:
        raise ValueError(f"El límite didáctico es {MAX_PLAINTEXT_BYTES} bytes")
    width, height = _validate_work(len(plaintext), config)
    cells = plaintext.ljust(width * height, b"\x00")
    transformed = _transform_geometry(
        cells,
        config,
        _geometry_key(
            _derive_master_key(password, config.kdf_iterations), config.seed
        ),
        width,
        height,
    )
    return transformed, len(plaintext)


def geometric_demo_inverse(
    transformed: bytes,
    password: str,
    original_length: int,
    config: GeometryConfig = GeometryConfig(),
) -> bytes:
    """Reverse demo output; this function provides no authentication."""
    if not isinstance(transformed, bytes):
        raise TypeError("transformed debe ser bytes")
    if type(original_length) is not int or not 0 <= original_length <= MAX_PLAINTEXT_BYTES:
        raise ValueError("Longitud original no válida")
    width, height = _validate_work(original_length, config)
    if len(transformed) != width * height:
        raise ValueError("El tamaño transformado no coincide con la longitud original")
    cells = _inverse_geometry(
        transformed,
        config,
        _geometry_key(
            _derive_master_key(password, config.kdf_iterations), config.seed
        ),
        width,
        height,
    )
    return cells[:original_length]


def encrypt_bytes(
    plaintext: bytes,
    password: str,
    config: GeometryConfig = GeometryConfig(),
    *,
    geometry: bool = True,
    geometry_password: str | None = None,
) -> tuple[str, str | None]:
    """Return a data token and, when enabled, a separately sealed geometry sidecar."""
    if not isinstance(plaintext, bytes):
        raise TypeError("plaintext debe ser bytes")
    if type(geometry) is not bool:
        raise TypeError("geometry debe ser bool")
    if len(plaintext) > MAX_PLAINTEXT_BYTES:
        raise ValueError(f"El límite didáctico es {MAX_PLAINTEXT_BYTES} bytes")
    if not isinstance(config, GeometryConfig):
        raise TypeError("config debe ser GeometryConfig")

    if geometry:
        if geometry_password is None:
            raise ValueError("Se necesita una clave distinta para el canal geométrico")
        data_password_bytes = _password_bytes(password)
        parameter_password_bytes = _password_bytes(geometry_password)
        if hmac.compare_digest(data_password_bytes, parameter_password_bytes):
            raise ValueError("La clave del canal geométrico debe ser distinta")
        geometry_key = _derive_master_key(geometry_password, config.kdf_iterations)
        width, height = _validate_work(len(plaintext), config)
        transformed = _transform_geometry(
            plaintext.ljust(width * height, b"\x00"),
            config,
            _geometry_key(geometry_key, config.seed),
            width,
            height,
        )
        parameter_header: dict[str, Any] = {
            "version": TOKEN_VERSION,
            "kdf_iterations": config.kdf_iterations,
            "length": len(plaintext),
        }
        parameter_aad = _PARAMETER_AAD_DOMAIN + _canonical_json(parameter_header)
        parameter_plaintext = _canonical_json({
            "width": config.width,
            "rounds": config.rounds,
            "seed": config.seed,
        })
        with OpenSSLAESSIV("AES-256-SIV") as cipher:
            parameter_ciphertext, parameter_tag = cipher.encrypt(
                geometry_key, parameter_aad, parameter_plaintext
            )
        parameter_envelope = {
            "header": parameter_header,
            "ciphertext": _b64encode(parameter_ciphertext),
            "tag": _b64encode(parameter_tag),
        }
        parameter_token = PARAMETER_PREFIX + _b64encode(
            _canonical_json(parameter_envelope)
        )
        parameter_digest = hashlib.sha256(
            parameter_token.encode("ascii")
        ).hexdigest()
    else:
        if geometry_password is not None:
            raise ValueError("No se usa clave geométrica con --no-geometry")
        transformed = _NO_GEOMETRY_FRAME + plaintext
        parameter_token = None
        parameter_digest = None

    data_key = _derive_master_key(password, config.kdf_iterations)
    header: dict[str, Any] = {
        "version": TOKEN_VERSION,
        "mode": TOKEN_MODE,
        "geometry": geometry,
        "kdf_iterations": config.kdf_iterations,
        "length": len(plaintext),
        "parameters_digest": parameter_digest,
    }
    associated_data = _DATA_AAD_DOMAIN + _canonical_json(header)
    with OpenSSLAESSIV("AES-256-SIV") as cipher:
        ciphertext, tag = cipher.encrypt(data_key, associated_data, transformed)
    envelope = {
        "header": header,
        "ciphertext": _b64encode(ciphertext),
        "tag": _b64encode(tag),
    }
    data_token = TOKEN_PREFIX + _b64encode(_canonical_json(envelope))
    return data_token, parameter_token


def _decode_envelope(token: str, prefix: str, limit: int) -> dict[str, Any]:
    if not isinstance(token, str) or not token.startswith(prefix):
        raise InvalidToken("Prefijo de token desconocido")
    if len(token) > limit:
        raise InvalidToken("Token demasiado grande")
    raw = _b64decode(token[len(prefix):])
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise InvalidToken("Contenido JSON no válido") from error
    if not isinstance(value, dict):
        raise InvalidToken("Sobre de token no válido")
    return value


def _decode_tag(value: Any) -> bytes:
    if not isinstance(value, str):
        raise InvalidToken("Etiqueta AES-SIV no válida")
    tag = _b64decode(value)
    if len(tag) != 16:
        raise InvalidToken("Etiqueta AES-SIV no válida")
    return tag


def _parse_data_token(token: str) -> tuple[dict[str, Any], bytes, bytes]:
    envelope = _decode_envelope(token, TOKEN_PREFIX, MAX_TOKEN_BYTES)
    if set(envelope) != {"header", "ciphertext", "tag"}:
        raise InvalidToken("Sobre de token no válido")
    header = envelope["header"]
    if not isinstance(header, dict) or set(header) != {
        "version", "mode", "geometry", "kdf_iterations", "length",
        "parameters_digest",
    }:
        raise InvalidToken("Cabecera de token no válida")
    if type(header["version"]) is not int or header["version"] != TOKEN_VERSION:
        raise InvalidToken("Versión de token no compatible")
    if header["mode"] != TOKEN_MODE:
        raise InvalidToken("Modo de cifrado no compatible")
    if type(header["geometry"]) is not bool:
        raise InvalidToken("Indicador geométrico no válido")
    if type(header["kdf_iterations"]) is not int:
        raise InvalidToken("Coste PBKDF2 no válido")
    try:
        GeometryConfig(kdf_iterations=header["kdf_iterations"])
    except ValueError as error:
        raise InvalidToken("Coste PBKDF2 no válido") from error
    if type(header["length"]) is not int or not 0 <= header["length"] <= MAX_PLAINTEXT_BYTES:
        raise InvalidToken("Longitud de texto no válida")
    digest = header["parameters_digest"]
    if header["geometry"]:
        if not isinstance(digest, str) or len(digest) != 64:
            raise InvalidToken("Digest del canal geométrico no válido")
        try:
            bytes.fromhex(digest)
        except ValueError as error:
            raise InvalidToken("Digest del canal geométrico no válido") from error
    elif digest is not None:
        raise InvalidToken("No se esperaba un canal geométrico")
    if not isinstance(envelope["ciphertext"], str):
        raise InvalidToken("Campo ciphertext no válido")
    ciphertext = _b64decode(envelope["ciphertext"])
    if len(ciphertext) > MAX_PLAINTEXT_BYTES + MAX_WIDTH:
        raise InvalidToken("Ciphertext supera el límite permitido")
    if not header["geometry"] and len(ciphertext) != header["length"] + 1:
        raise InvalidToken("Longitud de ciphertext incoherente")
    return header, ciphertext, _decode_tag(envelope["tag"])


def _parse_parameter_token(
    token: str,
    kdf_iterations: int,
    plaintext_length: int,
) -> tuple[dict[str, Any], bytes, bytes]:
    envelope = _decode_envelope(token, PARAMETER_PREFIX, MAX_PARAMETER_TOKEN_BYTES)
    if set(envelope) != {"header", "ciphertext", "tag"}:
        raise InvalidToken("Sobre de parámetros geométricos no válido")
    header = envelope["header"]
    if not isinstance(header, dict) or set(header) != {
        "version", "kdf_iterations", "length",
    }:
        raise InvalidToken("Cabecera del canal geométrico no válida")
    if (
        type(header["version"]) is not int
        or header["version"] != TOKEN_VERSION
        or type(header["kdf_iterations"]) is not int
        or header["kdf_iterations"] != kdf_iterations
        or type(header["length"]) is not int
        or header["length"] != plaintext_length
    ):
        raise InvalidToken("El canal geométrico no corresponde a este ciphertext")
    if not isinstance(envelope["ciphertext"], str):
        raise InvalidToken("Ciphertext geométrico no válido")
    return (
        header,
        _b64decode(envelope["ciphertext"]),
        _decode_tag(envelope["tag"]),
    )


def decrypt_bytes(
    token: str,
    password: str,
    geometry_parameters: str | None = None,
    *,
    geometry_password: str | None = None,
) -> bytes:
    """Authenticate and decrypt data plus its separately encrypted geometry channel."""
    header, ciphertext, tag = _parse_data_token(token)
    has_geometry = header["geometry"]
    config = None
    geometry_key = None
    if has_geometry:
        if geometry_parameters is None or geometry_password is None:
            raise InvalidToken(
                "Se necesitan el sidecar y la clave del canal geométrico"
            )
        if not isinstance(geometry_parameters, str):
            raise InvalidToken("Sidecar geométrico no válido")
        try:
            parameter_bytes = geometry_parameters.encode("ascii")
        except UnicodeEncodeError as error:
            raise InvalidToken("Sidecar geométrico no válido") from error
        actual_digest = hashlib.sha256(parameter_bytes).hexdigest()
        if not hmac.compare_digest(actual_digest, header["parameters_digest"]):
            raise InvalidToken("El sidecar geométrico no corresponde a este ciphertext")
        parameter_header, parameter_ciphertext, parameter_tag = _parse_parameter_token(
            geometry_parameters,
            header["kdf_iterations"],
            header["length"],
        )
        geometry_key = _derive_master_key(
            geometry_password, header["kdf_iterations"]
        )
        parameter_aad = (
            _PARAMETER_AAD_DOMAIN + _canonical_json(parameter_header)
        )
        try:
            with OpenSSLAESSIV("AES-256-SIV") as cipher:
                parameter_plaintext = cipher.decrypt(
                    geometry_key,
                    parameter_aad,
                    parameter_ciphertext,
                    parameter_tag,
                )
        except AESSIVAuthenticationError as error:
            raise InvalidToken(
                "Clave del canal geométrico incorrecta o sidecar alterado"
            ) from error
        try:
            parameters = json.loads(parameter_plaintext.decode("ascii"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise InvalidToken("Parámetros geométricos descifrados no válidos") from error
        if not isinstance(parameters, dict) or set(parameters) != {
            "width", "rounds", "seed",
        }:
            raise InvalidToken("Parámetros geométricos descifrados no válidos")
        try:
            config = GeometryConfig(
                width=parameters["width"],
                rounds=parameters["rounds"],
                seed=parameters["seed"],
                kdf_iterations=header["kdf_iterations"],
            )
            width, height = _validate_work(header["length"], config)
        except (TypeError, ValueError) as error:
            raise InvalidToken("Parámetros o coste geométrico no válidos") from error
        if len(ciphertext) != width * height:
            raise InvalidToken("Longitud geométrica de ciphertext incoherente")
    elif geometry_parameters is not None or geometry_password is not None:
        raise InvalidToken("Este ciphertext no usa canal geométrico")

    data_key = _derive_master_key(password, header["kdf_iterations"])
    associated_data = _DATA_AAD_DOMAIN + _canonical_json(header)
    try:
        with OpenSSLAESSIV("AES-256-SIV") as cipher:
            transformed = cipher.decrypt(data_key, associated_data, ciphertext, tag)
    except AESSIVAuthenticationError as error:
        raise InvalidToken("Clave incorrecta o token alterado") from error
    if has_geometry:
        if config is None or geometry_key is None:
            raise InvalidToken("Falta configuración autenticada del canal geométrico")
        width, height = _grid_dimensions(header["length"], config.width)
        cells = _inverse_geometry(
            transformed,
            config,
            _geometry_key(geometry_key, config.seed),
            width,
            height,
        )
        return cells[:header["length"]]
    if not transformed.startswith(_NO_GEOMETRY_FRAME):
        raise InvalidToken("Marco interno no válido")
    return transformed[len(_NO_GEOMETRY_FRAME):]


def encrypt_text(
    text: str,
    password: str,
    config: GeometryConfig = GeometryConfig(),
    *,
    geometry: bool = True,
    geometry_password: str | None = None,
) -> tuple[str, str | None]:
    if not isinstance(text, str):
        raise TypeError("text debe ser str")
    return encrypt_bytes(
        text.encode("utf-8"),
        password,
        config,
        geometry=geometry,
        geometry_password=geometry_password,
    )


def decrypt_text(
    token: str,
    password: str,
    geometry_parameters: str | None = None,
    *,
    geometry_password: str | None = None,
) -> str:
    try:
        return decrypt_bytes(
            token,
            password,
            geometry_parameters,
            geometry_password=geometry_password,
        ).decode("utf-8")
    except UnicodeDecodeError as error:
        raise InvalidToken("El contenido no es texto UTF-8 válido") from error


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
        if source == destination:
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
    backups: dict[Path, Path] = {}
    installed: list[Path] = []
    try:
        for (_, data), destination in zip(outputs, destinations):
            descriptor, temporary_name = tempfile.mkstemp(
                prefix=".geom-", dir=destination.parent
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
                        prefix=".geom-backup-", dir=destination.parent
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


def _read_limited(path: Path, limit: int) -> bytes:
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path} supera el límite de {limit} bytes")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cifrado AES-256-SIV con canal geométrico cifrado por separado"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    encrypt_parser = commands.add_parser(
        "encrypt", help="Cifrar un archivo y crear el sidecar geométrico"
    )
    encrypt_parser.add_argument("input", type=Path)
    encrypt_parser.add_argument("output", type=Path)
    encrypt_parser.add_argument("--width", type=int, default=DEFAULT_WIDTH)
    encrypt_parser.add_argument("--rounds", type=int, default=DEFAULT_ROUNDS)
    encrypt_parser.add_argument("--seed", type=int, default=0)
    encrypt_parser.add_argument("--kdf-iterations", type=int, default=DEFAULT_KDF_ITERATIONS)
    encrypt_parser.add_argument(
        "--geometry",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="incluir la transformación geométrica reversible (por defecto: sí)",
    )
    encrypt_parser.add_argument(
        "--params-output",
        type=Path,
        help="archivo sidecar para el canal geométrico (por defecto: <salida>.geomparams)",
    )
    encrypt_parser.add_argument("--force", action="store_true")
    decrypt_parser = commands.add_parser("decrypt", help="Descifrar un token de prueba")
    decrypt_parser.add_argument("input", type=Path)
    decrypt_parser.add_argument("output", type=Path)
    decrypt_parser.add_argument(
        "--params-input",
        type=Path,
        help="sidecar del canal geométrico (por defecto: <entrada>.geomparams)",
    )
    decrypt_parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.command == "encrypt":
            password = getpass.getpass("Clave del ciphertext: ")
            geometry_password = (
                getpass.getpass("Clave distinta del canal geométrico: ")
                if args.geometry
                else None
            )
            config = GeometryConfig(
                width=args.width,
                rounds=args.rounds,
                seed=args.seed,
                kdf_iterations=args.kdf_iterations,
            )
            plaintext = _read_limited(args.input, MAX_PLAINTEXT_BYTES)
            data_token, parameter_token = encrypt_bytes(
                plaintext,
                password,
                config,
                geometry=args.geometry,
                geometry_password=geometry_password,
            )
            outputs = [(args.output, data_token.encode("ascii"))]
            if parameter_token is not None:
                parameter_path = args.params_output or Path(
                    f"{args.output}.geomparams"
                )
                outputs.append((parameter_path, parameter_token.encode("ascii")))
            elif args.params_output is not None:
                raise ValueError("--params-output requiere geometría activada")
            _write_outputs(args.input, outputs, args.force)
        else:
            token = _read_limited(args.input, MAX_TOKEN_BYTES).decode("ascii")
            header, _, _ = _parse_data_token(token)
            password = getpass.getpass("Clave del ciphertext: ")
            parameter_token = None
            geometry_password = None
            if header["geometry"]:
                parameter_path = args.params_input or Path(
                    f"{args.input}.geomparams"
                )
                parameter_token = _read_limited(
                    parameter_path, MAX_PARAMETER_TOKEN_BYTES
                ).decode("ascii")
                geometry_password = getpass.getpass(
                    "Clave del canal geométrico: "
                )
            elif args.params_input is not None:
                raise ValueError("--params-input no se usa en un token sin geometría")
            plaintext = decrypt_bytes(
                token,
                password,
                parameter_token,
                geometry_password=geometry_password,
            )
            _write_outputs(args.input, [(args.output, plaintext)], args.force)
    except (
        OSError,
        ValueError,
        TypeError,
        AESSIVError,
        OpenSSLUnavailable,
    ) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"Archivo procesado: {args.output}")
    if args.command == "encrypt" and parameter_token is not None:
        print(f"Sidecar geométrico: {parameter_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
