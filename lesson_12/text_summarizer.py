from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
paragraph = input("Enter a paragraph: ")


model_name = "sshleifer/distilbart-cnn-12-6"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

inputs = tokenizer(paragraph, return_tensors = 'pt')

# print(tokenizer.bos_token_id)
# print(tokenizer.eos_token_id)
# print(tokenizer.pad_token_id)

print(inputs)

summary_ids = model.generate(**inputs, max_new_tokens = 100, forced_bos_token_id = 0)
# print(summary_ids)


summary = tokenizer.decode(summary_ids[0], skip_special_tokens = False)
print(summary)
summary = tokenizer.decode(summary_ids[0], skip_special_tokens = True)
print(summary)