'''
Mini Project - Prompt Engineering - 261228
'''

from pathlib import Path
from typing import Literal, list

import ollama
from pydantic import BaseModel

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'data'
CV_PATH = DATA / 'cvs'
JOB_AD_PATH = DATA / 'job_ads'


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal['junior', 'mid', 'senior', 'unknown']
    location: Literal['on-site', 'remote', 'hybrid', 'unknown']
    requirements: list[str]
    complementary: list[str] | None
    salary: str | None
    apply_end_date: str | None    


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