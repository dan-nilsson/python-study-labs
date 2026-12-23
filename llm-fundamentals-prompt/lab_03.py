'''
Lab 3 - LLMs & Prompt - 261223
'''
from pathlib import Path

import ollama

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'brightline'


def ask(prompt, system=None, temperature=0.7):
    '''Send one prompt to the model and return the answer as text.'''
    messages = []
    if system:
        messages.append({'role': 'system', 'content': system})
    messages.append({'role': 'user', 'content': prompt})
    response = ollama.chat(model=MODEL, messages=messages, options={'temperature': temperature})
    return response.message.content

# Ex 1

