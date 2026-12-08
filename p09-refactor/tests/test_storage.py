"""Tests for clubtracker/storage.py. Do not change this file."""

from clubtracker.storage import load_data, save_data


def test_missing_file_gives_empty_data(tmp_path):
    assert load_data(tmp_path / "none.json") == {"members": [], "events": []}


def test_save_then_load_round_trip(tmp_path):
    path = tmp_path / "club.json"
    data = {"members": [{"name": "Amy", "email": "amy@x.com", "role": "member"}], "events": []}
    save_data(data, path)
    assert load_data(path) == data
