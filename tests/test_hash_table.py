import pytest

from dsa.data_structures.hash_table.hash_table import HashTable


def test_put_item():
    table = HashTable[str, int]()

    table.put("Alice", 10)
    table.put("Bob", 20)

    assert table.get("Alice") == 10
    assert len(table) == 2


def test_put_existing_key():
    table = HashTable[str, int]()
    table.put("Alice", 10)
    assert table.get("Alice") == 10
    assert len(table) == 1

    table.put("Alice", 20)
    assert table.get("Alice") == 20
    assert len(table) == 1


def test_delete_item():
    table = HashTable[str, int]()
    table.put("Alice", 10)
    assert table.get("Alice") == 10
    assert len(table) == 1

    table.delete("Alice")
    assert len(table) == 0


def test_hash_table_collision():
    table = HashTable[int, str](capacity=2)

    table.put(0, "Alice")
    table.put(2, "Bob")

    assert len(table) == 2
    assert table.get(0) == "Alice"
    assert table.get(2) == "Bob"


def test_multiple_collisions():
    table = HashTable[int, str](capacity=2)

    table.put(0, "Alice")
    table.put(2, "Bob")
    table.put(4, "Charlie")

    assert len(table) == 3
    assert table.get(0) == "Alice"
    assert table.get(2) == "Bob"
    assert table.get(4) == "Charlie"


def test_hash_table_update():
    table = HashTable[int, str]()

    table.put(1, "Alice")
    table.put(1, "Bob")

    assert len(table) == 1
    assert table.get(1) == "Bob"


def test_hash_table_missing_key():
    table = HashTable[int, str](capacity=2)
    table.put(0, "Alice")

    with pytest.raises(KeyError):
        table.get(2)

    with pytest.raises(KeyError):
        table.get(3)

    with pytest.raises(KeyError):
        table.delete(3)


def test_delete_missing_key():
    table = HashTable[int, str]()

    table.put(1, "Alice")

    with pytest.raises(KeyError):
        table.delete(99)

    assert len(table) == 1
    assert table.get(1) == "Alice"


def test_resizing():
    table = HashTable[int, str](capacity=1)

    table.put(1, "Alice")
    assert table._capacity == 2
    assert table.get(1) == "Alice"
    table.put(2, "Bob")
    assert table._capacity == 4
    assert len(table) == 2
    assert table.get(1) == "Alice"


def test_update_no_resize():
    table = HashTable[int, str](capacity=2)

    table.put(1, "Alice")
    assert table._capacity == 2
    assert table.get(1) == "Alice"
    table.put(1, "Bob")
    assert table._capacity == 2
    assert table.get(1) == "Bob"

def test_delete_collision():
    table = HashTable[int, str](capacity=4)

    table.put(1, "Alice")
    table.put(5, "Bob")

    table.delete(1)

    assert len(table) == 1
    assert not table.contains(1)
    assert table.get(5) == "Bob"


def test_contains_none_value():
    table = HashTable[str, int | None]()

    table.put("alice", None)

    assert table.contains("alice")
    assert not table.contains("bob")