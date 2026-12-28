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
    if not isinstance(data.get("city"), str) or not data["city"].strip():
        raise ValueError("city is missing")
    if isinstance(data.get("people"), bool) or not isinstance(data.get("people"), int) or data["people"] < 1:
        raise ValueError("people must be a whole number above 0")
    return {"city": data["city"].strip().title(), "people": data["people"]}


def build_chain(replies):
    model = FakeListChatModel(responses=replies)
    return prompt | model | JsonOutputParser() | RunnableLambda(validate)


if __name__ == "__main__":
    print(build_chain(['{"city": "vizag", "people": 40}']).invoke({"message": "40 of us in Vizag"}))
