import sys

from tokenizer.core.tokenizer import Tokenizer
from tokenizer.utils.logger import get_logger
from tokenizer.utils.timer import timer

logger = get_logger("decode_tokens")


def parse_ids(arg):
    return [int(x) for x in arg.split(",")]


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m scripts.decode_tokens 84,256,32,99")
        return

    token_ids = parse_ids(sys.argv[1])

    tokenizer = Tokenizer.load("artifacts")

    with timer("Decoding"):
        text = tokenizer.decode(token_ids)

    logger.info(f"Token IDs: {token_ids}")
    logger.info(f"Decoded: {text}")


if __name__ == "__main__":
    main()