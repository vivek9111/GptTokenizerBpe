import json
import os

from tokenizer.storage.vocab_loader import VocabLoader
from tokenizer.storage.merges_loader import MergesLoader
from tokenizer.bpe.vocabulary import Vocabulary


class Serializer:

    @staticmethod
    def save(state, path):
        """
        state:
        {
            vocab,
            merges,
            tokenizer_config,
            training_config
        }
        """

        os.makedirs(path, exist_ok=True)

        vocab_data = VocabLoader.serialize(state["vocab"])
        merges_data = MergesLoader.serialize(state["merges"])

        meta = {
            "tokenizer_config": state["tokenizer_config"],
            "training_config": state["training_config"]
        }

        with open(os.path.join(path, "vocab.json"), "w", encoding="utf-8") as f:
            json.dump(vocab_data, f, indent=2, ensure_ascii=False)

        with open(os.path.join(path, "merges.json"), "w", encoding="utf-8") as f:
            json.dump(merges_data, f, indent=2, ensure_ascii=False)

        with open(os.path.join(path, "config.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2, ensure_ascii=False)

    @staticmethod
    def load(path):
        with open(os.path.join(path, "vocab.json"), "r", encoding="utf-8") as f:
            vocab_data = json.load(f)

        with open(os.path.join(path, "merges.json"), "r", encoding="utf-8") as f:
            merges_data = json.load(f)

        with open(os.path.join(path, "config.json"), "r", encoding="utf-8") as f:
            meta = json.load(f)

        vocab = Vocabulary()
        vocab = VocabLoader.deserialize(vocab_data, vocab)

        merges = MergesLoader.deserialize(merges_data)

        return {
            "vocab": vocab,
            "merges": merges,
            "tokenizer_config": meta["tokenizer_config"],
            "training_config": meta["training_config"]
        }