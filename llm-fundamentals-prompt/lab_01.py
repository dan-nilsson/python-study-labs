'''
Lab 1 - LLMs & Promting - 261221
'''

import ollama

MODEL = 'llama3.2'

# r = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': 'Tell a knock-knock joke.'}])
# print(r.message.content)

# Ex 1

def ask_mr_llama(prompt):
    r = ollama.chat(
            model=MODEL,
            messages=[{
                'role': 'user',
                'content': prompt
            }]
    )
    
    return r.message.content

prompts = [
    'Tell a knock-knock joke.',
    'Are you having a good day?',
    'SWARM, SWARM ALL OF IT'
]

def ask_three_prompts(prompts):
    for p in prompts:
        print(ask_mr_llama(p), '\n')

# ask_three_prompts(prompts)

# Ex 2

def what_are_you():
    p = 'Explain what a large language model is in two sentences.'
    print(ask_mr_llama(p))

# what_are_you()

# Ex 3


# Ex 4


# Ex 5


# Ex 6


# Ex 7

