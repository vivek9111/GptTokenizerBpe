import os

from tokenizer.core.tokenizer import Tokenizer
from tokenizer.utils.helpers import load_config, load_corpus
from tokenizer.utils.logger import get_logger
from tokenizer.utils.timer import timer

logger = get_logger("train_tokenizer")


def main():
    tokenizer_config = load_config("configs/tokenizer_config.yaml")
    training_config = load_config("configs/training_config.yaml")

    texts = load_corpus("data/raw_corpus")

    tokenizer = Tokenizer(tokenizer_config, training_config)

    logger.info("Training started...")

    with timer("BPE Training"):
        tokenizer.train(texts)

    os.makedirs("artifacts", exist_ok=True)
    tokenizer.save("artifacts")


if __name__ == "__main__":
    main()