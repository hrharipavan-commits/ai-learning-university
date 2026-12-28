import importlib, os
lab = importlib.import_module(os.environ.get("LAB", "exercise"))
import asyncio, json

def call(city):
    return asyncio.run(lab.ask(city))

def test_the_client_discovers_the_tool():
    assert call("Vizag")["tools"] == ["find_members"]

def test_at_most_five_names_and_the_true_total():
    data = json.loads(call(" vizag ")["text"])
    assert data["total"] == 6 and len(data["names"]) == 5

def test_no_contact_details_leave():
    assert "@" not in call("Vizag")["text"]

def test_empty_city_is_an_error_message_not_a_crash():
    assert call("  ")["error"] is True
