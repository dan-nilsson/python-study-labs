'''
Lab 2 - LLMs & Prompt - 261222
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

# Ex 5

messages_file = DATA / 'customer_messages_6269.txt'
with open(messages_file, 'r', encoding='utf-8') as file:
    messages = file.read().split('---')

def zero_shot():
    p = '''
        ####
        Types: booking, repair, complaint, damage, other
        Format: Message --- type
        ####
        Classify the following customer message as one type
        Customer Message: '''

    print('ZERO SHOT:\n\n')
    for m in messages:
        print(ask(p+m))

def few_shot():
    p = '''
        ####
        Types: booking, repair, complaint, damage, other
        Format: Message --- type
        Examples: 
        >>>
        Message: 'I would like to rent a bike' Classification: booking
        Message: 'Someone crashed into my bike and the wheel fell off' Classification: damage
        Message: 'Do you fix flat bike tires at your shop?' Classification: repair
        >>>
        ####
        Classify the following customer message using the previous examples
        Message: '''

    print('FEW SHOT\n\n')
    for m in messages:
        print(ask(p))

# zero_shot()
# few_shot()

# Ex 6

membership_file = DATA / 'membership.txt'
with open(membership_file, 'r', encoding='utf-8') as file:
    membership = file.read().split('---')

def one_go():
    p = f''''A member rents 2 e-bikes for 4 days. What is the total price?'
        ####
        Prices:
        {prices}
        Membership Benefits:
        {membership}
        ####'''

    print('ONE GO\n\n', ask(p))

def step_by_step():
    p = f'''A member rents 2 e-bikes for 4 days. What is the total price?
        Work step-by-step
        ####
        Prices:
        {prices}
        Membership Benefits:
        {membership}
        ####'''

    print('STEP BY STEP\n\n', ask(p))

# one_go()
# step_by_step()

# Ex 7

def no_tech_mumbo_jumbo():
    p = 'Explain how a e-bike battery works.'
    s = 'Do not use technical words in the explanation.'

    print('NO TECH WORDS\n\n', ask(p, system=s))

def explain_like_im_twelve():
    p = 'Explain how a e-bike battery works.'
    s = '''Use words a 12-year old would understand and
        make comparisons to everyday objects.'''

    print('IM TWELVE\n\n', ask(p, system=s))

# no_tech_mumbo_jumbo()
# explain_like_im_twelve()

# Ex 8

def itterate_makes_perfect():
    p1 = '''Write a product text about the cargo bike. 
        Must include the price and that it fits two children'''
    s1 = '''You are the worlds greatest marketer and you always write 
        product texts in three sentences'''

    docs = f'\n###\nPrices:\n{prices}\n###'

    p_itter = [(p1,s1)]
    
    for i, (p, s) in enumerate(p_itter, 1):
        print('ITTER #', i, '\n', ask(p, s + docs))
    
itterate_makes_perfect()