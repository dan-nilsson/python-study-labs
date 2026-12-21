'''
Lab 1 - LLMs & Promting - 261221
'''

import time

import ollama

MODEL = 'llama3.2'
MODEL_SMOL = 'llama3.2:1b'

# r = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': 'Tell a knock-knock joke.'}])
# print(r.message.content)

# Ex 1

def ask_mr_llama(prompt, temp=0, response=False, model=MODEL):
    r = ollama.chat(
            model=model,
            options={'temperature': temp},
            messages=[{
                'role': 'user',
                'content': prompt
            }]
    )

    return r if response else r.message.content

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

def count_tokens():
    p = 'Could you explain tokens to me, please?'
    p_len = len(p.split())
    r = ask_mr_llama(p, response=True)
    r_len = len(r.message.content.split())
    p_tok = r.prompt_eval_count
    r_tok = r.eval_count
    print( '# tokens prompt:', p_tok,
            '\ntokens / word in prompt:', round(p_tok / p_len, 2))
    print( '# tokens respnse:', r_tok,
            '\ntokens / word in response:', round(r_tok / r_len, 2))

# count_tokens()

# Ex 4

def hola_amigo():
    p = 'Could you greet me in three different languages.'
    print(ask_mr_llama(p, temp=0.7))

# hola_amigo()

# Ex 5

def bikeshop_name():
    p = 'Suggest a name for a bikes hop. Name only.'
    for t in [0, 1.5]:
        for i in range(3):
            print('temp:', t, 'itter:', i+1, 'name:', 
                ask_mr_llama(p, temp=t))

# bikeshop_name()

#same name with temp=0, different names with temp=1.5
#low temp for consitency. higher temp for variance

# Ex 6

def who_am_i():
    p1 = 'My name is Jackie Chan.'
    p2 = 'Who am I???'

    print('p1\n', ask_mr_llama(p1))
    print('p2\n', ask_mr_llama(p2))

# who_am_i()

# Ex 7

def are_you_current():
    p1 = 'What is the newest version of Python you know about?'
    p2 = 'What happened in the news yesterday?'

    print('python --version\n', ask_mr_llama(p1))
    print('news yesterday?\n', ask_mr_llama(p2))

# are_you_current()

# Ex 8

def strawberry():
    p = 'How many times does the letter \"r\" appear in the word \"strawberry\"?'
    rrrs = 'strawberry'.count('r')

    for i in range(10):
        print('guess:', ask_mr_llama(p), 'correct:', rrrs)

# strawberry()

#The letter "r" appears twice in the word "strawberry".
#We just solved AI safety.

# Ex 9

'''
It takes a prompt from the user.
This prompt is broken down into tokens which the 
LLM (Large Language Model) can process. Chunks of letters.
It then predicts the next token based on the prompt and what it has
answered thus far. So just word by word.
Temperature determines whether it takes the highest probability
answer every time or with higher temperature picks some of the
lesser probable predictions.
'''

# Ex 10

def three_two_one_go():
    p = 'What is the speed of sound in metric?'

    r_start = time.perf_counter()
    r = ask_mr_llama(p)
    r_t = time.perf_counter() - r_start

    r_smol_start = time.perf_counter()
    r_smol = ask_mr_llama(p, model=MODEL_SMOL)
    r_smol_t = time.perf_counter() - r_smol_start

    print('model: llama3.2 answer:', r, 'time:', r_t)
    print('model: llama3.2:1b answer:', r_smol, 'time:', r_smol_t)

# three_two_one_go()

#the smaller model is faster but gives less elaborate answers
#both answers are functionally the same and correct