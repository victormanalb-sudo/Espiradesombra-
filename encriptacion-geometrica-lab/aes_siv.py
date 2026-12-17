"""Small binding to OpenSSL 3's audited AES-SIV EVP implementation."""

from __future__ import annotations

import ctypes
import ctypes.util

_VOID_P = ctypes.c_void_p
_GET_TAG = 0x10
_SET_TAG = 0x11
_TAG_BYTES = 16


class OpenSSLUnavailable(RuntimeError):
    """Raised when OpenSSL 3 with the AES-SIV cipher is unavailable."""


class AESSIVError(RuntimeError):
    """Raised when OpenSSL cannot complete an AES-SIV operation."""


class AESSIVAuthenticationError(AESSIVError):
    """Raised when AES-SIV authentication fails."""


def _byte_buffer(data: bytes):
    if not data:
        return None
    return (ctypes.c_ubyte * len(data)).from_buffer_copy(data)


class OpenSSLAESSIV:
    """Use OpenSSL EVP AES-SIV without implementing cryptographic primitives."""

    def __init__(self, algorithm: str = "AES-256-SIV") -> None:
        if algorithm not in {"AES-128-SIV", "AES-256-SIV"}:
            raise ValueError("Solo se admiten AES-128-SIV y AES-256-SIV")
        library_name = ctypes.util.find_library("crypto")
        if not library_name:
            raise OpenSSLUnavailable("No se encontró la biblioteca OpenSSL libcrypto")
        try:
            self._lib = ctypes.CDLL(library_name)
            self._bind_functions()
            self._cipher = self._lib.EVP_CIPHER_fetch(None, algorithm.encode("ascii"), None)
        except (AttributeError, OSError) as error:
            raise OpenSSLUnavailable(
                "Se necesita OpenSSL 3 con soporte para AES-SIV"
            ) from error
        if not self._cipher:
            raise OpenSSLUnavailable(
                f"OpenSSL no ofrece {algorithm}; comprueba el proveedor instalado"
            )
        self.key_length = self._lib.EVP_CIPHER_get_key_length(self._cipher)
        expected_length = 32 if algorithm == "AES-128-SIV" else 64
        if self.key_length != expected_length:
            self.close()
            raise OpenSSLUnavailable("OpenSSL devolvió un tamaño de clave inesperado")

    def _bind_functions(self) -> None:
        lib = self._lib
        lib.EVP_CIPHER_fetch.argtypes = [_VOID_P, ctypes.c_char_p, ctypes.c_char_p]
        lib.EVP_CIPHER_fetch.restype = _VOID_P
        lib.EVP_CIPHER_free.argtypes = [_VOID_P]
        lib.EVP_CIPHER_free.restype = None
        lib.EVP_CIPHER_get_key_length.argtypes = [_VOID_P]
        lib.EVP_CIPHER_get_key_length.restype = ctypes.c_int
        lib.EVP_CIPHER_CTX_new.argtypes = []
        lib.EVP_CIPHER_CTX_new.restype = _VOID_P
        lib.EVP_CIPHER_CTX_free.argtypes = [_VOID_P]
        lib.EVP_CIPHER_CTX_free.restype = None
        lib.EVP_CIPHER_CTX_ctrl.argtypes = [_VOID_P, ctypes.c_int, ctypes.c_int, _VOID_P]
        lib.EVP_CIPHER_CTX_ctrl.restype = ctypes.c_int
        lib.EVP_EncryptInit_ex2.argtypes = [_VOID_P, _VOID_P, _VOID_P, _VOID_P, _VOID_P]
        lib.EVP_EncryptInit_ex2.restype = ctypes.c_int
        lib.EVP_DecryptInit_ex2.argtypes = [_VOID_P, _VOID_P, _VOID_P, _VOID_P, _VOID_P]
        lib.EVP_DecryptInit_ex2.restype = ctypes.c_int
        for name in ("EVP_EncryptUpdate", "EVP_DecryptUpdate"):
            function = getattr(lib, name)
            function.argtypes = [
                _VOID_P,
                _VOID_P,
                ctypes.POINTER(ctypes.c_int),
                _VOID_P,
                ctypes.c_int,
            ]
            function.restype = ctypes.c_int
        for name in ("EVP_EncryptFinal_ex", "EVP_DecryptFinal_ex"):
            function = getattr(lib, name)
            function.argtypes = [_VOID_P, _VOID_P, ctypes.POINTER(ctypes.c_int)]
            function.restype = ctypes.c_int

    def close(self) -> None:
        cipher = getattr(self, "_cipher", None)
        if cipher:
            self._lib.EVP_CIPHER_free(cipher)
            self._cipher = None

    def __enter__(self) -> OpenSSLAESSIV:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def encrypt(self, key: bytes, associated_data: bytes, plaintext: bytes) -> tuple[bytes, bytes]:
        if len(key) != self.key_length:
            raise ValueError(f"Esta variante requiere una clave de {self.key_length} bytes")
        if len(associated_data) > 2**31 - 1 or len(plaintext) > 2**31 - 1:
            raise ValueError("Entrada demasiado grande para OpenSSL EVP")
        ctx = self._lib.EVP_CIPHER_CTX_new()
        if not ctx:
            raise AESSIVError("OpenSSL no pudo crear el contexto de cifrado")
        key_buf = _byte_buffer(key)
        aad_buf = _byte_buffer(associated_data)
        plain_buf = _byte_buffer(plaintext)
        output = (ctypes.c_ubyte * (len(plaintext) + 16))()
        try:
            if self._lib.EVP_EncryptInit_ex2(
                ctx, self._cipher, ctypes.cast(key_buf, _VOID_P), None, None
            ) != 1:
                raise AESSIVError("OpenSSL no pudo inicializar AES-SIV")
            length = ctypes.c_int()
            if associated_data and self._lib.EVP_EncryptUpdate(
                ctx, None, ctypes.byref(length), ctypes.cast(aad_buf, _VOID_P),
                len(associated_data)
            ) != 1:
                raise AESSIVError("OpenSSL rechazó los datos asociados")
            if self._lib.EVP_EncryptUpdate(
                ctx, ctypes.cast(output, _VOID_P), ctypes.byref(length),
                ctypes.cast(plain_buf, _VOID_P), len(plaintext)
            ) != 1:
                raise AESSIVError("OpenSSL falló al cifrar")
            cipher_length = length.value
            final_length = ctypes.c_int()
            final_ptr = ctypes.cast(ctypes.byref(output, cipher_length), _VOID_P)
            if self._lib.EVP_EncryptFinal_ex(ctx, final_ptr, ctypes.byref(final_length)) != 1:
                raise AESSIVError("OpenSSL no pudo finalizar AES-SIV")
            tag = (ctypes.c_ubyte * _TAG_BYTES)()
            if self._lib.EVP_CIPHER_CTX_ctrl(
                ctx, _GET_TAG, _TAG_BYTES, ctypes.cast(tag, _VOID_P)
            ) != 1:
                raise AESSIVError("OpenSSL no pudo obtener la etiqueta AES-SIV")
            return bytes(output[:cipher_length + final_length.value]), bytes(tag)
        finally:
            self._lib.EVP_CIPHER_CTX_free(ctx)

    def decrypt(
        self,
        key: bytes,
        associated_data: bytes,
        ciphertext: bytes,
        tag: bytes,
    ) -> bytes:
        if len(key) != self.key_length:
            raise ValueError(f"Esta variante requiere una clave de {self.key_length} bytes")
        if len(tag) != _TAG_BYTES:
            raise AESSIVAuthenticationError("Etiqueta AES-SIV de longitud incorrecta")
        if len(associated_data) > 2**31 - 1 or len(ciphertext) > 2**31 - 1:
            raise ValueError("Entrada demasiado grande para OpenSSL EVP")
        ctx = self._lib.EVP_CIPHER_CTX_new()
        if not ctx:
            raise AESSIVError("OpenSSL no pudo crear el contexto de descifrado")
        key_buf = _byte_buffer(key)
        aad_buf = _byte_buffer(associated_data)
        cipher_buf = _byte_buffer(ciphertext)
        tag_buf = _byte_buffer(tag)
        output = (ctypes.c_ubyte * (len(ciphertext) + 16))()
        try:
            if self._lib.EVP_DecryptInit_ex2(
                ctx, self._cipher, ctypes.cast(key_buf, _VOID_P), None, None
            ) != 1:
                raise AESSIVError("OpenSSL no pudo inicializar AES-SIV")
            if self._lib.EVP_CIPHER_CTX_ctrl(
                ctx, _SET_TAG, _TAG_BYTES, ctypes.cast(tag_buf, _VOID_P)
            ) != 1:
                raise AESSIVAuthenticationError("OpenSSL rechazó la etiqueta AES-SIV")
            length = ctypes.c_int()
            if associated_data and self._lib.EVP_DecryptUpdate(
                ctx, None, ctypes.byref(length), ctypes.cast(aad_buf, _VOID_P),
                len(associated_data)
            ) != 1:
                raise AESSIVAuthenticationError("Datos asociados no válidos")
            if self._lib.EVP_DecryptUpdate(
                ctx, ctypes.cast(output, _VOID_P), ctypes.byref(length),
                ctypes.cast(cipher_buf, _VOID_P), len(ciphertext)
            ) != 1:
                raise AESSIVAuthenticationError("Ciphertext no válido")
            plain_length = length.value
            final_length = ctypes.c_int()
            final_ptr = ctypes.cast(ctypes.byref(output, plain_length), _VOID_P)
            if self._lib.EVP_DecryptFinal_ex(ctx, final_ptr, ctypes.byref(final_length)) != 1:
                raise AESSIVAuthenticationError("Clave, etiqueta o datos asociados incorrectos")
            return bytes(output[:plain_length + final_length.value])
        finally:
            self._lib.EVP_CIPHER_CTX_free(ctx)
