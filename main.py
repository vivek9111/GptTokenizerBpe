from tokenizer.core.preprocessor import Preprocessor


def main():
    text = "Hello,  world!"
    print("Raw UTF-8 bytes:", list(text.encode("utf-8")))

    preprocessor = Preprocessor(
        pattern=r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""",
    )

    # Step 1: Normalize (unicode + whitespace + newlines)
    normalized = preprocessor.normalize(text)
    print("Normalized Text:", normalized)

    # Step 2: Split into chunks
    chunks = preprocessor.split(normalized)
    print("Chunks:", chunks)

    # Step 3: Byte encode each chunk
    print("Byte Tokens per chunk:")
    for chunk in chunks:
        byte_tokens = preprocessor.encode_chunk(chunk)
        print(f"  '{chunk}' → {byte_tokens}")

    # Step 4: Full pipeline (normalize → split → byte encode)
    byte_sequences = preprocessor.text_to_byte_sequences(text)
    print("Byte Sequences:", byte_sequences)

    # Step 5: Decode bytes back to text
    all_bytes = [b for seq in byte_sequences for b in seq]
    decoded = preprocessor.decode_bytes(all_bytes)
    print("Decoded Text:", decoded)


if __name__ == "__main__":
    main()
