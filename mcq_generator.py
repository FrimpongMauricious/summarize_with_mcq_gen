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

You are an exxpert mcq generator.
Given the text above, generate {number} mcq questions for a
grade {grade} student on the subject of {subject}.
Make sure the questions are in  {tone} tone.
Make sure that not question repeats itself and every question has
4 alternatives and select the right alternative at the end of every question


"""
prompt_template=PromptTemplate(
    input_variables=['text','subject','grade','tone','number'],
    template=TEMPLATE
)

question_chain=LLMChain(llm=client,prompt=prompt_template,output_key="questions")
TEMPLATE2="""
question:{questions}
You are an expert writter an a grammarian.
Given the questions above, you are to review the questions to make sure it matches
the grade {grade} student understanding level.
if any question does not conform to the grade level of the student, rephrase the question to match the understanding and the grade level of the student
"""

review_template=PromptTemplate(
    input_variables=['questions','grade'],
    template=TEMPLATE2
)
review_chain=LLMChain(llm=client,prompt=review_template,output_key="reviewed_questions")
mcq_chain=SequentialChain(
    chains=[question_chain,review_chain],
    input_variables=['text','subject','grade','tone','number'],
    output_variables=['questions','reviewed_questions'],
    verbose=True
)