def padding_oracle_attack(ciphertext: bytes) -> bytes:
    blocks = split_blocks(ciphertext)
    iv = blocks[0]
    ct_blocks = blocks[1:]

    plaintext = b""

    for i in range(len(ct_blocks)):
        print(f"[*] Decrypting block {i+1}/{len(ct_blocks)} ...")
        pt_block = decrypt_block(blocks[i], ct_blocks[i])
        plaintext += pt_block

    return plaintext