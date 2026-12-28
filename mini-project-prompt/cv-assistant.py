'''
Mini Project - Prompt Engineering - 261228
'''

from pathlib import Path
from typing import Literal, Optional, list

import ollama
from pydantic import BaseModel

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'data'


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal['junior', 'mid', 'senior', 'unknown']
    location: Literal['on-site', 'remote', 'hybrid', 'unknown']
    requirements: list[str]
    complementary: list[str]
    salary: str | None
    deadline: str | None    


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