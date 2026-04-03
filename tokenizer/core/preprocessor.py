from tokenizer.preprocess.byte_encoder import ByteEncoder
from tokenizer.preprocess.normalizer import Normalizer
from tokenizer.preprocess.text_splitter import TextSplitter
from tokenizer.preprocess.unicode_handler import UnicodeHandler


class Preprocessor:
    """
    Unified preprocessing pipeline for the tokenizer.
    Wraps unicode handling, normalization, text splitting, and byte encoding
    into a single interface to eliminate duplication across train/encode paths.
    """

    def __init__(self, pattern, lowercase=False, unicode_form="NFC"):
        self.unicode_handler = UnicodeHandler(form=unicode_form)
        self.normalizer = Normalizer(lowercase=lowercase)
        self.text_splitter = TextSplitter(pattern)
        self.byte_encoder = ByteEncoder()

    def normalize(self, text):
        """Apply unicode handling and text normalization."""
        text = self.unicode_handler.process(text)
        text = self.normalizer.process(text)
        return text

    def split(self, text):
        """Split text into chunks using the regex pattern."""
        return self.text_splitter.process(text)

    def encode_chunk(self, chunk):
        """Convert a text chunk to a list of UTF-8 byte integers."""
        return self.byte_encoder.encode_token(chunk)

    def text_to_byte_sequences(self, text):
        """
        Full pipeline: normalize → split → byte encode.
        Returns a list of byte-token lists (one per chunk).
        """
        text = self.normalize(text)
        chunks = self.split(text)
        return [self.encode_chunk(c) for c in chunks]

    def decode_bytes(self, byte_tokens):
        """Convert byte tokens back to a text string."""
        return self.byte_encoder.decode_bytes(byte_tokens)
