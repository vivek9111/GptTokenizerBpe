# GPT Tokenizer — Byte Pair Encoding (BPE)

A from-scratch implementation of a GPT-2 style BPE tokenizer in Python.

## What This Project Does

This project implements the full BPE tokenizer pipeline:

1. **Preprocessing** — Unicode normalization, whitespace/newline cleanup, optional lowercasing
2. **Text Splitting** — GPT-2 regex pattern to split text into chunks (words, contractions, punctuation, whitespace)
3. **Byte Encoding** — Convert text chunks into UTF-8 byte-level tokens (0–255)
4. **BPE Training** — Iteratively merge the most frequent adjacent byte pairs to build a vocabulary
5. **Encoding** — Convert text into token IDs using learned merge rules
6. **Decoding** — Convert token IDs back into readable text

## How BPE Works

Byte Pair Encoding starts with a base vocabulary of 256 byte-level tokens. It then:

1. Counts all adjacent token pairs across the corpus
2. Merges the most frequent pair into a new token
3. Adds the new token to the vocabulary
4. Repeats until the target vocabulary size is reached

This allows the tokenizer to represent common subwords efficiently while handling any input through byte-level fallback.

## Project Structure

```
gpt-tokenizer-bpe/
├── main.py                    # Quick demo of the preprocessing pipeline
├── configs/
│   ├── tokenizer_config.yaml  # Pattern, lowercase, unicode settings
│   └── training_config.yaml   # Target vocabulary size
├── data/
│   └── raw_corpus/            # Training text files
├── artifacts/                 # Saved tokenizer (vocab, merges, config)
├── scripts/
│   ├── train_tokenizer.py     # Train and save the tokenizer
│   ├── encode_text.py         # Encode text to token IDs
│   └── decode_tokens.py       # Decode token IDs to text
├── tokenizer/
│   ├── core/
│   │   ├── tokenizer.py       # Main Tokenizer class (train/encode/decode/save/load)
│   │   ├── preprocessor.py    # Unified preprocessing pipeline
│   │   ├── encoder.py         # Applies BPE merges and maps to token IDs
│   │   └── decoder.py         # Converts token IDs back to text
│   ├── bpe/
│   │   ├── trainer.py         # BPE training loop
│   │   ├── merges.py          # Merge operations on token sequences
│   │   ├── pair_stats.py      # Pair frequency counting
│   │   └── vocabulary.py      # Token-to-ID / ID-to-token mappings
│   ├── preprocess/
│   │   ├── normalizer.py      # Whitespace, newline, lowercase normalization
│   │   ├── text_splitter.py   # GPT-2 regex pre-tokenizer
│   │   ├── byte_encoder.py    # UTF-8 byte-level encoding/decoding
│   │   └── unicode_handler.py # Unicode normalization and control char removal
│   ├── storage/
│   │   ├── serializer.py      # Save/load tokenizer state to JSON
│   │   ├── vocab_loader.py    # Vocabulary serialization helpers
│   │   └── merges_loader.py   # Merges serialization helpers
│   └── utils/
│       ├── helpers.py         # Config/corpus loading utilities
│       ├── logger.py          # Structured logging setup
│       └── timer.py           # Execution timing context manager
├── tests/
│   ├── test_bpe_training.py
│   ├── test_encoding.py
│   └── test_decoding.py
└── notebooks/
    └── tokenizer_experiments.ipynb
```

## Setup

```bash
pip install -r requirements.txt
```

## How to Train

1. Place your training text files in `data/raw_corpus/`.
2. Adjust settings in `configs/tokenizer_config.yaml` and `configs/training_config.yaml`.
3. Run:

```bash
python -m scripts.train_tokenizer
```

The trained tokenizer is saved to `artifacts/`.

## How to Encode

```bash
python -m scripts.encode_text "Hello, world!"
```

## How to Decode

```bash
python -m scripts.decode_tokens "84,256,32,99"
```

## Configuration

**`configs/tokenizer_config.yaml`**

| Key                    | Description                                |
|------------------------|--------------------------------------------|
| `pattern`              | GPT-2 regex pattern for text splitting     |
| `lowercase`            | Whether to lowercase text before training  |
| `unicode_normalization`| Unicode normalization form (e.g. NFC)      |

**`configs/training_config.yaml`**

| Key          | Description                  |
|--------------|------------------------------|
| `vocab_size` | Target vocabulary size       |