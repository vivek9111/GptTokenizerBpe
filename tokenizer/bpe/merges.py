class Merges:
    
    """
    Class to store the merges of the BPE tokenizer.
    This class maintains a list of merges, where each merge is a tuple of two tokens that have been merged together.
    It provides methods to add new merges and to retrieve the list of merges.
    """
        
    def merge_pair(self, corpus, pair):
        """
        Merge a pair of tokens in the given corpus.
        This method takes a corpus (a list of lists of tokens) and a pair of tokens to merge.
        It iterates through the corpus and merges the specified pair of tokens wherever they appear.
        The merged token is created by concatenating the two tokens, and the corpus is updated accordingly.
        The method returns the updated corpus with the merged tokens."""
        
        new_corpus = []
        for sequence in corpus:
            new_sequence = []
            i = 0
            while i < len(sequence):
                if (i < len(sequence) - 1 and sequence[i] == pair[0] and sequence[i + 1] == pair[1]):
                    new_sequence.append(self._merge_token(pair[0], pair[1]))
                    i += 2  # Skip the next token since it's merged
                else:
                    new_sequence.append(sequence[i])
                    i += 1
            new_corpus.append(new_sequence)
            
        return new_corpus
    
    def merge_sequence(self, tokens, pair):
        """
        Merge a pair of tokens in a single sequence of tokens.
        This method takes a sequence of tokens and a pair of tokens to merge.
        """
        return self._merge_sequence(tokens, pair)
    
    def _merge_sequence(self, tokens, pair):
        """
        Merge a pair of tokens in a single sequence of tokens.
        This method takes a sequence of tokens and a pair of tokens to merge.
        It iterates through the sequence and merges the specified pair of tokens wherever they appear.
        The merged token is created by concatenating the two tokens, and the sequence is updated accordingly.
        The method returns the updated sequence with the merged tokens.
        """
        new_tokens = []
        i = 0

        while i < len(tokens):
            if (
                i < len(tokens) - 1 and
                tokens[i] == pair[0] and
                tokens[i + 1] == pair[1]
            ):
                new_tokens.append(self._merge_token(pair[0], pair[1]))
                i += 2
            else:
                new_tokens.append(tokens[i])
                i += 1

        return new_tokens
    
    def _merge_token(self, token1, token2):
        """
        Merge two tokens into a new token.
        This method takes two tokens and merges them by concatenating their string representations.
        If the tokens are integers (e.g., byte-level tokens), they are converted to tuples before concatenation.
        The method returns the merged token.
        """
        if isinstance(token1, int):
            token1 = (token1,)
        if isinstance(token2, int):
            token2 = (token2,)
        return token1 + token2