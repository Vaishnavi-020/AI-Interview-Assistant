from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from models.prompts import introductory_prompt,next_question_prompt
from models.llm_model import llm

def initialize_interview():
    messages=[SystemMessage(content=introductory_prompt("Python").to_string())]
    first_question=llm.invoke(messages)
    messages.append(
        AIMessage(content=first_question.content)
    )

    return messages

def process_interview(messages,user_answer,current_question_number):
    MAX_QUESTIONS=2
    messages.append(HumanMessage(content=user_answer))
    if current_question_number>=MAX_QUESTIONS:
        feedback=generate_feedback(messages)
        return {"type":"feedback",
                "content":feedback,
                "messages":messages}
    question_prompt=(SystemMessage(content=next_question_prompt(current_question_number).to_string()))
    prompt_messages=messages+[question_prompt]
    response=llm.invoke(prompt_messages)
    messages.append(AIMessage(content=response.content))
    return {
        "type":"question",
        "content":response.content,
        "messages":messages
    }

def generate_feedback(messages):
    feedback_prompt=SystemMessage(content="""
                    You are an experienced technical interviewer.

                    You have just completed an interview with a candidate.

                    Review the entire interview conversation provided in the message history and evaluate the candidate's performance.
                                   
                    Provide your evaluation in the following format:

                    # Interview Feedback

                    ## Overall Score

                    Give a score out of 10.

                    ## Technical Knowledge

                    Evaluate the candidate's understanding of the interview topic.

                    ## Strengths

                    List 2 key strengths demonstrated during the interview.

                    ## Areas for Improvement

                    List 2 areas where the candidate can improve.

                    ## Recommendations

                    Suggest specific topics or skills the candidate should study next.

                    ## Final Summary

                    Provide a concise professional summary of the candidate's performance.

                    Instructions:

                    * Base the evaluation only on the candidate's answers.
                    * Be constructive and professional.
                    * Provide specific observations from the interview.
                    * Do not invent skills that were not demonstrated.
                    * Keep the feedback detailed but concise.

                    """)
    response=llm.invoke(messages+[feedback_prompt])
    return response.content
