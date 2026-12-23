
from sklearn.naive_bayes import MultinomialNB
from collections import Counter
import re


# Training dataset
complaints = [
    # Roads
    "road has potholes",
    "road is damaged",
    "street has big holes",
    "there is a big pothole on the road",
    "road needs repair",
    "broken road surface",
    "road is full of cracks",
    "damaged highway",
    "road surface is uneven",
    "footpath is broken",
    "pavement is damaged",
    "road has many holes",

    # Sanitation
    "garbage is not collected",
    "waste is lying near the dustbin",
    "dustbin is overflowing",
    "garbage collection is delayed",
    "dirty public area",
    "garbage is dumped on the roadside",
    "public place is very dirty",
    "waste is scattered everywhere",
    "drain is filled with waste",
    "bad smell from garbage",
    "trash is not removed",
    "public dustbin is full",

    # Electricity
    "street light is not working",
    "street lights are broken",
    "no electricity in street lights",
    "lamp post is not working",
    "dark street due to faulty lights",
    "street light is damaged",
    "electric pole is damaged",
    "public lighting is not working",
    "street lights are not switched on",
    "electricity problem in public area",
    "street lamp is broken",
    "no lights on the road",

    # Water Supply
    "water pipe is leaking",
    "water supply is not available",
    "drinking water problem",
    "water pipeline is damaged",
    "no water in our area",
    "water leakage on the road",
    "tap water is not coming",
    "water supply is irregular",
    "pipeline is broken",
    "drinking water is unavailable",
    "water is being wasted due to leakage",
    "low water pressure in our area"
]


categories = (
    ["Roads"] * 12
    + ["Sanitation"] * 12
    + ["Electricity"] * 12
    + ["Water Supply"] * 12
)


# Text preprocessing
def tokenize(text):

    text = text.lower()

    return re.findall(r"\b[a-z]+\b", text)


# Convert text into numerical vectors
def vectorize(texts, vocabulary=None):

    if vocabulary is None:

        vocabulary = sorted(set(
            word
            for text in texts
            for word in tokenize(text)
        ))

    vectors = []

    for text in texts:

        counts = Counter(tokenize(text))

        vectors.append([
            counts[word] for word in vocabulary
        ])

    return vectors, vocabulary


# Train AI model
X, vocabulary = vectorize(complaints)

model = MultinomialNB()

model.fit(X, categories)


# Prediction function
def predict_category(description):

    category, confidence = predict_with_confidence(description)

    return category


# Prediction with confidence and review option
def predict_with_confidence(description):

    if not description or not description.strip():
        return "Other / Needs Review", 0.0

    vector, _ = vectorize([description], vocabulary)

    probabilities = model.predict_proba(vector)[0]

    best_index = probabilities.argmax()

    category = model.classes_[best_index]

    confidence = round(
        probabilities[best_index] * 100, 2
    )

    # Check whether the description contains
    # words known to the training vocabulary.
    words = tokenize(description)

    known_words = [
        word for word in words
        if word in vocabulary
    ]

    if not known_words or confidence < 55:
        return "Other / Needs Review", confidence

    return category, confidence
