import re

class Normalizer:
    """
    Applies general text normalization rules.
    This includes:
        - Lowercasing (optional)
        - Normalizing whitespace
        - Normalizing New Line characters
    """
    
    def __init__(self, lowercase: bool = False):
        self.lowercase = lowercase
        
        
    def normalize_whitespace(self, text: str) -> str:
        """
        Normalize whitespace by collapsing multiple spaces into one and trimming.
        """
        return re.sub(r'\s+', ' ', text)
    
    def normalize_newlines(self, text: str) -> str:
        """
        Normalize new line characters to a single format (e.g., \n).
        """
        return re.sub(r'\r\n|\r|\n', '\n', text)
    
    def normalize_lowercase(self, text: str) -> str:
        """
        Convert text into lowercase if the option is enables otherwise return the text as is.
        """
        return text.lower()
    
    def process(self, text: str) -> str:
        """
        Full normalization pipeline.
        """
        text = self.normalize_newlines(text)
        text = self.normalize_whitespace(text)
        text = self.normalize_lowercase(text) if self.lowercase else text
        return text