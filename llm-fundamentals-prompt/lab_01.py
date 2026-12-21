'''
Lab 1 - LLMs & Promting - 261221
'''

import ollama

MODEL = 'llama3.2'

# r = ollama.chat(model='llama3.2', messages=[{'role': 'user', 'content': 'Tell a knock-knock joke.'}])
# print(r.message.content)

# Ex 1

def ask_mr_llama(prompt, temp=0):
    return ollama.chat(
            model=MODEL,
            options={'temperature': temp},
            messages=[{
                'role': 'user',
                'content': prompt
            }]
    )

prompts = [
    'Tell a knock-knock joke.',
    'Are you having a good day?',
    'SWARM, SWARM ALL OF IT'
]

def ask_three_prompts(prompts):
    for p in prompts:
        print(ask_mr_llama(p).message.content, '\n')

# ask_three_prompts(prompts)

# Ex 2

def what_are_you():
    p = 'Explain what a large language model is in two sentences.'
    print(ask_mr_llama(p).message.content)

# what_are_you()

# Ex 3

def count_tokens():
    p = 'Can you tell me about this tokens thing I keep hearing about?'
    p_len = len(p.split())
    r = ask_mr_llama(p)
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
    print(ask_mr_llama(p, temp=0.7).message.content)

# hola_amigo()

# Ex 5

def bikeshop_name():
    p = 'Suggest a name for a bikes hop. Name only.'
    for t in [0, 1.5]:
        for i in range(3):
            print('temp:', t, 'itter:', i+1, 'name:', 
                ask_mr_llama(p, temp=t).message.content)

# bikeshop_name()

#same name with temp=0, different names with temp=1.5

# Ex 6



# Ex 7

