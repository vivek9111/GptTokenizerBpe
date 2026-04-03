from collections import defaultdict

class PairStats:
    
    """
    Class to keep track of the frequency of pairs of tokens.
    This class maintains a dictionary where the keys are pairs of tokens (as tuples) and the values are their frequencies.
    It provides methods to update the frequencies of pairs and to retrieve the most frequent pair.
    """
        
    def get_pair_freq(self, corpus):
        """
        Update the pair frequencies based on the given corpus.
        The corpus is expected to be a list of lists of tokens (e.g., [[token1, token2, ...], [token3, token4, ...], ...])
        [84,104,101,32,99,97,116,32,105,115,32,116,104,101,32,104,97,116].
        This method iterates through each sequence in the corpus and counts the frequency of each adjacent pair of tokens.
        """
        
        pair_freq = defaultdict(int)
        
        for sequence in corpus:
            for i in range(len(sequence) - 1):
                pair = (sequence[i], sequence[i + 1])
                pair_freq[pair] += 1
                
        return dict(pair_freq)
    
    def get_most_frequent_pair(self, pair_freq):
        """
        Retrieve the most frequent pair of tokens from the pair frequency dictionary.
        This method iterates through the pair frequencies and returns the pair with the highest frequency.
        If there are no pairs, it returns None.
        """
        return max(pair_freq.items(), key=lambda x: x[1])
