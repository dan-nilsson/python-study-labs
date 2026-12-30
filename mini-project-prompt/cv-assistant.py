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

class Experience(BaseModel):
    role: str
    place: str
    years: list[str] 

class Profile(BaseModel):
    name: str
    skills: list[str]
    experience: list[Experience]
    education: str

class Match(BaseModel):
    skill: str
    met: bool
    proof: str


def chat(prompt: str, system: str | None = None, validator: BaseModel | None = None, temp: int = 0):
    return ollama.chat(
        model=MODEL,
        messages=[{'role': 'user', 'content': prompt}.append(
            {'role': 'system', 'content': system} if system else {}
        )],
        format=validator.model_json_schema(),
        options={'temperature': temp}
    )


def extract_job(job_ad: str) -> JobAd:
    p = f'''
        Extract and format this job advertisement.
        ###
        Job advertisement:
        {job_ad}
        '''
    try:
        return JobAd.model_validate_json(
            chat(p, JobAd).message.content)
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
    try:
        return Profile.model_validate_json(
            chat(p, Profile).message.content)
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
    try:
        return Match.model_validate_json(
            chat(p, Match).message.content)
    except ValidationError as e:
        print(e)
        return None


def main():
    for file in listdir(PATH_JOB_ADS):
        with open(PATH_JOB_ADS / file, 'r', encoding='utf-8') as file:
            job_extract = file.read()
        if job_extract:
            print(job_extract)
        else:
            print('Parsing failed.')


if __name__ == '__main__':
    main()