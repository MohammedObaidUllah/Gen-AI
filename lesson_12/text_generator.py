# varying = temperature

from transformers import AutoTokenizer, AutoModelForCausalLM
prompt = input("Enter a prompt: ")

model_name = "gpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
temperatures = [0.2, 0.7, 1.5]
repetitions = 2

inputs = tokenizer(prompt, return_tensors = "pt")
# print(inputs)

for temp in temperatures:
    print(f"Temperature: {temp}")
    for i in range(repetitions):
        outputs = model.generate(**inputs, max_new_tokens = 50, do_sample = True, temperature = temp, top_k = 50)
        prompt_length = inputs["input_ids"].shape[1]
        generated_tokens = outputs[0][prompt_length:]
        generation = tokenizer.decode(
            generated_tokens,
            skip_special_tokens = True
            )
        print(f"Repetition: {i + 1}")
        print(f"Output: ")
        print(generation)




