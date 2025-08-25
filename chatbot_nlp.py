import json
from deep_translator import GoogleTranslator
import openai

openai.api_key = "YOUR_OPENAI_API_KEY"

# Load FAQ
with open('faq.json', 'r', encoding='utf-8') as f:
    faq_data = json.load(f)

def translate_to_english(text):
    try:
        return GoogleTranslator(source='auto', target='en').translate(text)
    except:
        return text

def check_faq(user_message):
    user_message_lower = user_message.lower()
    for faq in faq_data:
        if faq["question"] in user_message_lower:
            return faq["answer"]
    return None

def call_gpt(message):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role":"system","content":"You are a helpful college chatbot."},
                {"role":"user","content":message}
            ],
            max_tokens=150
        )
        return response['choices'][0]['message']['content']
    except:
        return "Sorry, I cannot process your request right now."

def get_response(user_message):
    english_message = translate_to_english(user_message)
    faq_response = check_faq(english_message)
    if faq_response:
        return faq_response
    return call_gpt(english_message)

def get_suggestions():
    return [faq["question"] for faq in faq_data[:3]]
