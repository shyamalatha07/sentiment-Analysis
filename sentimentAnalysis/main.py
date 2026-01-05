from transformers import pipeline

classifier = pipeline("sentiment-analysis")
text = "I Hate this Book"
result = classifier(text)
print("Sentiment of text:", result)
