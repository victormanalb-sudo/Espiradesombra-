"""Minimal OpenSSL 3 EVP binding for AES-256-SIV sidecar protection."""

from __future__ import annotations

import ctypes
import ctypes.util

_P = ctypes.c_void_p
_GET_TAG = 0x10
_SET_TAG = 0x11
_TAG_SIZE = 16


class AESSIVError(RuntimeError):
    """Raised when OpenSSL cannot perform AES-256-SIV."""


class AESSIVAuthenticationError(AESSIVError):
    """Raised when sidecar authentication fails."""


class AESSIVUnavailable(AESSIVError):
    """Raised when OpenSSL 3 or AES-256-SIV is unavailable."""


def _buffer(data: bytes):
    return (ctypes.c_ubyte * len(data)).from_buffer_copy(data) if data else None


class AES256SIV:
    def __init__(self) -> None:
        library_name = ctypes.util.find_library("crypto")
        if not library_name:
            raise AESSIVUnavailable("No se encontró libcrypto")
        try:
            self._lib = ctypes.CDLL(library_name)
            self._bind()
            self._cipher = self._lib.EVP_CIPHER_fetch(None, b"AES-256-SIV", None)
        except (AttributeError, OSError) as error:
            raise AESSIVUnavailable(
                "Se necesita OpenSSL 3 con soporte para AES-256-SIV"
            ) from error
        if not self._cipher:
            raise AESSIVUnavailable("OpenSSL no ofrece AES-256-SIV")
        if self._lib.EVP_CIPHER_get_key_length(self._cipher) != 64:
            self.close()
            raise AESSIVUnavailable("OpenSSL devolvió un tamaño de clave inesperado")

    def _bind(self) -> None:
        lib = self._lib
        lib.EVP_CIPHER_fetch.argtypes = [_P, ctypes.c_char_p, ctypes.c_char_p]
        lib.EVP_CIPHER_fetch.restype = _P
        lib.EVP_CIPHER_free.argtypes = [_P]
        lib.EVP_CIPHER_free.restype = None
        lib.EVP_CIPHER_get_key_length.argtypes = [_P]
        lib.EVP_CIPHER_get_key_length.restype = ctypes.c_int
        lib.EVP_CIPHER_CTX_new.argtypes = []
        lib.EVP_CIPHER_CTX_new.restype = _P
        lib.EVP_CIPHER_CTX_free.argtypes = [_P]
        lib.EVP_CIPHER_CTX_free.restype = None
        lib.EVP_CIPHER_CTX_ctrl.argtypes = [_P, ctypes.c_int, ctypes.c_int, _P]
        lib.EVP_CIPHER_CTX_ctrl.restype = ctypes.c_int
        for name in ("EVP_EncryptInit_ex2", "EVP_DecryptInit_ex2"):
            function = getattr(lib, name)
            function.argtypes = [_P, _P, _P, _P, _P]
            function.restype = ctypes.c_int
        for name in ("EVP_EncryptUpdate", "EVP_DecryptUpdate"):
            function = getattr(lib, name)
            function.argtypes = [_P, _P, ctypes.POINTER(ctypes.c_int), _P, ctypes.c_int]
            function.restype = ctypes.c_int
        for name in ("EVP_EncryptFinal_ex", "EVP_DecryptFinal_ex"):
            function = getattr(lib, name)
            function.argtypes = [_P, _P, ctypes.POINTER(ctypes.c_int)]
            function.restype = ctypes.c_int

    def close(self) -> None:
        cipher = getattr(self, "_cipher", None)
        if cipher:
            self._lib.EVP_CIPHER_free(cipher)
            self._cipher = None

    def __enter__(self) -> AES256SIV:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def encrypt(self, key: bytes, aad: bytes, plaintext: bytes) -> tuple[bytes, bytes]:
        if len(key) != 64:
            raise ValueError("AES-256-SIV requiere una clave de 64 bytes")
        if len(aad) > 2**31 - 1 or len(plaintext) > 2**31 - 1:
            raise ValueError("Entrada demasiado grande para OpenSSL EVP")
        ctx = self._lib.EVP_CIPHER_CTX_new()
        if not ctx:
            raise AESSIVError("No se pudo crear el contexto de cifrado")
        key_buf, aad_buf, plain_buf = _buffer(key), _buffer(aad), _buffer(plaintext)
        output = (ctypes.c_ubyte * (len(plaintext) + 16))()
        try:
            if self._lib.EVP_EncryptInit_ex2(
                ctx, self._cipher, ctypes.cast(key_buf, _P), None, None
            ) != 1:
                raise AESSIVError("No se pudo inicializar AES-SIV")
            length = ctypes.c_int()
            if aad and self._lib.EVP_EncryptUpdate(
                ctx, None, ctypes.byref(length), ctypes.cast(aad_buf, _P), len(aad)
            ) != 1:
                raise AESSIVError("OpenSSL rechazó los datos asociados")
            if self._lib.EVP_EncryptUpdate(
                ctx,
                ctypes.cast(output, _P),
                ctypes.byref(length),
                ctypes.cast(plain_buf, _P),
                len(plaintext),
            ) != 1:
                raise AESSIVError("OpenSSL falló al cifrar el sidecar")
            cipher_length = length.value
            final_length = ctypes.c_int()
            final_ptr = ctypes.cast(ctypes.byref(output, cipher_length), _P)
            if self._lib.EVP_EncryptFinal_ex(
                ctx, final_ptr, ctypes.byref(final_length)
            ) != 1:
                raise AESSIVError("OpenSSL no pudo finalizar AES-SIV")
            tag = (ctypes.c_ubyte * _TAG_SIZE)()
            if self._lib.EVP_CIPHER_CTX_ctrl(
                ctx, _GET_TAG, _TAG_SIZE, ctypes.cast(tag, _P)
            ) != 1:
                raise AESSIVError("OpenSSL no pudo obtener la etiqueta")
            return bytes(output[:cipher_length + final_length.value]), bytes(tag)
        finally:
            self._lib.EVP_CIPHER_CTX_free(ctx)

    def decrypt(self, key: bytes, aad: bytes, ciphertext: bytes, tag: bytes) -> bytes:
        if len(key) != 64:
            raise ValueError("AES-256-SIV requiere una clave de 64 bytes")
        if len(tag) != _TAG_SIZE:
            raise AESSIVAuthenticationError("Etiqueta SIV de longitud incorrecta")
        if len(aad) > 2**31 - 1 or len(ciphertext) > 2**31 - 1:
            raise ValueError("Entrada demasiado grande para OpenSSL EVP")
        ctx = self._lib.EVP_CIPHER_CTX_new()
        if not ctx:
            raise AESSIVError("No se pudo crear el contexto de descifrado")
        key_buf, aad_buf = _buffer(key), _buffer(aad)
        cipher_buf, tag_buf = _buffer(ciphertext), _buffer(tag)
        output = (ctypes.c_ubyte * (len(ciphertext) + 16))()
        try:
            if self._lib.EVP_DecryptInit_ex2(
                ctx, self._cipher, ctypes.cast(key_buf, _P), None, None
            ) != 1:
                raise AESSIVError("No se pudo inicializar AES-SIV")
            if self._lib.EVP_CIPHER_CTX_ctrl(
                ctx, _SET_TAG, _TAG_SIZE, ctypes.cast(tag_buf, _P)
            ) != 1:
                raise AESSIVAuthenticationError("OpenSSL rechazó la etiqueta")
            length = ctypes.c_int()
            if aad and self._lib.EVP_DecryptUpdate(
                ctx, None, ctypes.byref(length), ctypes.cast(aad_buf, _P), len(aad)
            ) != 1:
                raise AESSIVAuthenticationError("Datos asociados no válidos")
            if self._lib.EVP_DecryptUpdate(
                ctx,
                ctypes.cast(output, _P),
                ctypes.byref(length),
                ctypes.cast(cipher_buf, _P),
                len(ciphertext),
            ) != 1:
                raise AESSIVAuthenticationError("Sidecar no válido")
            plain_length = length.value
            final_length = ctypes.c_int()
            final_ptr = ctypes.cast(ctypes.byref(output, plain_length), _P)
            if self._lib.EVP_DecryptFinal_ex(
                ctx, final_ptr, ctypes.byref(final_length)
            ) != 1:
                raise AESSIVAuthenticationError("Clave o sidecar incorrecto")
            return bytes(output[:plain_length + final_length.value])
        finally:
            self._lib.EVP_CIPHER_CTX_free(ctx)
