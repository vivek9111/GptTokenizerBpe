import regex

class TextSplitter:
    """
    GPT-2 style pre-tokenizer.
    Splits text using the GPT-2 regex pattern.
    """
    
    def __init__(self, pattern):
        """
        Initialize the TextSplitter with the GPT-2 regex pattern.
        What Each Part of the Pattern Does:
        's | 't | 're | 've | 'm | 'll | 'd: Matches common English contractions. example: "don't" -> ["don", "'t"]
        ?\p{L}+ : Matches sequences of Unicode letters, optionally preceded by a space. example: "Hello" -> ["Hello"], " Hello" -> [" Hello"]
        ?\p{N}+ : Matches sequences of Unicode digits, optionally preceded by a space. example: "2024" -> ["2024"], " 2024" -> [" 2024"]
        ?[^\s\p{L}\p{N}]+ : Matches sequences of non-whitespace, non-letter, non-digit characters, optionally preceded by a space. Matches punctuation clusters. example: "!" -> ["!"], " !" -> [" !"], !!!? -> ["!!!?"]
        \s+(?!\S) : Matches sequences of whitespace characters that are not followed by a non-whitespace character. This effectively captures trailing spaces at the end of tokens. example: "Hello " -> ["Hello", " "]
        \s+ : Matches sequences of whitespace characters. example: "Hello   World" -> ["Hello", "   ", "World"]
        """
        
        self.gpt2_pattern = regex.compile(pattern)
        
    def process(self, text: str) -> list:
        """
        Split text into tokens using the GPT-2 regex pattern.
        """
        return self.gpt2_pattern.findall(text)
    
    
