import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

intents = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "goodbye": ["bye", "goodbye", "see you", "farewell"],
    "thanks": ["thanks", "thank you", "thx"],
    "name_query": ["what is your name", "who are you"],
    "age_query": ["how old are you", "what is your age"],
    "help": ["help", "can you help me", "i need help"],
}

responses = {
    "greeting": "Hello! How can I help you today?",
    "goodbye": "Goodbye! Have a great day!",
    "thanks": "You're welcome!",
    "name_query": "I'm a simple chatbot built with spaCy.",
    "age_query": "I don't age like humans. I'm always new!",
    "help": "Sure! Ask me anything you'd like to know.",
    "unknown": "I'm sorry, I didn't understand that. Could you rephrase?",
}

for intent, patterns in intents.items():
    patterns = [nlp(text) for text in patterns]
    matcher.add(intent, patterns)

def chatbot():
    print("🤖 Chatbot: Hello! Ask me anything. (Type 'exit' to quit)")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("🤖 Chatbot: Goodbye!")
            break

        doc = nlp(user_input)
        matches = matcher(doc)

        if matches:
            # Use the first matched intent
            match_id, start, end = matches[0]
            intent = nlp.vocab.strings[match_id]
            print("🤖 Chatbot:", responses[intent])
        else:
            print("🤖 Chatbot:", responses["unknown"])

if __name__ == "__main__":
    chatbot()
