class Decoder:
        """
        Decoder class to convert token IDs back to text.
        This class utilizes the Vocabulary to convert token IDs back to their corresponding tokens, and then flattens the tokens into a byte sequence which is finally decoded into a string using UTF-8 encoding.
        """
        
        def __init__(self, vocab):
            """
            vocab: Vocabulary
            """
            self.vocab = vocab

        def decode(self, token_ids):
            """
            token_ids: List[int]
            returns: string
            """

            # Step 1 — convert IDs to tokens
            tokens = [self.vocab.get_token(i) for i in token_ids]

            # Step 2 — flatten tokens into bytes
            byte_sequence = []
            for token in tokens:
                byte_sequence.extend(self._flatten_token(token))

            # Step 3 — bytes → string
            return bytes(byte_sequence).decode("utf-8", errors="replace")

        def _flatten_token(self, token):
            """
            Recursively flatten token into list of bytes
            """

            if isinstance(token, int):
                return [token]

            # token is tuple
            result = []
            for t in token:
                result.extend(self._flatten_token(t))

            return result