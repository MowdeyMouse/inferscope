import pytest

from inferscope.hashing import canonical_json, run_id, sha256_file


def test_sha256_file_matches_published_vector(tmp_path):
    path = tmp_path / "abc.bin"
    path.write_bytes(b"abc")
    assert sha256_file(path) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_key_order_does_not_change_run_id():
    assert run_id({"a": 1, "b": {"c": 2, "d": 3}}) == run_id({"b": {"d": 3, "c": 2}, "a": 1})


def test_changed_value_changes_run_id():
    assert run_id({"ctx": 2048}) != run_id({"ctx": 4096})


def test_int_and_float_are_different_configs():
    assert run_id({"temperature": 0}) != run_id({"temperature": 0.0})


def test_run_id_is_12_hex_characters():
    value = run_id({"model": "x"})
    assert len(value) == 12
    int(value, 16)


def test_nan_is_rejected():
    with pytest.raises(ValueError):
        canonical_json({"x": float("nan")})
