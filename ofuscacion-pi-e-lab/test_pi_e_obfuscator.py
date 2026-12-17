import base64
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from aes_siv import AESSIVAuthenticationError, AES256SIV
from pi_e_obfuscator import (
    InvalidToken,
    ObfuscationConfig,
    deobfuscate_bytes,
    deobfuscate_text,
    main,
    obfuscate_bytes,
    obfuscate_text,
    _write_outputs,
)

PARAMETER_PASSWORD = "separate parameter-channel key"


def make_bundle(data: bytes, password: str = "demo key", seed: int = 0):
    return obfuscate_bytes(
        data,
        password,
        ObfuscationConfig(seed=seed),
        parameter_password=PARAMETER_PASSWORD,
    )


def open_bundle(bundle, password: str = "demo key"):
    data_token, parameter_token = bundle
    return deobfuscate_bytes(
        data_token,
        password,
        parameter_token,
        parameter_password=PARAMETER_PASSWORD,
    )


class PiEObfuscatorTests(unittest.TestCase):
    def test_aes256_siv_sidecar_binding_matches_openssl_vector(self) -> None:
        key = bytes.fromhex(
            "fffefdfcfbfaf9f8f7f6f5f4f3f2f1f0"
            "f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff"
            "f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff"
            "fffefdfcfbfaf9f8f7f6f5f4f3f2f1f0"
        )
        aad = bytes.fromhex("101112131415161718191a1b1c1d1e1f2021222324252627")
        plaintext = bytes.fromhex("112233445566778899aabbccddee")
        with AES256SIV() as cipher:
            ciphertext, tag = cipher.encrypt(key, aad, plaintext)
            self.assertEqual(ciphertext.hex(), "f3b05a55498ec2552690b89810e4")
            self.assertEqual(tag.hex(), "724dfb2eaf94dbb19b0ba3a299a0801e")
            self.assertEqual(cipher.decrypt(key, aad, ciphertext, tag), plaintext)
            with self.assertRaises(AESSIVAuthenticationError):
                cipher.decrypt(key, aad, ciphertext, bytes(16))

    def test_round_trip_empty_binary_and_all_byte_values(self) -> None:
        samples = (
            b"",
            b"\x00",
            bytes(range(256)),
            bytes(range(256)) * 3 + b"\x00tail",
        )
        for sample in samples:
            with self.subTest(length=len(sample)):
                self.assertEqual(open_bundle(make_bundle(sample)), sample)

    def test_deterministic_token_for_same_key_and_seed(self) -> None:
        sample = b"same input"
        first = obfuscate_bytes(
            sample,
            "repeatable key",
            ObfuscationConfig(seed=27),
            parameter_password=PARAMETER_PASSWORD,
        )
        second = obfuscate_bytes(
            sample,
            "repeatable key",
            ObfuscationConfig(seed=27),
            parameter_password=PARAMETER_PASSWORD,
        )
        self.assertEqual(first, second)
        self.assertEqual(
            deobfuscate_bytes(
                first[0],
                "repeatable key",
                first[1],
                parameter_password=PARAMETER_PASSWORD,
            ),
            sample,
        )

    def test_seed_changes_transform_and_remains_reversible(self) -> None:
        sample = b"parameterized Pi/E obfuscation"
        first = make_bundle(sample, seed=1)
        second = make_bundle(sample, seed=2)
        self.assertNotEqual(first, second)
        self.assertEqual(open_bundle(first), sample)
        self.assertEqual(open_bundle(second), sample)

    def test_text_round_trip_utf8(self) -> None:
        text = "π / e / texto reversible con emoji 🔍"
        token = obfuscate_text(
            text,
            "longer demo key",
            ObfuscationConfig(seed=99),
            parameter_password=PARAMETER_PASSWORD,
        )
        self.assertEqual(
            deobfuscate_text(
                token[0],
                "longer demo key",
                token[1],
                parameter_password=PARAMETER_PASSWORD,
            ),
            text,
        )

    def test_wrong_primary_key_and_altered_data_are_rejected(self) -> None:
        sample = b"obfuscation is not encryption"
        bundle = make_bundle(sample, "correct")
        with self.assertRaises(InvalidToken):
            open_bundle(bundle, "wrong")
        data_token, sidecar = bundle
        prefix, encoded = data_token.split(".", 1)
        envelope = json.loads(base64.urlsafe_b64decode(encoded))
        raw_data = bytearray(base64.urlsafe_b64decode(envelope["data"]))
        raw_data[0] ^= 1
        envelope["data"] = base64.urlsafe_b64encode(raw_data).decode("ascii")
        altered = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                altered,
                "correct",
                sidecar,
                parameter_password=PARAMETER_PASSWORD,
            )

    def test_token_metadata_and_encoded_length_are_validated(self) -> None:
        token, sidecar = make_bundle(b"length check", "key")
        prefix, encoded = token.split(".", 1)
        envelope = json.loads(base64.urlsafe_b64decode(encoded))
        envelope["header"]["parameters_digest"] = (
            "0" if envelope["header"]["parameters_digest"][0] != "0" else "1"
        ) + envelope["header"]["parameters_digest"][1:]
        changed = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                changed, "key", sidecar, parameter_password=PARAMETER_PASSWORD
            )
        envelope = json.loads(base64.urlsafe_b64decode(encoded))
        envelope["header"]["length"] += 1
        malformed_length = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                malformed_length,
                "key",
                sidecar,
                parameter_password=PARAMETER_PASSWORD,
            )
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                "not-a-pie-token",
                "key",
                sidecar,
                parameter_password=PARAMETER_PASSWORD,
            )

    def test_parameter_seed_is_encrypted_and_requires_its_own_channel(self) -> None:
        data_token, sidecar = make_bundle(b"hide the seed")
        self.assertTrue(data_token.startswith("PIEOBF2."))
        self.assertTrue(sidecar.startswith("PIEPARAM1."))
        data_envelope = json.loads(
            base64.urlsafe_b64decode(data_token.split(".", 1)[1])
        )
        self.assertNotIn("seed", data_envelope["header"])
        self.assertNotIn("seed", data_token)
        self.assertNotIn("seed", sidecar)
        self.assertEqual(open_bundle((data_token, sidecar)), b"hide the seed")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                data_token,
                "demo key",
                sidecar,
                parameter_password="wrong separate key",
            )
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                data_token,
                "demo key",
                None,
                parameter_password=PARAMETER_PASSWORD,
            )
        altered_sidecar = sidecar[:-1] + ("A" if sidecar[-1] != "A" else "B")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                data_token,
                "demo key",
                altered_sidecar,
                parameter_password=PARAMETER_PASSWORD,
            )
        other_sidecar = make_bundle(b"different message")[1]
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(
                data_token,
                "demo key",
                other_sidecar,
                parameter_password=PARAMETER_PASSWORD,
            )

    def test_invalid_key_config_and_size_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ObfuscationConfig(seed=-1)
        with self.assertRaises(ValueError):
            ObfuscationConfig(seed=1 << 64)
        with self.assertRaises(ValueError):
            obfuscate_bytes(
                b"x", "", parameter_password=PARAMETER_PASSWORD
            )
        with self.assertRaises(ValueError):
            obfuscate_bytes(
                b"x" * (8 * 1024 * 1024 + 1),
                "key",
                parameter_password=PARAMETER_PASSWORD,
            )
        with self.assertRaises(ValueError):
            obfuscate_bytes(
                b"x", "same key", parameter_password="same key"
            )

    def test_cli_round_trip_preserves_source_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            token_file = root / "plain.pie"
            recovered = root / "recovered.bin"
            sidecar = Path(f"{token_file}.pieparams")
            original = bytes(range(256)) + b"\x00test"
            source.write_bytes(original)
            prompts = [
                "cli data key", "cli params key",
                "cli data key", "cli params key",
                "cli data key", "cli params key",
            ]
            with patch(
                "pi_e_obfuscator.getpass.getpass", side_effect=prompts
            ):
                self.assertEqual(
                    main([
                        "obfuscate", str(source), str(token_file), "--seed", "13"
                    ]),
                    0,
                )
                self.assertEqual(source.read_bytes(), original)
                self.assertTrue(sidecar.exists())
                errors = StringIO()
                with redirect_stderr(errors):
                    self.assertEqual(
                        main(["obfuscate", str(source), str(token_file)]), 2
                    )
                self.assertIn("Ya existe", errors.getvalue())
                self.assertEqual(
                    main(["deobfuscate", str(token_file), str(recovered)]), 0
                )
            self.assertEqual(recovered.read_bytes(), original)

    def test_cli_supports_an_explicit_separate_sidecar_path(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            token_file = root / "cipher.pie"
            sidecar = root / "separate" / "private-params.pieparams"
            recovered = root / "restored.bin"
            original = b"independent secure channel"
            source.write_bytes(original)
            with patch(
                "pi_e_obfuscator.getpass.getpass",
                side_effect=[
                    "data passphrase", "parameter passphrase",
                    "data passphrase", "parameter passphrase",
                ],
            ):
                self.assertEqual(
                    main([
                        "obfuscate", str(source), str(token_file),
                        "--params-output", str(sidecar),
                    ]),
                    0,
                )
                self.assertTrue(sidecar.exists())
                self.assertEqual(
                    main([
                        "deobfuscate", str(token_file), str(recovered),
                        "--params-input", str(sidecar),
                    ]),
                    0,
                )
            self.assertEqual(recovered.read_bytes(), original)

    def test_sidecar_output_conflict_does_not_leave_data_token(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            data_output = root / "plain.pie"
            sidecar_output = root / "params.pieparams"
            source.write_bytes(b"original")
            sidecar_output.write_bytes(b"pre-existing")
            with self.assertRaises(FileExistsError):
                _write_outputs(
                    source,
                    [(data_output, b"token"), (sidecar_output, b"sidecar")],
                    force=False,
                )
            self.assertFalse(data_output.exists())
            self.assertEqual(sidecar_output.read_bytes(), b"pre-existing")


if __name__ == "__main__":
    unittest.main()
