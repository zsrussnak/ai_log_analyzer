# AI Log Analyzer

A small Python CLI tool that parses log files, aggregates log levels
(INFO / WARNING / ERROR), and generates an AI-powered summary using OpenAI.

## Features

- Parse multiple log files at once (wildcards supported)
- Robust log level detection (regex-based)
- AI-generated summary
- Unit tested with pytest
- Clean, modular architecture

## Project Structure

ai-assistant/
├── main.py
├── log_parser.py
├── file_reader.py
├── logs/
├── tests/
│ ├── test_log_parser.py
│ └── test_file_reader.py
└── README.md

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## Set environment variable:

setx OPENAI_API_KEY "your-api-key"

## Usage

python main.py "logs/*.log" --ai-summary

## Running tests

python -m pytest

## Tech stack

- Python 3.12+
- pytest
- OpenAI API

## What I practiced

- Virtual environments
- CLI tools
- Modular Python design
- Unit testing & edge cases
- Regex-based parsing
- API integration