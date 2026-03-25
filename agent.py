import os
import re
import json
from dotenv import load_dotenv
from openai import OpenAI

from tools import available_functions

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class Agent:
    def __init__(self, system_prompt = ""):
        self.system_prompt = system_prompt
        self.messages = []
        if self.system_prompt:
            self.messages.append({"role": "system", "content": self.system_prompt})

    def execute(self, query):
        iteration = 0
        action_re = re.compile(r'^Action: (\w+): (.*)$')
        # answer_re = re.compile(r'^Answer: (.*)$')
        self.messages.append({"role": "user", "content": query})
        now_response = None
        while iteration < 5:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=self.messages,
            )
            response_msg = response.choices[0].message
            now_response = response_msg.content
            print(f"Response: {response_msg.content}")
            self.messages.append({"role": "assistant", "content": response_msg.content})

            actions = [
                action_re.match(a)
                for a in response_msg.content.split('\n')
                if action_re.match(a)
            ]

            if actions:
                action, action_input = actions[0].groups()
                if action not in available_functions:
                    raise Exception("Unknown action")
                print(" ---running {} {}".format(action, action_input))
                observation = available_functions[action](action_input)
                # print(observation)
                self.messages.append({"role": "user", "content": observation})
            else:
                if "Answer:" in response_msg.content:
                    print("----------------------------------")
                    return response_msg.content.split("Answer:")[1].strip()
                else:
                    self.messages.append({"role": "user", "content": response_msg.content})

            iteration += 1
        print("----------------------------------")
        return now_response.strip()


            