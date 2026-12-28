"""A LangChain chain with a scripted model, so it needs no key and costs nothing."""
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

prompt = ChatPromptTemplate.from_messages([
    ("system", "Reply only with JSON: {{\"city\": text, \"people\": whole number}}"),
    ("human", "{message}"),
])


def validate(data):
    # TODO 2: raise ValueError if city is empty or people is not a whole number above 0.
    # Return the city trimmed and in title case.
    return data


def build_chain(replies):
    model = FakeListChatModel(responses=replies)
    # TODO 1: join prompt, model, JsonOutputParser() and validate with |
    return prompt | model


if __name__ == "__main__":
    print(build_chain(['{"city": "vizag", "people": 40}']).invoke({"message": "40 of us in Vizag"}))
