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
PATH_CV = DATA / 'cvs'
PATH_JOB_ADS = DATA / 'job_ads'


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal['junior', 'mid', 'senior', 'unknown']
    remote: Literal['remote', 'hybrid', 'on-site', 'unknown']
    must_have: list[str]
    nice_to_have: list[str] | None
    salary: str | None
    deadline: str | None    

class Profile(BaseModel):
    name: str
    skills: list[str]
    experience: list[tuple(str)]
    education: str

class Match(BaseModel):
    met: bool
    quote: str

def extract_job(job_ad: str) -> JobAd:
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
        return JobAd.model_validate_json(r.message.content)
    except ValidationError as e:
        print(e)
        return None


def extract_profile(profile: str) -> Profile:
    p = f'''
        Extract and format this CV profile.
        ###
        CV profile:
        {profile}
        '''
    r = ollama.chat(
        model=MODEL,
        messages=[{'role': 'user', 'content': p}],
        format=Profile.model_json_schema(),
        options={'temperature': 0}
    )


    try:
        return Profile.model_validate_json(r.message.content)
    except ValidationError as e:
        print(e)
        return None


def match(job_ad: str, cv_text: str) -> Match:
    p = f'''
        Does the skills required by this Job Advertisement
        match the provided CV Profile?
        Answer if match is met and provide the quote in the
        Job Advertisement you base it on.
        ###
        Job Advertisement:
        {job_ad}
        CV profile:
        {cv_text}
        '''
    r = ollama.chat(
        model=MODEL,
        messages=[{'role': 'user', 'content': p}],
        format=Match.model_json_schema(),
        options={'temperature': 0}
    )
    
    try:
        return Match.model_validate_json(r.message.content)
    except ValidationError as e:
        print(e)
        return None


def main():
    for file in listdir(PATH_JOB_ADS):
        with open(PATH_JOB_ADS / file, 'r', encoding='utf-8') as file:
            job_extract = extract_job(file.read())
        if job_extract:
            print(job_extract)
        else:
            print('Parsing failed.')


if __name__ == '__main__':
    main()