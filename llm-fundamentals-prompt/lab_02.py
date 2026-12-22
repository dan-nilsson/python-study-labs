'''
Lab 2 - LLMs & Prompt - 261222
'''
from pathlib import Path

import ollama

MODEL = 'llama3.2:1b'
DATA = Path(__file__).parent # the folder this .py file is in

def ask(prompt, system=None, temperature=0.7):
    '''Send one prompt to the model and return the answer as text.'''
    messages = []
    if system:
        messages.append({'role': 'system', 'content': system})
    messages.append({'role': 'user', 'content': prompt})
    response = ollama.chat(model=MODEL, messages=messages, options={'temperature': temperature})
    return response.message.content

# Ex 1

def be_specific():
    p_vague = 'Write about bikes'
    p_specific = '''As a sales clerk at a bike shop answer the following
        customer question in a few sentences. 
        How much is it to rent two bikes over the weekend?'''

    print('VAGUE\n', ask(p_vague))
    print('SPECIFIC\n', ask(p_specific))

# be_specific()

# Ex 2

def with_system():
    p = 'Can I rent a bike for my 10-year-old?'
    s = '''You are a friendly support agent for Brightline Bikes, a bike rental shop. 
        Answer in at most 2 sentences.'''

    print('WITHOUT SYSTEM\n', ask(p))
    print('WITH SYSTEM\n', ask(p, system=s))

# with_system()