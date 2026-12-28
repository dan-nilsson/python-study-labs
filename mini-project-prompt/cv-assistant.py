'''
Mini Project - Prompt Engineering - 261228
'''

from pathlib import Path

import ollama

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'data'


def read_job_ad(job_ad):
    p = f'''
        Read this job ad.
        ###
        Job ad:
        {job_ad}
        '''
    r = ollama.chat(
        model=MODEL,
        messages=[{'role': 'user', 'content': p}],
        options={'temperature': 0}
    )

    # formatting


def main():
    print('___')

if __name__ == '__main__':
    main()