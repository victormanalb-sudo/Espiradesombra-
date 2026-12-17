import base64
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from aes_siv import AESSIVAuthenticationError, OpenSSLAESSIV
from geometric_cipher import (
    InvalidToken,
    GeometryConfig,
    _inverse_round,
    _round_parameters,
    _transform_round,
    _validate_work,
    decrypt_bytes,
    decrypt_text,
    encrypt_bytes,
    encrypt_text,
    geometric_demo_inverse,
    geometric_demo_transform,
    main,
    _write_outputs,
)


TEST_CONFIG = GeometryConfig(kdf_iterations=100_000)
GEOMETRY_PASSWORD = "separate geometry-channel password"


def encrypt_bundle(
    plaintext: bytes,
    password: str,
    config: GeometryConfig = TEST_CONFIG,
    *,
    geometry: bool = True,
) -> tuple[str, str | None]:
    return encrypt_bytes(
        plaintext,
        password,
        config,
        geometry=geometry,
        geometry_password=GEOMETRY_PASSWORD if geometry else None,
    )


def decrypt_bundle(
    bundle: tuple[str, str | None],
    password: str,
) -> bytes:
    data_token, parameter_token = bundle
    return decrypt_bytes(
        data_token,
        password,
        parameter_token,
        geometry_password=GEOMETRY_PASSWORD if parameter_token is not None else None,
    )


class GeometricCipherTests(unittest.TestCase):
    def test_aes128_siv_matches_rfc5297_vector(self) -> None:
        key = bytes.fromhex(
            "fffefdfcfbfaf9f8f7f6f5f4f3f2f1f0"
            "f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff"
        )
        aad = bytes.fromhex("101112131415161718191a1b1c1d1e1f2021222324252627")
        plaintext = bytes.fromhex("112233445566778899aabbccddee")
        with OpenSSLAESSIV("AES-128-SIV") as cipher:
            ciphertext, tag = cipher.encrypt(key, aad, plaintext)
            self.assertEqual(ciphertext.hex(), "40c02b9690c4dc04daef7f6afe5c")
            self.assertEqual(tag.hex(), "85632d07c6e8f37f950acd320a2ecc93")
            self.assertEqual(cipher.decrypt(key, aad, ciphertext, tag), plaintext)
            with self.assertRaises(AESSIVAuthenticationError):
                cipher.decrypt(key, aad, ciphertext, bytes(16))

    def test_aes256_siv_matches_openssl_vector(self) -> None:
        key = bytes.fromhex(
            "fffefdfcfbfaf9f8f7f6f5f4f3f2f1f0"
            "f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff"
            "f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff"
            "fffefdfcfbfaf9f8f7f6f5f4f3f2f1f0"
        )
        aad = bytes.fromhex("101112131415161718191a1b1c1d1e1f2021222324252627")
        plaintext = bytes.fromhex("112233445566778899aabbccddee")
        with OpenSSLAESSIV("AES-256-SIV") as cipher:
            ciphertext, tag = cipher.encrypt(key, aad, plaintext)
            self.assertEqual(ciphertext.hex(), "f3b05a55498ec2552690b89810e4")
            self.assertEqual(tag.hex(), "724dfb2eaf94dbb19b0ba3a299a0801e")
            self.assertEqual(cipher.decrypt(key, aad, ciphertext, tag), plaintext)

    def test_round_transform_is_exactly_invertible(self) -> None:
        width, height = 7, 5
        cells = bytes(range(width * height))
        params = (3, 2, 4, 1, 7, 5, 11, 101)

        encrypted = _transform_round(cells, width, height, params)

        self.assertNotEqual(encrypted, cells)
        self.assertEqual(_inverse_round(encrypted, width, height, params), cells)

    def test_derived_rounds_are_invertible_for_small_tori(self) -> None:
        geometry_key = b"test-only geometry derivation key"
        for width in range(1, 9):
            for height in range(1, 7):
                cells = bytes((index * 37) & 0xFF for index in range(width * height))
                params = _round_parameters(geometry_key, 4, width, height)
                encrypted = _transform_round(cells, width, height, params)
                with self.subTest(width=width, height=height):
                    self.assertEqual(_inverse_round(encrypted, width, height, params), cells)

    def test_round_trip_empty_binary_and_all_byte_values(self) -> None:
        samples = (
            b"",
            b"\x00",
            b"VMA / 33x1 \xf0\x9f\x94\xb7",
            bytes(range(256)),
            bytes(range(256)) * 5 + b"partial row",
        )
        configs = (
            GeometryConfig(width=1, rounds=1, seed=0, kdf_iterations=100_000),
            GeometryConfig(width=7, rounds=3, seed=42, kdf_iterations=100_000),
            GeometryConfig(width=32, rounds=8, seed=2**64 - 1, kdf_iterations=100_000),
        )
        for index, sample in enumerate(samples):
            config = configs[index % len(configs)]
            with self.subTest(length=len(sample), config=config):
                bundle = encrypt_bundle(sample, "clave de prueba", config)
                self.assertEqual(decrypt_bundle(bundle, "clave de prueba"), sample)

    def test_text_round_trip_and_deterministic_token(self) -> None:
        text = "π / 33×1 — texto con acentos y emoji 🔐"

        first = encrypt_text(
            text,
            "clave fuerte para demo",
            TEST_CONFIG,
            geometry_password=GEOMETRY_PASSWORD,
        )
        second = encrypt_text(
            text,
            "clave fuerte para demo",
            TEST_CONFIG,
            geometry_password=GEOMETRY_PASSWORD,
        )

        self.assertEqual(first, second)
        self.assertEqual(
            decrypt_text(
                first[0],
                "clave fuerte para demo",
                first[1],
                geometry_password=GEOMETRY_PASSWORD,
            ),
            text,
        )

    def test_aes256_siv_round_trip_without_demo_geometry(self) -> None:
        for plaintext in (b"", bytes(range(256)) + b"\x00binary"):
            with self.subTest(length=len(plaintext)):
                bundle = encrypt_bundle(
                    plaintext, "clave fuerte", TEST_CONFIG, geometry=False
                )
                self.assertIsNone(bundle[1])
                self.assertEqual(decrypt_bundle(bundle, "clave fuerte"), plaintext)
                self.assertEqual(
                    bundle,
                    encrypt_bundle(
                        plaintext, "clave fuerte", TEST_CONFIG, geometry=False
                    ),
                )

    def test_geometry_demo_is_separately_reversible(self) -> None:
        plaintext = b"geometria didactica\x00\xf0"
        transformed, original_length = geometric_demo_transform(
            plaintext, "demo key", TEST_CONFIG
        )
        self.assertNotEqual(transformed[:len(plaintext)], plaintext)
        self.assertEqual(
            geometric_demo_inverse(
                transformed, "demo key", original_length, TEST_CONFIG
            ),
            plaintext,
        )

    def test_public_parameters_change_output_but_remain_reversible(self) -> None:
        plaintext = b"same input"
        variants = (
            GeometryConfig(width=8, rounds=2, seed=0, kdf_iterations=100_000),
            GeometryConfig(width=9, rounds=2, seed=0, kdf_iterations=100_000),
            GeometryConfig(width=8, rounds=3, seed=0, kdf_iterations=100_000),
            GeometryConfig(width=8, rounds=2, seed=1, kdf_iterations=100_000),
        )
        tokens = [encrypt_bundle(plaintext, "same key", config) for config in variants]

        self.assertEqual(len(set(tokens)), len(tokens))
        for token in tokens:
            self.assertEqual(decrypt_bundle(token, "same key"), plaintext)

    def test_wrong_password_and_modified_tag_are_rejected(self) -> None:
        token, parameters = encrypt_bundle(
            b"authenticated test", "correct password", TEST_CONFIG
        )
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                token,
                "wrong password",
                parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )

        prefix, encoded = token.split(".", 1)
        envelope = json.loads(base64.urlsafe_b64decode(encoded))
        ciphertext = bytearray(base64.urlsafe_b64decode(envelope["ciphertext"]))
        ciphertext[0] ^= 1
        envelope["ciphertext"] = base64.urlsafe_b64encode(ciphertext).decode("ascii")
        altered_payload = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                altered_payload,
                "correct password",
                parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )

        tag = envelope["tag"]
        envelope["tag"] = ("0" if tag[0] != "0" else "1") + tag[1:]
        changed = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                changed,
                "correct password",
                parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )

        header_envelope = json.loads(base64.urlsafe_b64decode(encoded))
        header_envelope["header"]["kdf_iterations"] += 1
        changed_header = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(header_envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                changed_header,
                "correct password",
                parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )

    def test_geometry_parameters_use_separate_authenticated_sidecar(self) -> None:
        token, parameters = encrypt_bundle(
            b"separate channels", "data password", TEST_CONFIG
        )
        self.assertTrue(token.startswith("GEOM3."))
        self.assertIsNotNone(parameters)
        self.assertTrue(parameters.startswith("GEOMPARAM1."))
        header = json.loads(base64.urlsafe_b64decode(token.split(".", 1)[1]))["header"]
        self.assertNotIn("width", header)
        self.assertNotIn("rounds", header)
        self.assertNotIn("seed", header)
        self.assertEqual(decrypt_bundle((token, parameters), "data password"), b"separate channels")
        with self.assertRaises(InvalidToken):
            decrypt_bytes(token, "data password")
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                token,
                "data password",
                parameters,
                geometry_password="wrong geometry password",
            )
        altered_parameters = parameters[:-1] + (
            "A" if parameters[-1] != "A" else "B"
        )
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                token,
                "data password",
                altered_parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )
        _, other_parameters = encrypt_bundle(
            b"separate channels",
            "data password",
            GeometryConfig(width=TEST_CONFIG.width, rounds=TEST_CONFIG.rounds,
                           seed=TEST_CONFIG.seed + 1,
                           kdf_iterations=TEST_CONFIG.kdf_iterations),
        )
        with self.assertRaises(InvalidToken):
            decrypt_bytes(
                token,
                "data password",
                other_parameters,
                geometry_password=GEOMETRY_PASSWORD,
            )
        with self.assertRaises(ValueError):
            encrypt_bytes(
                b"same key rejected",
                "same password",
                TEST_CONFIG,
                geometry_password="same password",
            )

    def test_invalid_configuration_and_token_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            GeometryConfig(width=0)
        with self.assertRaises(ValueError):
            GeometryConfig(rounds=65)
        with self.assertRaises(InvalidToken):
            decrypt_bytes("not-a-geometry-token", "password")

    def test_work_limit_rejects_extreme_round_and_size_combinations(self) -> None:
        config = GeometryConfig(width=32, rounds=64, kdf_iterations=100_000)
        with self.assertRaises(ValueError):
            _validate_work(1_100_000, config)

    def test_cli_round_trip_keeps_source_and_never_overwrites_implicitly(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            encrypted = root / "cipher.geom"
            recovered = root / "recovered.bin"
            encrypted_without_geometry = root / "cipher-no-geometry.geom"
            recovered_without_geometry = root / "recovered-no-geometry.bin"
            original = bytes(range(256)) + b"\x00end"
            source.write_bytes(original)

            password_prompts = [
                "cli data key", "cli geometry key",
                "cli data key", "cli geometry key",
                "cli data key", "cli geometry key",
                "cli data key", "cli data key",
            ]
            with patch(
                "geometric_cipher.getpass.getpass", side_effect=password_prompts
            ):
                status = main([
                    "encrypt",
                    str(source),
                    str(encrypted),
                    "--width",
                    "13",
                    "--rounds",
                    "3",
                    "--seed",
                    "91",
                    "--kdf-iterations",
                    str(TEST_CONFIG.kdf_iterations),
                ])
                self.assertEqual(status, 0)
                parameter_file = Path(f"{encrypted}.geomparams")
                self.assertTrue(parameter_file.exists())
                self.assertEqual(source.read_bytes(), original)
                errors = StringIO()
                with redirect_stderr(errors):
                    self.assertEqual(main([
                        "encrypt",
                        str(source),
                        str(encrypted),
                        "--kdf-iterations",
                        str(TEST_CONFIG.kdf_iterations),
                    ]), 2)
                self.assertIn("Ya existe", errors.getvalue())

                status = main(["decrypt", str(encrypted), str(recovered)])
                self.assertEqual(status, 0)
                self.assertEqual(
                    main([
                        "encrypt",
                        str(source),
                        str(encrypted_without_geometry),
                        "--no-geometry",
                        "--kdf-iterations",
                        str(TEST_CONFIG.kdf_iterations),
                    ]),
                    0,
                )
                status = main([
                    "decrypt",
                    str(encrypted_without_geometry),
                    str(recovered_without_geometry),
                ])

            self.assertEqual(status, 0)
            self.assertEqual(recovered.read_bytes(), original)
            self.assertEqual(recovered_without_geometry.read_bytes(), original)

    def test_multi_output_write_preflights_both_channels(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            ciphertext = root / "cipher.geom"
            parameters = root / "cipher.geom.geomparams"
            source.write_bytes(b"source")
            parameters.write_bytes(b"existing sidecar")

            with self.assertRaises(FileExistsError):
                _write_outputs(
                    source,
                    [(ciphertext, b"ciphertext"), (parameters, b"new sidecar")],
                    force=False,
                )

            self.assertFalse(ciphertext.exists())
            self.assertEqual(parameters.read_bytes(), b"existing sidecar")


if __name__ == "__main__":
    unittest.main()
