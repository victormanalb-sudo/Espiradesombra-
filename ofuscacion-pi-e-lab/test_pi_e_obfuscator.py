import base64
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from pi_e_obfuscator import (
    InvalidToken,
    ObfuscationConfig,
    deobfuscate_bytes,
    deobfuscate_text,
    main,
    obfuscate_bytes,
    obfuscate_text,
)


class PiEObfuscatorTests(unittest.TestCase):
    def test_round_trip_empty_binary_and_all_byte_values(self) -> None:
        samples = (
            b"",
            b"\x00",
            bytes(range(256)),
            bytes(range(256)) * 3 + b"\x00tail",
        )
        for sample in samples:
            with self.subTest(length=len(sample)):
                token = obfuscate_bytes(sample, "demo key")
                self.assertEqual(deobfuscate_bytes(token, "demo key"), sample)

    def test_deterministic_token_for_same_key_and_seed(self) -> None:
        sample = b"same input"
        config = ObfuscationConfig(seed=27)
        first = obfuscate_bytes(sample, "repeatable key", config)
        second = obfuscate_bytes(sample, "repeatable key", config)
        self.assertEqual(first, second)
        self.assertEqual(deobfuscate_bytes(first, "repeatable key"), sample)

    def test_seed_changes_transform_and_remains_reversible(self) -> None:
        sample = b"parameterized Pi/E obfuscation"
        first = obfuscate_bytes(sample, "demo key", ObfuscationConfig(seed=1))
        second = obfuscate_bytes(sample, "demo key", ObfuscationConfig(seed=2))
        self.assertNotEqual(first, second)
        self.assertEqual(deobfuscate_bytes(first, "demo key"), sample)
        self.assertEqual(deobfuscate_bytes(second, "demo key"), sample)

    def test_text_round_trip_utf8(self) -> None:
        text = "π / e / texto reversible con emoji 🔍"
        token = obfuscate_text(text, "longer demo key", ObfuscationConfig(seed=99))
        self.assertEqual(deobfuscate_text(token, "longer demo key"), text)

    def test_wrong_key_is_not_authenticated(self) -> None:
        sample = b"obfuscation is not encryption"
        token = obfuscate_bytes(sample, "correct")
        self.assertNotEqual(deobfuscate_bytes(token, "wrong"), sample)

    def test_token_metadata_and_encoded_length_are_validated(self) -> None:
        token = obfuscate_bytes(b"length check", "key")
        prefix, encoded = token.split(".", 1)
        envelope = json.loads(base64.urlsafe_b64decode(encoded))
        envelope["length"] += 1
        changed = prefix + "." + base64.urlsafe_b64encode(
            json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("ascii")
        ).decode("ascii")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes(changed, "key")
        with self.assertRaises(InvalidToken):
            deobfuscate_bytes("not-a-pie-token", "key")

    def test_invalid_key_config_and_size_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ObfuscationConfig(seed=-1)
        with self.assertRaises(ValueError):
            ObfuscationConfig(seed=1 << 64)
        with self.assertRaises(ValueError):
            obfuscate_bytes(b"x", "")
        with self.assertRaises(ValueError):
            obfuscate_bytes(b"x" * (8 * 1024 * 1024 + 1), "key")

    def test_cli_round_trip_preserves_source_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "plain.bin"
            token_file = root / "plain.pie"
            recovered = root / "recovered.bin"
            original = bytes(range(256)) + b"\x00test"
            source.write_bytes(original)
            with patch("pi_e_obfuscator.getpass.getpass", return_value="cli key"):
                self.assertEqual(
                    main([
                        "obfuscate", str(source), str(token_file), "--seed", "13"
                    ]),
                    0,
                )
                self.assertEqual(source.read_bytes(), original)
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


if __name__ == "__main__":
    unittest.main()
