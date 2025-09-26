
import streamlit as st
from PyPDF2 import PdfReader
from src.docs_summarizer import summarizer_chain
from src.mcq_generator import mcq_chain 
from src.answer_mcq import mcq_answering_chain



st.title("This is my first independent project with streamlit")
with st.form("my_form"):
    st.header("AI-Powered Document Summarizer and MCQ Generator")
    uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])
    subject = st.text_input("Subject (e.g., Mathematics, History)")
    grade = st.number_input("Grade Level ",value=1, min_value=1, max_value=12)
    tone = st.selectbox("Tone", ["Formal", "Informal", "Friendly", "Professional"])
    number_of_mcqs = st.number_input("Number of MCQs to Generate", min_value=1, max_value=50, value=5)
    submit_generate_mcq = st.form_submit_button(label="Generate  MCQs")
    submit_summarize = st.form_submit_button(label="Summarize Document")
    submit_answer_mcq=st.form_submit_button(label="Answer MCQs")
if submit_generate_mcq or submit_summarize or submit_answer_mcq:
    if uploaded_file is not None:
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        if submit_summarize:
            with st.spinner("Summarizing the document..."):
                summary_output = summarizer_chain(
                    {
                    'text':text,
                    'subject':subject, 
                    
                    'grade':grade,
                    'tone':tone,
                    'number':number_of_mcqs
                    })
                st.subheader("Document Summary")
                st.write(summary_output['reviewed_summary'])
        if submit_generate_mcq:
            with st.spinner("Generating MCQs..."):
                mcq_output = mcq_chain(
                    {
                    'text':text, 
                    'subject':subject, 
                    'grade':grade, 
                    'tone':tone,
                    'number':number_of_mcqs}
                    )
                st.subheader("Generated MCQs")
                st.write(mcq_output['reviewed_questions'])
        if submit_answer_mcq:
            with st.spinner("Answering the MCQs..."):
                response=mcq_answering_chain(
                    {
                    'questions':text
                    }
                )
                st.subheader("Answered MCQs")
                st.write(response['reviewed_answers'])
        
    else:
        st.warning("Please upload a PDF document to proceed.")
    

    


# import streamlit as st

# st.title("Streamlit is Working 🚀")
# st.write("Hello, Mauricious! If you see this, Streamlit is running fine.")

