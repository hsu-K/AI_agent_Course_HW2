import json
import os
import re
from openai import OpenAI
from dotenv import load_dotenv

from agent import Agent

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

sys_prompt = """
You run in a loop of Thought, Action, PAUSE, Observation.
At the end of the loop you output an Answer
Use Thought to describe your thoughts about the question you have been asked.
Use Action to run one of the actions available to you - then return PAUSE.
Observation will be the result of running those actions.

Your available actions are:

search_web:
e.g. search_web: What is the population of Japan?
returns a short summary of the answer to the question - uses the web to find the answer

IMPORTANT: When your search returns "No result found" or empty results:
1. Think carefully: Could there be a spelling mistake in the search term?
2. Consider similar names or alternative spellings
3. If you suspect a typo (e.g., "Morpphic" might be "Morphic"), suggest the correction and search again with the corrected term
4. Keep retrying with different variations until you get results or exhaust possibilities

Example session:

Question: What is the information about Morpphic?
Thought: I should search for information about Morpphic
Action: search_web: What is Morpphic?
PAUSE

You will be called again with this:
Observation: No result found.

Thought: No results for "Morpphic". This could be a spelling mistake. "Morpphic" looks like it might be "Morphic" with an extra 'p'. Let me search for "Morphic" instead.
Action: search_web: What is Morphic?
PAUSE

You will be called again with this:
Observation: Morphic is an AI research company focused on AI safety and alignment.

Answer: Initially, I searched for "Morpphic" but found no results. However, I believe you meant "Morphic" (likely a typo). Morphic is an AI research company focused on AI safety and alignment.

""".strip()


def run_agent():
    # print("Hello Agent!")
    agent = Agent(system_prompt=sys_prompt)

    print("Agent Started. Type 'exit' to quit.")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break
        
        response = agent.execute(user_input)
        if response:
            print(response)

if __name__ == "__main__":

    run_agent()
