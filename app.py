import streamlit as st
from models.messages import initialize_interview,process_interview

st.title("Welcome to your AI based Interview")

if "messages" not in st.session_state:
    st.session_state.messages=initialize_interview()

if "current_question_number" not in st.session_state:
    st.session_state.current_question_number=0

if "feedback" not in st.session_state:
    st.session_state.feedback=None

for msg in st.session_state.messages:
    if msg.type=="ai":
        st.chat_message("assistant").write(msg.content)
    elif msg.type=="human":
        st.chat_message("user").write(msg.content)

answer=st.chat_input("Enter your answer",
                     disabled=st.session_state.feedback is not None)

if answer:
    st.session_state.current_question_number+=1
    
    result=process_interview(messages=st.session_state.messages,
                             user_answer=answer,
                             current_question_number=st.session_state.current_question_number)
    
    if result["type"]=="question":
        st.session_state.messages=result["messages"]
    elif result["type"]=="feedback":
        st.session_state.feedback=result["content"]
if st.session_state.feedback:
    st.markdown("## Interview Feedback")
    st.markdown(st.session_state.feedback)
    st.rerun()

    