'''
Mini Project - Prompt Engineering - 261228
'''

from os import listdir
from pathlib import Path
from typing import Literal

import ollama
import pandas as pd
from pydantic import BaseModel, ValidationError

MODEL = 'llama3.2'
DATA = Path(__file__).parent / 'data'
PATH_CV = DATA / 'cvs'
PATH_JOB_ADS = DATA / 'job_ads'

LABELS = pd.read_csv(DATA / 'job_labels.csv', keep_default_na=False)
LABELS_DICT = dict(zip(
    LABELS.file.to_list(), 
    LABELS.drop(columns='file').to_dict(orient='records')
))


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
    start_year: int
    end_year: int

class Profile(BaseModel):
    name: str
    skills: list[str]
    experience: list[Experience]
    education: str

class Match(BaseModel):
    skill: str
    met: bool
    proof: str


def chat(prompt: str, format: dict[str, any] | None = None, validator: callable | None = None,
            system: str | None = None, temp: float = 0):
    r = ollama.chat(
        model=MODEL,
        messages=[
            {'role': 'user', 'content': prompt},
            {'role': 'system', 'content': system if system else ''}
        ],
        format=format,
        options={'temperature': temp}
    )

    if not validator:
        return r.message.content
    for attempt in range(2):
        try:
            result = validator(r.message.content)
            return result
        except ValidationError:
            if attempt == 1:
                return None


def extract_job(job_ad: str) -> JobAd:
    prompt = f'''
        Extract and format this job advertisement.
        ###
        Job advertisement:
        {job_ad}
        '''
    return chat(
        prompt, 
        format=JobAd.model_json_schema(), 
        validator=JobAd.model_validate_json
    )


def extract_profile(profile: str) -> Profile:
    prompt = f'''
        Extract and format this CV profile.
        ###
        CV profile:
        {profile}
        '''
    return chat(
        prompt, 
        format=Profile.model_json_schema(), 
        validator=Profile.model_validate_json
    )


def validate_extract(response: JobAd, filename: str, original: str):
    label = LABELS_DICT[filename]
    label['must_have'] = label['must_have'].split(';')
    job = response.model_dump()
    del job['nice_to_have']
    
    validate = {'match': [], 'error': []}
    for key in label:
        if key in ['must_have']:
            for l, r in zip(label[key], job[key]):
                validate[validate_single(l, r, original)].append(
                    (l, r)
                )  
        else:
            validate[validate_single(label[key], job[key], original)].append(
                (label[key], job[key])
            )  

    return validate


def validate_single(l, r, o) -> str:
    if l.lower() == r.lower() and r.lower() in o.lower():
        return 'match' 
    else:
        return 'error'


def match(job_ad: str, cv_text: str) -> Match:
    prompt = f'''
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
    return chat(
        prompt, 
        format=Match.model_json_schema(), 
        validator=Match.model_validate_json
    )


def main():

    # for filename in listdir(PATH_JOB_ADS):
        # with open(PATH_JOB_ADS / filename, 'r', encoding='utf-8') as file:
            # file_content = file.read()
            # job_extract = extract_job(file_content)
        # if job_extract:
            # print(validate_extract(job_extract, filename, file_content))
        # else:
            # print('Parsing failed.')

    for filename in listdir(PATH_CV):
        with open(PATH_CV / filename, 'r', encoding='utf-8') as file:
            file_content = file.read()
            profile = extract_profile(file_content)
        if profile:
            print(profile.model_dump())
            print(file_content)
        else:
            print('Parsing failed.')



if __name__ == '__main__':
    main()