from tokenizer.bpe.merges import Merges

class Encoder:
    """
    Encoder class to convert text into token IDs using the BPE tokenizer.
    This class utilizes the Merges and Vocabulary classes to perform the encoding process.
    It provides methods to encode text into token IDs and to retrieve the vocabulary and merges used in the encoding process.
    """
    
    def __init__(self, vocab, merges):
        """
        Initialize the Encoder with optional merges and vocabulary.
        If merges or vocabulary are not provided, they will be initialized as empty.
        """
        self.vocab = vocab
        self.merges = merges
        self.merger = Merges()
    
    def encode(self, byte_tokens):
        """
        Encode a list of byte tokens into token IDs using the BPE tokenizer.
        This method takes a list of byte tokens (e.g., [84, 104, 101, ...]) and applies the merges defined in the Merges class to convert them into token IDs based on the Vocabulary.
        The encoding process involves applying the merges iteratively until no more merges can be applied, and then converting the resulting tokens into their corresponding IDs using the Vocabulary.
        """
        # Start with the initial byte tokens
        tokens = byte_tokens.copy()
        
        # Apply merges iteratively
        for pair, _ in self.merges:
            tokens = self.merger.merge_sequence(tokens, pair)
        
        # Convert tokens to IDs using the vocabulary
        return [self.vocab.get_id(token) for token in tokens]