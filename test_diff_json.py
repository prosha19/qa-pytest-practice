import json
from json_tools import diff_json

def write_json(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")

def test_diff_json_finds_all_differences(tmp_path):
    a = tmp_path / "a.json"
    b = tmp_path / "b.json"
    write_json(a, {"hp": 100, "mana": 50, "name": "Hero"})
    write_json(b, {"hp": 80, "name": "Hero", "armor": 10})

    result = diff_json(a, b)

    assert result == {
        "only_in_a": ["mana"],
        "only_in_b": ["armor"],
        "changed": ["hp"],
    }

def test_diff_json_identical_files(tmp_path):
    a = tmp_path / "a.json"
    b = tmp_path / "b.json"
    write_json(a, {"hp": 100, "mana": 50, "name": "Hero"})
    write_json(b, {"hp": 100, "mana": 50, "name": "Hero"})

    result = diff_json(a, b)

    assert result == {
        "only_in_a": [],
        "only_in_b": [],
        "changed": [],
    }

def test_diff_json_completely_different_keys(tmp_path):
    a = tmp_path / "a.json"
    b = tmp_path / "b.json"
    write_json(a, {"hp": 100, "mana": 50, "name": "Hero"})
    write_json(b, {"dexterity": 50, "intelligence": 10, "strength": 10})

    result = diff_json(a, b)

    assert result == {
        "only_in_a": ["hp", "mana", "name"],
        "only_in_b": ["dexterity", "intelligence", "strength"],
        "changed": [],
    }
def test_diff_json_only_one_common_key_changed(tmp_path):
    a = tmp_path / "a.json"
    b = tmp_path / "b.json"
    write_json(a, {"hp": 100, "mana": 50, "name": "Hero"})
    write_json(b, {"hp": 100, "mana": 30, "name": "Hero"})  

    result = diff_json(a, b)

    assert result == {
        "only_in_a": [],
        "only_in_b": [],
        "changed": ["mana"],
    }