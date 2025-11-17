def unpad_and_decode(plaintext: bytes) -> str:
    try:
        unpadder = padding.PKCS7(BLOCK_SIZE * 8).unpadder()
        data = unpadder.update(plaintext) + unpadder.finalize()
        return data.decode(errors="replace")
    except Exception:
        return "<decoding failed>"