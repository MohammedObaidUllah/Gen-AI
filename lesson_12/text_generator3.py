# varying = top_k

from transformers import AutoTokenizer, AutoModelForCausalLM
prompt = input("Enter a prompt: ")

model_name = "gpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
repetitions = 2
top_p_values = [0.1, 0.5, 0.9, 1.0]

inputs = tokenizer(prompt, return_tensors = "pt")
prompt_length = inputs["input_ids"].shape[1]
# print(inputs)

for p in top_p_values:
    print(f"Top P: {p}")
    for i in range(repetitions):
        outputs = model.generate(**inputs, max_new_tokens = 50, do_sample = True, temperature = 0.7, top_k = 0, top_p = p)
        generated_tokens = outputs[0][prompt_length:]
        generation = tokenizer.decode(
            generated_tokens,
            skip_special_tokens = True
            )
        print(f"Repetition: {i + 1}")
        print(f"Output: ")
        print(generation)