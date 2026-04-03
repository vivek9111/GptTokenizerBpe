from tokenizer.bpe.merges import Merges
from tokenizer.bpe.pair_stats import PairStats
from tokenizer.utils.logger import get_logger

logger = get_logger("trainer")


class Trainer:
    
    def __init__(self, vocabulary, target_vocab_size):
        """
        Initialize the Trainer with a given vocabulary and target vocabulary size.
        The Trainer is responsible for training the BPE tokenizer by merging pairs of tokens based on their
        frequencies in the corpus. It uses the Merges class to perform the merges and the PairStats class to keep track of the frequencies of token pairs.
        The target_vocab_size parameter specifies the desired size of the vocabulary after training, which includes both
        the initial byte-level tokens and the new merged tokens.
        """
        self.vocabulary = vocabulary
        self.target_vocab_size = target_vocab_size
        
        self.merger = Merges()
        self.pair_stats = PairStats()
        
        self.merges_list = []
    
    def train(self, corpus):
        """
        Train the BPE tokenizer on the given corpus.
        This method takes a corpus (a list of lists of tokens) and iteratively merges the most frequent pairs of tokens until the target vocabulary size is reached.
        The method updates the pair frequencies after each merge and keeps track of the merges performed.
        The training process continues until the vocabulary size reaches the target_vocab_size, which includes both the initial byte-level tokens and the new merged tokens.
        """
        while len(self.vocabulary) < self.target_vocab_size:
            
            # step 1: Compute pair frequencies
            pair_freq = self.pair_stats.get_pair_freq(corpus)
            
            if not pair_freq:
                break
            
            # step 2: Find the most frequent pair
            best_pair, freq = self.pair_stats.get_most_frequent_pair(pair_freq)
            
            if freq < 2:
                break
            
            # step 3: create a new token for the best pair
            new_token = self.merger._merge_token(*best_pair)
            
            # step 4: apply the merge to the corpus
            corpus = self.merger.merge_pair(corpus, best_pair)
            
            # step 5: add the new token to the vocabulary
            self.vocabulary.add_token(new_token)
            
            # step 6: store the merge rule
            self.merges_list.append((best_pair, new_token))
            
            logger.info(f"Merge: {best_pair} → {new_token} | freq={freq} | vocab={len(self.vocabulary)}")
            
        return self.vocabulary, self.merges_list