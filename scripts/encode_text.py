import sys

from tokenizer.core.tokenizer import Tokenizer
from tokenizer.utils.logger import get_logger
from tokenizer.utils.timer import timer

logger = get_logger("encode_text")


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m scripts.encode_text 'your text here'")
        return

    text = sys.argv[1]

    tokenizer = Tokenizer.load("artifacts")

    with timer("Encoding"):
        token_ids = tokenizer.encode(text)

    logger.info(f"Input: {text}")
    logger.info(f"Token IDs: {token_ids}")


if __name__ == "__main__":
    main()