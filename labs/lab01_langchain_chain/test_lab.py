import importlib, os
lab = importlib.import_module(os.environ.get("LAB", "exercise"))
import pytest

def test_happy_path():
    chain = lab.build_chain(['{"city": " vizag ", "people": 40}'])
    assert chain.invoke({"message": "x"}) == {"city": "Vizag", "people": 40}

def test_prompt_contains_message():
    text = lab.prompt.invoke({"message": "40 of us"}).to_messages()[-1].content
    assert text == "40 of us"

@pytest.mark.parametrize("bad", ['{"city": "", "people": 3}', '{"city": "Vizag", "people": "3"}', '{"city": "Vizag"}'])
def test_bad_data_is_refused(bad):
    with pytest.raises(ValueError):
        lab.build_chain([bad]).invoke({"message": "x"})

def test_batch():
    chain = lab.build_chain(['{"city": "guntur", "people": 2}'])
    assert len(chain.batch([{"message": "a"}, {"message": "b"}])) == 2
