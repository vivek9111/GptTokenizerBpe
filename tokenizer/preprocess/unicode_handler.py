import unicodedata

class UnicodeHandler:
    """
    Handles Unicode normalization and safety checks.
    Ensures consistent representation of text before tokenization.
    """

    def __init__(self, form: str = "NFKC"):
        self.form = form

    def normalize_unicode(self, text: str) -> str:
        """
        Normalize text using a Unicode normalization form.
        Default: NFKC (recommended for tokenizer preprocessing).
        """
        return unicodedata.normalize(self.form, text)

    def remove_control_chars(self, text: str) -> str:
        """
        Remove non-printable control characters.
        """
        return "".join(
            ch for ch in text
            if unicodedata.category(ch)[0] != "C" or ch in ("\n", "\t")
        )

    def process(self, text: str) -> str:
        """
        Full unicode processing pipeline.
        """
        #text = self.normalize_unicode(text)
        text = self.remove_control_chars(text)
        return text