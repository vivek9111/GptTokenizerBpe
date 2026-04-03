from tokenizer.bpe.trainer import Trainer
from tokenizer.bpe.vocabulary import Vocabulary
from tokenizer.core.decoder import Decoder
from tokenizer.core.encoder import Encoder
from tokenizer.core.preprocessor import Preprocessor
from tokenizer.storage.serializer import Serializer
from tokenizer.utils.logger import get_logger

logger = get_logger("tokenizer")


class Tokenizer:
    def __init__(self, tokenizer_config, training_config):
        """
        tokenizer_config: dict
        training_config: dict
        """

        # --- configs ---
        self.tokenizer_config = tokenizer_config
        self.training_config = training_config

        # --- preprocessing ---
        self.preprocessor = Preprocessor(
            pattern=tokenizer_config["pattern"],
            lowercase=tokenizer_config["lowercase"],
            unicode_form=tokenizer_config.get("unicode_normalization", "NFC"),
        )

        # --- core components ---
        self.vocab = Vocabulary()

        # --- training ---
        self.trainer = Trainer(
            vocabulary=self.vocab,
            target_vocab_size=training_config["vocab_size"],
        )

        # --- runtime ---
        self.encoder = None
        self.decoder = None
        self.merges = None

    # -------------------------
    # TRAIN
    # -------------------------
    def train(self, texts):
        """
        texts: List[str]
        """

        # normalize → split → byte encode
        corpus = []
        for text in texts:
            corpus.extend(self.preprocessor.text_to_byte_sequences(text))

        # train BPE
        self.vocab, self.merges = self.trainer.train(corpus)

        # build encoder/decoder
        self.encoder = Encoder(
            vocab=self.vocab,
            merges=self.merges,
        )

        self.decoder = Decoder(
            vocab=self.vocab,
        )

        logger.info(f"Training complete. Vocab size: {len(self.vocab)}")

    # -------------------------
    # ENCODE
    # -------------------------
    def encode(self, text):
        if not self.encoder:
            raise ValueError("Tokenizer not trained or loaded.")

        text = self.preprocessor.normalize(text)
        chunks = self.preprocessor.split(text)

        token_ids = []
        for chunk in chunks:
            byte_tokens = self.preprocessor.encode_chunk(chunk)
            token_ids.extend(self.encoder.encode(byte_tokens))

        return token_ids

    # -------------------------
    # DECODE
    # -------------------------
    def decode(self, token_ids):
        if not self.decoder:
            raise ValueError("Tokenizer not trained or loaded.")

        return self.decoder.decode(token_ids)

    # -------------------------
    # SAVE
    # -------------------------
    def save(self, path):
        if self.merges is None:
            raise ValueError("Nothing to save. Train first.")

        state = {
            "vocab": self.vocab,
            "merges": self.merges,
            "tokenizer_config": self.tokenizer_config,
            "training_config": self.training_config
        }

        Serializer.save(state, path)
        logger.info(f"Tokenizer saved to {path}")

    # -------------------------
    # LOAD
    # -------------------------
    @classmethod
    def load(cls, path):
        state = Serializer.load(path)

        tokenizer = cls(
            tokenizer_config=state["tokenizer_config"],
            training_config=state["training_config"]
        )

        tokenizer.vocab = state["vocab"]
        tokenizer.merges = state["merges"]

        # rebuild runtime components
        tokenizer.encoder = Encoder(
            vocab=tokenizer.vocab,
            merges=tokenizer.merges,
        )

        tokenizer.decoder = Decoder(
            vocab=tokenizer.vocab,
        )

        logger.info(f"Tokenizer loaded from {path}. Vocab size: {len(tokenizer.vocab)}")

        return tokenizer