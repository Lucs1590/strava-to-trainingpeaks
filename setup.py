import os
import re
from pathlib import Path
from setuptools import setup, find_packages


def read(file_name):
    with open(
        os.path.join(
            Path(os.path.dirname(__file__)),
            file_name
        ),
        encoding='utf-8'
    ) as _file:
        return _file.read()


setup(
    name="strava-to-trainingpeaks",
    version=re.findall(
        re.compile(r'[0-9]+\.[0-9]+\.[0-9]+'),
        read('__version__.py')
    )[0],
    author="Lucas de Brito Silva",
    author_email="lucasbsilva29@gmail.com",
    description="A tool to sync Strava activities with TrainingPeaks, with the OpenAI API creating the workout descriptions.",
    packages=find_packages(),
    install_requires=[
        "defusedxml==0.7.1",
        "langchain_openai==1.8.10",
        "langchain_core==1.9.4",
        "numpy==2.5.5",
        "openai==3.66.0",
        "pandas==3.1.2",
        "pyarrow>=17.0.0",
        "numexpr>=2.10.0",
        "bottleneck>=1.4.0",
        "python-dotenv==1.2.4",
        "questionary==2.1.1",
        "requests",
        "scipy==1.18.1",
        "tcxreader==0.4.11",
        "tqdm==4.70.1",
        "websockets>=14.1,<16"
    ],
    entry_points={
        "console_scripts": [
            "strava-to-trainingpeaks=src.main:main",
            "strava-coach-mode=src.coach_sync:coach_mode_main",
        ],
    },
)
