from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments
from data import load_data


def tokenize_function(tokenizer):
    def tokenize(example):
        tokens = tokenizer(
            example["question"] + "\n" + example["answer"],
            truncation=True,
            padding="max_length",
            max_length=256
        )

        # ✅ CRITICAL FIX: add labels
        tokens["labels"] = tokens["input_ids"].copy()

        return tokens

    return tokenize


def train():
    train_data, test_data = load_data()

    model_name = "distilgpt2"

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    # Fix padding
    tokenizer.pad_token = tokenizer.eos_token
    model.config.pad_token_id = tokenizer.eos_token_id

    tokenize = tokenize_function(tokenizer)

    train_dataset = train_data.map(tokenize, remove_columns=train_data.column_names)
    eval_dataset = test_data.map(tokenize, remove_columns=test_data.column_names)

    training_args = TrainingArguments(
        output_dir="./results",
        per_device_train_batch_size=2,
        num_train_epochs=1,
        logging_steps=10,
        save_steps=50
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
    )

    print("Starting training...")
    trainer.train()
    print("Training completed!")


if __name__ == "__main__":
    train()