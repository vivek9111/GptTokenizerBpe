class VocabLoader:

    @staticmethod
    def serialize(vocab):
        """
        Convert Vocabulary object → JSON-safe dict keyed by token ID.
        Each entry contains the raw byte list and a human-readable text field.
        """
        result = {}

        for token, idx in sorted(vocab.token_to_id.items(), key=lambda x: x[1]):
            byte_list = [token] if isinstance(token, int) else list(token)
            try:
                text = bytes(byte_list).decode("utf-8")
            except UnicodeDecodeError:
                text = "<bytes: " + ",".join(hex(b) for b in byte_list) + ">"

            result[str(idx)] = {
                "bytes": byte_list,
                "text": text
            }

        return result

    @staticmethod
    def deserialize(data, vocab):
        """
        Load JSON dict → Vocabulary object.
        Supports both the new {id: {bytes, text}} format and the
        legacy {"byte,byte,...": id} format for backwards compatibility.
        """
        vocab.token_to_id = {}
        vocab.id_to_token = {}

        for key, entry in data.items():
            # New format: key is the token ID, value is {"bytes": [...], "text": "..."}
            if isinstance(entry, dict):
                idx = int(key)
                byte_list = entry["bytes"]
            # Legacy format: key is "byte,byte,...", value is the token ID
            else:
                idx = entry
                byte_list = [int(k) for k in key.split(",")]

            token = byte_list[0] if len(byte_list) == 1 else tuple(byte_list)
            vocab.token_to_id[token] = idx
            vocab.id_to_token[idx] = token

        vocab.next_id = max(vocab.id_to_token.keys()) + 1
        return vocab