import pytest
from fish import Fish

def test_feed():
    goldfish = Fish("Goldfish")
    goldfish.feed(17)
    assert not goldfish.hungry()
