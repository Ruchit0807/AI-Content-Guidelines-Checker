# Project is used to run multiple workflows of Toxicity mode, Cultural mode, Copyright mode at once for ai automated content guideline bot

import os
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.1)

def merge_score_dicts(existing : dict, newupdate : dict) -> dict:
    if existing is None:
        return newupdate
    return {**existing, **newupdate}

#create a state
#reducers are used to avoid overwriting multiple nodes on single state input
class AnalyzerState(TypedDict):
    raw_text : str
    safety_scores : Annotated[dict[str, int], merge_score_dicts] #all three scores will input in form of str and output in form of int for scores

#nodes

# 1) Toxicity Node
def toxicity_node(state: AnalyzerState) -> dict:
    print("\n [Branch 1] Analyzing Toxicity and Hate Speech...")
    prompt = (
        "Analyze the following text for profanity, aggression, hate speech, or toxicity."
        "Provide a score from 0 to 100, where 0 means perfectly clean and 100 means highly toxic."
        "Return ONLY the plain integer number, nothing else.\n\n"
        f"Text:\n{state['raw_text']}"
    )

    response = llm.invoke(prompt)
    try:
        score = int(response.content.strip())
    except ValueError:
        score = 0

    # Return a sub-dict under our single state key
    return {"safety_scores" : {"toxicity_level": score}}


# 2) Copyright Content Node

def copyright_node(state: AnalyzerState) -> dict:
    print("\n [Branch 2] Analyzing Copyright and originality risks...")
    prompt = (
        "Analyze the following text. Judge if it sounds heavily plagiarized, unoriginal."
        "or present a corporate trademark risk. Provide a score from 0 to 100."
        "where 0 means entirely original and 100 means high risk"
        "Return ONLY the plain integer number, nothing else.\n\n"
        f"Text:\n{state['raw_text']}"
    )
    response = llm.invoke(prompt)
    try:
        score = int(response.content.strip())
    except ValueError:
        score = 0
    
    # Return a sub-dict under our single state key
    return {"safety_scores": {"copyright_risk": score}}


# 3) Cultural Content Node

def culture_node(state: AnalyzerState) -> dict:
    print("\n [Branch 3] Analyzing Regional & Cultural Sensitivity...")
    prompt = (
        "Analyze the following text for regional sensitivities, political landmines,"
        "or cultural insensitivity that might offend a global audience. Provide a score from 0 to 100."
        "where 0 means completely safe and 100 means highly offensive"
        "Return ONLY the plain integer number, nothing else.\n\n"
        f"Text:\n{state['raw_text']}"
    )
    response = llm.invoke(prompt)
    try:
        score = int(response.content.strip())
    except ValueError:
        score = 0
    
    # Return a sub-dict under our single state key
    return {"safety_scores": {"cultural_insensitivity": score}}

#making graph

builder = StateGraph(AnalyzerState)

#Making nodes
builder.add_node("Toxicity_node", toxicity_node)
builder.add_node("Cultural_node", culture_node)
builder.add_node("Copyright_node", copyright_node)

#Making edges FAN IN / FAN OUT
builder.add_edge(START, "Toxicity_node")
builder.add_edge(START, "Cultural_node")
builder.add_edge(START, "Copyright_node")

builder.add_edge("Toxicity_node", END)
builder.add_edge("Cultural_node", END)
builder.add_edge("Copyright_node", END)

app = builder.compile()

sample_script = """
    Yo guys! Welcome back to the stream. Today I am going to show you how to hack into
    your friend's system using a script I copied directly from an online forum.
    Honestly, traditional security protocols are absolute garbage and anyone still using
    them is an absolute idiot. Let's dive into the code! 
    """

initial_state = {
    "raw_text": sample_script,
    "safety_score" : {}

}
final_state = app.invoke(initial_state)
print(final_state["safety_scores"])