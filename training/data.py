from datasets import load_dataset


def load_data():
    dataset = load_dataset("gsm8k", "main")

    train_data = dataset["train"].select(range(3000))
    test_data = dataset["test"].select(range(1000))

    return train_data, test_data
