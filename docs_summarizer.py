import os
# import json
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
load_dotenv()
key=os.getenv("OPENAI_API_KEY")

client=ChatOpenAI(temperature=0.7,model_name="gpt-3.5-turbo",openai_api_key=key)

TEMPLATE="""
text: {text}

you are an expert document summarizer.
Given the text above on the subject {subject} for a grade {grade} student, generate a concise and comprehensive summary that captures the main points and key details.
and which should aslo be in the {tone} tone.
Make sure the summary is easy to understand and free of jargon.

"""
prompt_template=PromptTemplate(
    input_variables=['text','subject','grade','tone','number'],
    template=TEMPLATE
)

question_chain=LLMChain(llm=client,prompt=prompt_template,output_key="summary")
TEMPLATE2="""
question:{summary}
You are an expert writter an a grammarian.
Given the summary above, you are to review the summarized text to make sure it matches
the grade {grade} student understanding level.
if any summary point does not conform to the grade level of the student, rephrase that very pint to match the understanding and the grade level of the student

"""

review_template=PromptTemplate(
    input_variables=['summary','grade'],
    template=TEMPLATE2
)
review_chain=LLMChain(llm=client,prompt=review_template,output_key="reviewed_summary")
summarizer_chain=SequentialChain(
    chains=[question_chain,review_chain],
    input_variables=['text','subject','grade','tone','number'],
    output_variables=['summary','reviewed_summary'],
    verbose=True
)