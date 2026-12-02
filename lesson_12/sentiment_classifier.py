from transformers import pipeline
text = input("Enter some text: ")
classifier = pipeline(
    "text-classification", 
    model = "cardiffnlp/twitter-roberta-base-sentiment-latest",
    )

results = classifier(text, top_k = None)
# print(results)
# print(results[0]['label'])
# print(f"{results[0]['score']*100:.2f}%")


for result in results:
    print(f"{result['label']}: {result['score']*100:.2f}%")