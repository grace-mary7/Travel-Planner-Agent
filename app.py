import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_mistralai import ChatMistralAI
from langchain_community.tools import DuckDuckGoSearchRun
load_dotenv()
llm=ChatMistralAI(api_key=os.getenv("MISTRAL_API_KEY"),model="mistral-small-latest")
search=DuckDuckGoSearchRun()
@tool
def search_travel(query:str)->str:
    """search hotels , tourist places, restaurants and travel information"""
    return search.run(query)
@tool
def calculate(expression:str)->str:
    """Evaluate a mathematical expression"""
    return str(eval(expression))
@tool
def packing_list(destination:str)->str:
    """Return packing suggestions."""
    return f"""
    packing list for {destination}
    .clothes
    .shoes
    .mobile charger
    .power bank
    .Identity proof
    .medicines
    .water bottle
    .umbrella
    .camera
    """
#creating the agent
agent=create_agent(model=llm,tools=[search_travel,calculate,packing_list],
                   system_prompt=""" 
                   you are an intelligent Travel planning assisstant.
                   Always
                   1. understand the user's destination
                   2.search for tourist places
                   3.search for hotels
                   4.estimate expenses
                   5.calculate total budget
                   6.recomment and itinerary
                   7.suggest packing items
                   8.produce a clean final answer
                    """)
question=input("Enter question")
response=agent.invoke({"messages":[{"role":"user","content":question}]})
print(response["messages"][-1].content)