from local_ai_assistant import classify_sentiment, summarize_text, generate_text

# evaluating classify_sentiment
dataset = [
    {"text": "I absolutely love this product.", "label": "positive"},
    {"text": "This was a terrible experience.", "label": "negative"},
    {"text": "The meeting starts at 10 AM.", "label": "neutral"},
    {"text": "Customer support resolved my issue quickly and politely.", "label": "positive"},
    {"text": "The battery lasts all day under heavy use.", "label": "positive"},
    {"text": "Setup was effortless and the interface feels intuitive.", "label": "positive"},
    {"text": "The app crashes every time I try to export a file.", "label": "negative"},
    {"text": "Shipping took three weeks and the box arrived damaged.", "label": "negative"},
    {"text": "Pricing increased while several useful features were removed.", "label": "negative"},
    {"text": "The package was delivered to the front desk.", "label": "neutral"},
    {"text": "Version 2.4 introduces support for CSV imports.", "label": "neutral"},
    {"text": "The office is closed on public holidays.", "label": "neutral"},
]

challenging_dataset = [
    {"text": "Great, another app crash. Just what I needed.",
     "label": "negative"},

    {"text": "I don't hate this product anymore.",
     "label": "positive"},

    {"text": "The design is beautiful, but the product is unusable.",
     "label": "negative"},

    {"text": "It is neither good nor bad.",
     "label": "neutral"},

    {"text": "I expected worse, but it turned out surprisingly good.",
     "label": "positive"},

    {"text": "The product is available in three different colors.",
     "label": "neutral"}
]


correct = 0 

# for item in challenging_dataset:
#     results = classify_sentiment(item['text'])
#     prediction = max(
#         results,
#         key=lambda x: x['score']
#     )
#     predicted_label = prediction['label']

#     confidence = prediction['score']


#     print(f"Text: {item['text']}")
#     print(f"Expected: {item['label']}")
#     print(f"Predicted: {predicted_label}")
#     print(f"Confidence: {confidence*100:.2f}%")
    
#     if predicted_label == item['label']:
#         correct += 1
#         print("Result: Correct")
#     else:
#         print("Result: Incorrect")


# accuracy = (correct / len(challenging_dataset)) * 100
# incorrect = len(challenging_dataset) - correct
# print(f"Total examples: {len(challenging_dataset)}")
# print(f"Correct predictions: {correct}")
# print(f"Incorrect Prediction: {incorrect}")
# print(f"Accuracy: {accuracy:.2f}%")


paragraphs = [
    "The Fabric of Spacetime: Space and time are not separate, rigid stages on which events unfold; rather, they are woven together into a single four-dimensional continuum called spacetime. In Einstein's theory of relativity, massive objects like stars and planets warp this fabric, and what we experience as gravity is simply matter following the resulting curves.",
    "Time Dilation and Relative Motion: Time does not tick at a universal, unchanging rate for everyone. Moving clocks run slower relative to stationary observers, and time passes more slowly near strong gravitational fields—a phenomenon known as time dilation that GPS satellites must constantly correct for to remain accurate.",
    "The Arrow of Time: While spatial dimensions allow movement in any direction, time appears to move strictly forward from past to future. This one-way progression is governed by the second law of thermodynamics, which dictates that entropy naturally increases over time, giving the universe its irreversible sense of history."
]


for para in paragraphs:
    result = summarize_text(para, 25)
    print("Original Text: ")
    print(para)
    print("Summary: ")
    print(result)
    print()

