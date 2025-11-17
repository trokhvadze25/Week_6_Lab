def decrypt_block(prev_block: bytes, target_block: bytes) -> bytes:
    """Recover one plaintext block using padding oracle attack."""
    recovered = bytearray(BLOCK_SIZE)
    intermediate = bytearray(BLOCK_SIZE)

    for pad_len in range(1, BLOCK_SIZE + 1):
        prefix = bytearray(BLOCK_SIZE)

        for i in range(1, pad_len):
            prefix[-i] = intermediate[-i] ^ pad_len

        found = False
      
        for guess in range(256):
            prefix[-pad_len] = guess

            crafted = bytes(prefix) + target_block

            if padding_oracle(crafted):
                intermediate[-pad_len] = guess ^ pad_len
                recovered[-pad_len] = intermediate[-pad_len] ^ prev_block[-pad_len]
                found = True
                break

        if not found:
            raise Exception("Attack failed at padding length {}".format(pad_len))

    return bytes(recovered)