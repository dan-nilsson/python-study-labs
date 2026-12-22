'''
Lab 2 - LLMs & Prompt - 261222
'''
from pathlib import Path

import ollama

MODEL = 'llama3.2:1b'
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

# Ex 3

price_file = DATA / 'rental_prices.txt'
with open(price_file, 'r', encoding='utf-8') as file:
    prices = file.read()

def using_data():
    p = f'''What would it cost me to rent an e-bike for 3 days?
        ####
        {prices}
        ####'''
        
    print(ask(p))

# using_data()

# Ex 4

def format_output():
    p_bullet_list = ('What are the four bike types?',
        'Bullet List')
    p_markdown = ('What are the bike types and price per day?',
        'Markdown List')
    p_cheapest = ('Question: What is the cheapest bike to rent?',
        'One Word')

    for q,f in [
            p_bullet_list,
            p_markdown,
            p_cheapest
        ]:
        p = f'''Question: {q}
            ####
            {prices}
            ####
            Format: {f}'''
            
        print(ask(p))

# format_output()
