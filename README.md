# AI Cold Email Generator

An AI-powered Streamlit application that generates personalized cold emails from job posting URLs using LangChain, Groq and a searchable project portfolio.

## Features

- Accepts a job posting URL.
- Extracts readable webpage content.
- Searches relevant portfolio projects using ChromaDB.
- Generates a personalized cold email using a Groq-hosted language model.
- Allows the generated email to be downloaded as a TXT file.

## Technology Stack

- Python
- Streamlit
- LangChain
- Groq API
- ChromaDB
- Pandas
- BeautifulSoup
- Requests

## Project Structure

```text
cold-email-generator/
├── app/
│   ├── main.py
│   ├── chains.py
│   ├── portfolio.py
│   └── utils.py
├── data/
│   └── my_portfolio.csv
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a local `.env` file using `.env.example` as a template.
5. Add your own Groq API key to `.env`.
6. Update `data/my_portfolio.csv` with your real project skills and URLs.
7. Start the application:

   `streamlit run app/main.py`

## How It Works

1. The user enters a job posting URL.
2. Requests retrieves the webpage and BeautifulSoup extracts readable text.
3. ChromaDB retrieves relevant portfolio entries.
4. LangChain sends the job description and portfolio links to the Groq language model.
5. The generated email is displayed for review and can be downloaded.

## Important Notes

- Never publish your `.env` file or API key.
- The ChromaDB vector store is created locally and is excluded from Git.
- Replace example portfolio links with valid links before professional use.
- Review generated emails before sending.
- Some job websites may block automated webpage requests or require JavaScript rendering.

## Copyright

Copyright (c) 2026 Darshan S. All rights reserved.
See LICENSE for usage terms.
