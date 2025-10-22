import os
from strands import Agent, tool
from strands.models.openai import OpenAIModel
from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent
import openai

# --- OpenAI Agent ---
class OpenAIAgent:
    def __init__(self):
        openai.api_key = os.getenv("OPENAI_API_KEY")
    def run(self, prompt):
        from openai import ChatCompletion
        response = ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}]
        )
        return response.choices[0].message.content

# --- LangChain Agent ---
class LangChainAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
        self.agent = initialize_agent(tools=[], llm=self.llm, agent="zero-shot-react-description", verbose=False)
    def run(self, prompt):
        return self.agent.run(prompt)

# --- Strands Agent ---
class StrandsAgent:
    def __init__(self):
        self.model = OpenAIModel(model="gpt-4o-mini")
        @tool
        def greet(name: str) -> str:
            return f"Hello, {name}! Welcome to Strands."
        self.agent = Agent(tools=[greet], model=self.model)
    def run(self, prompt):
        return self.agent(prompt)
