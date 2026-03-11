import pytest
from saying_hello import greeting

def test_greeting_normal_name():
        assert greeting("Charlie") == "Hello, Charlie, nice to meet you!"

def test_greeting_empty_name():
    assert greeting("") == "Hello, , nice to meet you!"

@pytest.mark.xfail(reason="This test is expected to fail because the name in the greeting is hardcoded as 'Joe'")
def test_greeting_different_name():
    assert greeting("Alice") == "Hello, Joe, nice to meet you!"