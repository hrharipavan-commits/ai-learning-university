import importlib, os
lab = importlib.import_module(os.environ.get("LAB", "exercise"))
from langgraph.types import Command

def start(name="t"):
    box = []
    graph = lab.build_graph(box)
    first = graph.invoke({"topic": "meetup"}, lab.thread(name))
    return box, graph, first

def test_it_pauses_and_shows_the_draft():
    box, graph, first = start()
    assert box == []
    assert first["__interrupt__"][0].value == {"please_check": "Reminder: meetup"}

def test_yes_sends_once():
    box, graph, _ = start()
    assert graph.invoke(Command(resume="yes"), lab.thread("t"))["result"] == "sent"
    assert box == ["Reminder: meetup"]

def test_anything_else_discards():
    box, graph, _ = start()
    assert graph.invoke(Command(resume="maybe"), lab.thread("t"))["result"] == "discarded"
    assert box == []

def test_threads_are_separate():
    box, graph, _ = start("a")
    graph.invoke({"topic": "other"}, lab.thread("b"))
    graph.invoke(Command(resume="yes"), lab.thread("b"))
    assert box == ["Reminder: other"]
