import os
# import json
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
load_dotenv()   
key=os.getenv("OPENAI_API_KEY")
client = ChatOpenAI(model="gpt-3.5-turbo", temperature=0, openai_api_key=key)


TEMPLATE="""
text: {questions}
you are a helpful assistant and an expert MCQ questions solver.
Given the mcq questions above, you are to fish out the correct answers from the list of alternatives.
After you have founde the varios correct answers, you are to retun a list of the various correct options each with the values appended to them with
simple at most 50 characters explanation.
the list of the various correct answer would assume the format
1. A. explantion would come here
2. B. explantion would come here
3. C. explantion would come here
"""
answer_mcq_template=PromptTemplate(
    input_variables=["questions"],
    template=TEMPLATE
)
answer_mcq_chain=LLMChain(llm=client,prompt=answer_mcq_template,output_key="answer_mcq")
TEMPLATE2="""
TEXT: {questions}
ANSWER: {answer_mcq}
You are an expert mcq answers reviewer. 
Given the text aabove and the corresponding answers, you are to review to check if the selected answers are indeed the correct answers by reason of deeep thinking and analysis.
If you find out that the selected answers are not indeed correct, review that very question and choose the correct answer.
You are to return the various correct answers in a list format as shown below
1. A. explantion would come here
2. B. explantion would come here
3. C. explantion would come here
the list of correct answers should have a larger font size compared to the above alternatives and also be boldened as well for clarity.
"""

review_answer_template=PromptTemplate(
    input_variables=["questions","answer_mcq"],
    template=TEMPLATE2
)
review_answers_chain=LLMChain(llm=client,prompt=review_answer_template,output_key="reviewed_answers")
mcq_answering_chain=SequentialChain(
    chains=[answer_mcq_chain,review_answers_chain],
    input_variables=["questions"],
    output_variables=["answer_mcq","reviewed_answers"],
    verbose=True
)