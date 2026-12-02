from transformers import pipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from transformers import AutoModelForCausalLM

sentiment_classifier = None
summarization_tokenizer = None
summarization_model = None
generation_tokenizer = None
generation_model = None


def classify_sentiment(text):
    global sentiment_classifier

    if sentiment_classifier is None:
        print("Loading sentiment model...   ")
        sentiment_classifier = pipeline(
            "text-classification",
            model = "cardiffnlp/twitter-roberta-base-sentiment-latest"
        )
    result = sentiment_classifier(text, top_k = None)
    return result

# print(classify_sentiment("I love programming."))
# print(classify_sentiment("I hate waiting."))
# print(classify_sentiment("There are two apples."))


def summarize_text(text, max_new_tokens = 100):
    global summarization_tokenizer
    global summarization_model

    model_name = "facebook/bart-large-cnn"
    if summarization_tokenizer is None:
        print("Initializing Summarization Tokenizer...")
        summarization_tokenizer = AutoTokenizer.from_pretrained(model_name)
    if summarization_model is None:
        print("Loading Summarizing Model...")
        summarization_model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    inputs = summarization_tokenizer(text, return_tensors = "pt", truncation = True)

    outputs = summarization_model.generate(
        **inputs,
        num_beams = 4,
        max_new_tokens = max_new_tokens,
        do_sample = False,
        min_length = 0
    )

    summary = summarization_tokenizer.decode(outputs[0], skip_special_tokens = True)
    return summary


# paragraphs = [
#     "Space and time are the two fundamental dimensions that form the backdrop of our entire universe, defining both where events happen and when they unfold. In everyday life, we experience space as a three-dimensional arena of length, width, and height that gives matter its shape and distance, while we feel time as a steady, one-way flow from past to future that measures change and sequence. However, modern physics revolutionized this view through Albert Einstein's theories of relativity, proving that space and time are not rigid or separate at all. Instead, they weave together into a single, dynamic four-dimensional fabric known as Spacetime. Depending on how fast an object moves or how strong a nearby gravitational field is, this fabric can actually stretch, bend, and warp—meaning that time can tick slower near a massive planet or at extreme speeds, and the universe itself is constantly expanding from its origin in the Big Bang.",
#     "Beyond their scientific definitions, space and time also shape how human beings understand existence, memory, and their place in the cosmos. While instruments like atomic clocks and telescopes measure cosmic distances in light-years and split seconds into nanoseconds, our personal experience of these dimensions is far more fluid. An hour spent waiting can feel endless, while years can seem to pass in an instant, and looking up at the night sky allows us to literally see into the past because light from distant stars takes millions of years to reach Earth. Across philosophy, art, and science, exploring the mysteries of space and time continues to push the boundaries of human curiosity, reminding us how small yet remarkably aware we are within an ever-evolving universe."
# ]

# for para in paragraphs:
#     result = summarize_text(para)
#     print(result)


def generate_text(
        prompt,
        max_new_tokens = 50,
        temperature = 0.7,
        top_k = 50,
        top_p = 0.9
):
    global generation_tokenizer
    global generation_model
    model_name = "gpt2"

    if generation_tokenizer is None:
        print("Initializing Generation Tokenizer...")
        generation_tokenizer = AutoTokenizer.from_pretrained(model_name)
    if generation_model is None:
        print("Loading Generating Model...")
        generation_model = AutoModelForCausalLM.from_pretrained(model_name)

    inputs = generation_tokenizer(prompt, return_tensors = "pt")

    prompt_length = inputs["input_ids"].shape[1]

    outputs = generation_model.generate(
        **inputs,
        max_new_tokens = max_new_tokens,
        do_sample = True,
        temperature = temperature,
        top_k = top_k,
        top_p = top_p
        )
    generated_tokens = outputs[0][prompt_length:]

    generation = generation_tokenizer.decode(
        generated_tokens,
        skip_special_tokens = True
    )
    return generation


# prompts = [
#     "people will always be jealous of",
#     "humans should always be greatful to"
# ]

# for prompt in prompts:
#     result = generate_text(prompt)
#     print(result)

def main():
    while True:
        print("===== LOCAL AI TEXT PROCESSING ASSISTANT =====")
        print("1. Sentiment Classification")
        print("2. Text Summarization")
        print("3. Text Generation")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))
            if not 1 <= choice <= 4:
                print("Enter choice between 1 and 4")
                continue
        except ValueError as e:
            print("Enter valid integer choices from the above options")
            print("Error: ", e)
            continue
        
        if choice == 1:
            print("Performing Sentiment Classification...")
            text = input("Enter the text: ").strip()
            if not text:
                print("Input cannot be empty.")
                continue
            try:
                results = classify_sentiment(text)
                # raise RuntimeError("Simulated model failure")
            except Exception as e:
                print(f"Sentiment classification failed: {e}")
                continue
            print("AI Output: ")
            for result in results:
                print(f"{result['label']}: {result['score']*100:.2f}%")
        elif choice == 2:
            print("Performing Text Summarization...")
            text = input("Enter a text for summarizing: ").strip()
            if not text:
                print("Input cannot be empty.")
                continue
            try:               
                results = summarize_text(text)
            except Exception as e:
                print(f"Text Summarization failed: {e}")
                continue            
            print("AI Output: ")
            print(results)
        elif choice == 3:
            print("Performing Text Generation...")
            text = input("Enter a text for generation: ").strip()
            if not text:
                print("Input cannot be empty.")
                continue
            try:               
                results = generate_text(text)
            except Exception as e:
                print(f"Text Generation failed: {e}")
                continue               
            print("AI Output: ")
            print(results)
        else:
            print("AI Assistant terminating...")
            print("Bye!!")
            break

if __name__ == "__main__":
    main()
                
