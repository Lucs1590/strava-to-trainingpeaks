## 1.4.0 (2026-12-19)

### Feat

- implement real-time audio summary generation using OpenAI Realtime API
- enhance README with AI-powered analysis and coach mode details
- add additional dependencies for data processing in requirements and setup files
- add websockets dependency and update Dockerfile for FFmpeg installation

### Fix

- update audio streaming response handling in TCXProcessor

## 1.3.1 (2026-07-04)

### Fix

- correct indentation in read function for better readability
- handle case where OAuth client is not configured in get_athlete_count method
- improve logging in OAuth callback handler and enhance error handling during server closure
- improve OAuth callback server timeout handling
- specify code block language in Coach Mode documentation
- rename do_get to do_GET in OAuthCallbackHandler
- import TCXProcessor in coach_sync.py for TCX file processing
- update package versions in requirements.txt and setup.py
- fix formatting of keys in greatings.yml
- update tests to match simplified WSL error handling implementation
- update test assertions to match current logger-based implementation
- remove redundant root user check and simplify warning messages in TCXProcessor
- improve error handling in TCXProcessor and enhance test assertions in TestMain
- replace print statements with logger calls in TCXProcessor for better logging
- remove unnecessary whitespace in TCXProcessor class methods
- clean up whitespace in test cases for WSL and root environment checks
- removing useless file

### Refactor

- enhance TCX trackpoint generation by extracting logic into a separate function
- simplify TCX trackpoint generation by extracting logic into a helper function
- use context manager for temporary file handling in TestCoachSyncManager
- streamline OAuth callback handling and improve error reporting
- enhance OAuth callback HTML responses with improved styling and error handling
- remove commented-out code and improve TCX file processing
- update import statements and improve athlete authorization timeout

## 1.3.0 (2025-09-22)

### Feat

- update ChatOpenAI with gpt-5-mini

### Fix

- update mock response structure and parameter name for ChatOpenAI model
- changing to lower as pattern

### Refactor

- streamline AI analysis flow and audio summary generation in TCXProcessor
- improve audio summary generation and error handling in TCXProcessor
- enhance AI analysis flow and audio summary generation
- simplify analysis prompt template for clarity and conciseness
- changing output according to gpt-5
- update analysis prompt template for clarity and structure

## 1.2.0 (2025-06-27)

### Feat

- improve error handling in TCXProcessor by raising a more descriptive exception
- initialize sport attribute in TCXProcessor for improved state management
- refine analysis prompt template for enhanced clarity and actionable insights
- enhance analysis prompt template for comprehensive performance insights
- refactor TCX processing and add AI analysis capabilities

### Fix

- improve error handling and logging in TCXProcessor and TrackpointProcessor

### Refactor

- remove unnecessary break statement in TrackpointProcessor
- move logging setup to a standalone function and simplify logger initialization in TCXProcessor
- simplify file path retrieval logic in TCXProcessor

## 1.1.0 (2024-12-14)

### Feat

- change OpenAI API key input to password prompt for security
- add OpenAI API key check and prompt for user input

### Fix

- add UTF-8 encoding when writing OpenAI API key to .env file

### Refactor

- rename key check function for clarity

## 1.0.0 (2024-11-19)

### Feat

- add language selection for LLM analysis

### Fix

- removing wrong test

### Refactor

- update model name to gpt-4o-mini in LLM analysis
- enhance prompt template for LLM analysis with clearer structure and motivational language
- rename ask_language function to ask_desired_language and update test case

## 0.7.0 (2024-10-25)

### Feat

- refactor Dockerfile to use multi-stage build for improved efficiency and security

### Refactor

- update Dockerfile commands to use absolute path for docker executable
- improve code formatting and add comments for clarity
- include cx_Freeze and an executable for main.py

## 0.6.1 (2024-10-16)

### Refactor

- removing useless else
- add test for removing null columns in preprocessing function
- preprocessing function to remove null columns

## 0.6.0 (2024-09-27)

### Feat

- improving prompt

### Refactor

- use a conditional expression for constructing the URL

## 0.5.0 (2024-09-27)

### Feat

- removing duplicated methods
- improve error handling for getting the latest downloaded TCX file
- automatically detect and use the latest downloaded TCX file
- add tqdm to euclidian distance calcule
- update params
- allow null path
- change percentage range
- running euclidean distance to remove rows
- Add OpenAI language model for LLM analysis
- Improve LLM analysis prompt in perform_llm_analysis
- Add AI Assistant prompt for LLM analysis
- Add LLM analysis option to validate_tcx_file

### Fix

- model type

### Refactor

- handle FileNotFoundError
- improving error handling and file detection
- renaming df to dataframe
- Convert Time column to Hour:Minute:Second format
- improve ask_file_path function
- output type
- improving euclidian calc performance
- Preprocess trackpoints data in perform_llm_analysis

## 0.4.0 (2024-05-08)

### Feat

- get activity id based in url

## 0.3.0 (2024-04-11)

### BREAKING CHANGE

- initial version

## 0.2.0 (2024-04-11)

### Feat

- add encoding to open module

### Fix

- python version

### Refactor

- pylint advice
- change parser
- codefactor advice
- boolean return
- using path instead of name
- remove useless imports

## 0.1.0 (2024-04-11)

### Feat

- file location handling
- validate TCX file for Bike and Run sports
- add file indentation
- improve script
- remove hardcoded and comments
- swim config
- initial script

### Refactor

- logs language
- Improve TCX file export and formatting
