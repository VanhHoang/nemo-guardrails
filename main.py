from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("api_key")
BASE_URL = os.getenv("base_url")
MODEL = os.getenv("model")


from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# Define the LLM 
llm = ChatOpenAI(
    model=MODEL,
    api_key=API_KEY,
    base_url=BASE_URL
)

# Define the prompt and output parser
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are world class technical documentation writer."),
    ("user", "{input}")
])
output_parser = StrOutputParser()

# Create the chain
chain = prompt | llm | output_parser

print(chain.invoke({"input": "Where is Vietnam in Southeast Asia?"}))


from nemoguardrails import RailsConfig
from nemoguardrails.integrations.langchain.runnable_rails import RunnableRails

# Load the guardrails configuration
config = RailsConfig.from_path("config")

# Create the RunnableRails instance
guardrails = RunnableRails(config, llm=llm)


#Option 1: Using the pipe operator
chain_with_guardrails = guardrails | chain
print(chain_with_guardrails.invoke({"input": "Where is Vietnam in Southeast Asia?"}))

#Option 2: Using the runnable parameter
# chain_with_guardrails = RunnableRails(config, runnable=chain, llm=llm)
# print(chain_with_guardrails.invoke({"input": "Where is Vietnam in Southeast Asia?"}))