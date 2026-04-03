class Vocabulary:
    """
    Vocabulary class to manage token-to-ID and ID-to-token mappings for byte-level BPE tokenizer.
    This class initializes with byte-level tokens (0-255) and allows adding new merged tokens as needed.
    """
    
    def __init__(self):
        
        """
        Initialize the vocabulary with byte-level tokens (0-255).
         Each byte token is assigned an ID equal to its byte value (0-255).
         New tokens added to the vocabulary will be assigned IDs starting from 256.
        """
        self.token_to_id = {}
        self.id_to_token = {}
        
        # Initialize byte-level tokens (0-255)
        for byte in range(256):
            self.token_to_id[byte] = byte
            self.id_to_token[byte] = byte
            
        self.next_id = 256  # Start assigning IDs from 256 for new tokens
        
    def add_token(self, token):
        
        """
        Add merged tokens to the vocabulary.
        Byte-level tokens (0-255) are already initialized, so we start adding new tokens from ID 256.
        """
        
        if isinstance(token, int) and token < 256:
            # Byte-level tokens are already initialized
            return token
        
        if token not in self.token_to_id:
            self.token_to_id[token] = self.next_id
            self.id_to_token[self.next_id] = token
            self.next_id += 1
            
        return self.token_to_id[token]
    
    
    def get_id(self, token):
        """
        Get the ID for a given token. If the token is not in the vocabulary, return None.
        """
        if isinstance(token, int) and token < 256:
            # Byte-level tokens are already initialized
            return token
        
        return self.token_to_id.get(token)
    
    def get_token(self, id):
        """
        Get the token for a given ID. If the ID is not in the vocabulary, return None.
        """
        return self.id_to_token.get(id)
    
    def __len__(self):
        """
        Return the number of tokens in the vocabulary.
        """
        return len(self.token_to_id)
    