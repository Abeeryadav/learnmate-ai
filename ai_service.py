from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv(override=True)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def summarize_text(text):

    prompt = f"""
    Summarize this document in simple bullet points.

    Document:

    {text[:6000]}
    """

    response = client.chat.completions.create(
       model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


def ask_pdf(question, pdf_text):

    prompt = f"""
Answer the question using only the PDF content.

If the question is unclear or incomplete,
ask the user to provide a more specific question.

Do not guess.
    PDF Content:

    {pdf_text[:6000]}

    Question:

    {question}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def generate_quiz(text):

    prompt = f"""
    Create 5 multiple-choice questions from this PDF.

    Rules:
    - Each question must have 4 options.
    - Mention the correct answer.
    - Use simple language.

    PDF Content:

    {text[:6000]}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def generate_quiz(text):

    prompt = f"""
    Create 10 multiple choice questions from the PDF.

    Format:

    Q1. Question

    A) Option
    B) Option
    C) Option
    D) Option

    Correct Answer: X

    PDF Content:

    {text[:6000]}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def generate_flashcards(text):

    prompt = f"""
    Create 10 flashcards from the PDF.

    Format:

    Q: Question

    A: Answer

    PDF Content:

    {text[:6000]}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def generate_notes(text):

    prompt = f"""
    Create short study notes from this PDF.

    Rules:
    - Use headings
    - Use bullet points
    - Easy language
    - Important concepts only

    PDF Content:

    {text[:6000]}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def generate_study_plan(text):

    prompt = f"""
    Create a study plan for this PDF.

    Rules:
    - Divide into daily tasks
    - Include revision day
    - Easy format

    PDF Content:

    {text[:6000]}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
