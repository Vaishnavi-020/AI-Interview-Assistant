import streamlit as st
from models.messages import initialize_interview,process_interview

st.title("Welcome to your AI based Interview")

if "messages" not in st.session_state:
    st.session_state.messages=initialize_interview()

if "current_question_number" not in st.session_state:
    st.session_state.current_question_number=1

if "feedback" not in st.session_state:
    st.session_state.feedback=None

if "followup" not in st.session_state:
    st.session_state.followup=0

for msg in st.session_state.messages:
    if msg.type=="ai":
        st.chat_message("assistant").write(msg.content)
    elif msg.type=="human":
        st.chat_message("user").write(msg.content)

answer=st.chat_input("Enter your answer",
                     disabled=st.session_state.feedback is not None)

if answer:
    result=process_interview(messages=st.session_state.messages,
                             user_answer=answer,
                             current_question_number=st.session_state.current_question_number,
                             current_followup_count=st.session_state.followup)
    
    if result["type"]=="question":
        st.session_state.current_question_number+=1
        st.session_state.messages=result["messages"]
        st.session_state.followup=0
    elif result["type"]=="followup":
        st.session_state.followup+=1
        st.session_state.messages=result["messages"]
    elif result["type"]=="feedback":
        st.session_state.feedback=result["content"]
    st.rerun()
if st.session_state.feedback is not None:
    st.markdown("## Interview Feedback")
    st.markdown(st.session_state.feedback)


    