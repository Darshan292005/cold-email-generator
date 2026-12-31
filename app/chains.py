import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()


class Chain:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Add it to your local .env file."
            )

        self.llm = ChatGroq(
            temperature=0,
            model_name="llama-3.1-8b-instant",
            groq_api_key=api_key
        )

    def generate_email(self, job_description, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### RELEVANT PORTFOLIO LINKS:
            {link_list}

            ### INSTRUCTIONS:
            Write a professional, personalized cold email
            expressing interest in the job opportunity.

            Include relevant portfolio links supplied above.
            Do not invent qualifications, experience, or projects.
            Do not provide a preamble. Return only the email body.
            """
        )

        chain = prompt_email | self.llm

        result = chain.invoke({
            "job_description": job_description,
            "link_list": links
        })

        return result.content
