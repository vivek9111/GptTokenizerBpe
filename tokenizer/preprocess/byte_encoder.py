class ByteEncoder:
    """
    Handles byte-level encoding and decoding using UTF-8.
    """
    
    def encode_token(self, token: str):
        """
        Convert a single token to its UTF-8 byte representation.
        """
        byte_values = token.encode("utf-8")
        return [byte for byte in byte_values]

    def encode_tokens(self, tokens):
        """
        Convert list of tokens into byte-level tokens.
        """
        byte_tokens = []

        for token in tokens:
            byte_tokens.extend(self.encode_token(token))

        return byte_tokens

    def decode_bytes(self, byte_tokens):
        """
        Convert byte tokens back into text.
        """
        byte_array = bytes(byte_tokens)
        return byte_array.decode("utf-8", errors="replace")
    
    def encode_text(self, text: str):
        """
        Encode a full text string into byte tokens.
        """
        return list(text.encode("utf-8"))
    
    def decode_text(self, byte_tokens):
        """
        Decode a list of byte tokens back into a text string.
        """
        byte_array = bytes(byte_tokens)
        return byte_array.decode("utf-8", errors="replace")