import os
import yaml


def load_config(path):
    """Load a YAML config file and return a dict."""
    with open(path, "r") as f:
        return yaml.safe_load(f)


def load_corpus(data_dir):
    """
    Read all text files from a directory and return as a list of strings.

    Note: encoding="utf-8" is required here for reading raw file bytes from
    disk into Python strings. On Windows the default encoding is cp1252, which
    would corrupt non-ASCII characters. This is separate from the tokenizer's
    byte-level encoding (ByteEncoder) which converts Python strings into
    UTF-8 byte integers during training.
    """
    texts = []

    for filename in sorted(os.listdir(data_dir)):
        file_path = os.path.join(data_dir, filename)

        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                texts.append(f.read())

    return texts
