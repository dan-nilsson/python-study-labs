'''
Mini Project - Prompt Engineering - 261228
'''

from os import listdir
from pathlib import Path
from typing import Literal

import ollama
from pydantic import BaseModel, ValidationError

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'data'
CV_PATH = DATA / 'cvs'
JOB_AD_PATH = DATA / 'job_ads'


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal['junior', 'mid', 'senior', 'unknown']
    remote: Literal['remote', 'hybrid', 'on-site', 'unknown']
    must_have: list[str]
    nice_to_have: list[str] | None
    salary: str | None
    deadline: str | None    


def extract_job(job_ad):
    p = f'''
        Extract and format this job advertisement.
        ###
        Job advertisement:
        {job_ad}
        '''
    r = ollama.chat(
        model=MODEL,
        messages=[{'role': 'user', 'content': p}],
        format=JobAd.model_json_schema(),
        options={'temperature': 0}
    )

    try:
        print(r.message.content)
    except ValidationError as e:
        print(e)


def main():
    for file in listdir(CV_PATH):
        with open(CV_PATH / file, 'r', encoding='utf-8') as file:
            extract_job(file.read())


if __name__ == '__main__':
    main()