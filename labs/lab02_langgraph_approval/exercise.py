"""Draft, pause for approval, then send or discard."""
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    topic: str
    draft: str
    approved: bool
    result: str


def build_graph(outbox):
    def draft(state):
        return {"draft": f"Reminder: {state['topic']}"}

    def approve(state):
        # TODO 1: pause with interrupt(), showing the draft under the key "please_check".
        # The value it returns is the person's reply. Only "yes" approves.
        return {"approved": True}

    def send(state):
        outbox.append(state["draft"])
        return {"result": "sent"}

    def discard(state):
        return {"result": "discarded"}

    g = StateGraph(State)
    for name, node in (("draft", draft), ("approve", approve), ("send", send), ("discard", discard)):
        g.add_node(name, node)
    g.add_edge(START, "draft")
    g.add_edge("draft", "approve")
    g.add_edge("approve", "send")  # TODO 2: go to "discard" when not approved
    g.add_edge("send", END)
    g.add_edge("discard", END)
    return g.compile(checkpointer=InMemorySaver())


def thread(name):
    return {"configurable": {"thread_id": name}}


if __name__ == "__main__":
    box = []
    graph = build_graph(box)
    paused = graph.invoke({"topic": "meetup on Saturday"}, thread("demo"))
    print("Paused with:", paused["__interrupt__"][0].value)
    print(graph.invoke(Command(resume="yes"), thread("demo"))["result"], box)
