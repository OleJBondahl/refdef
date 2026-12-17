"""FREE_LABEL names the action that removes it."""

import pytest

import refdef
from refdef import Aspect

CASES = [
    ("-K 1", "remove the space"),
    ("-Room 1", "remove the space"),
    ("-CAB", "add a number after the letters"),
    ("-K_1", "use only letters, then a number"),
]


@pytest.mark.parametrize(("text", "action"), CASES)
def test_free_label_message_names_the_action(text, action):
    """Each free label says what to do, not only what is wrong."""
    result = refdef.parse(text, bare=Aspect.FUNCTION)
    free = [issue for issue in result.issues if issue.code.value == "free_label"]
    assert len(free) == 1
    assert action in free[0].message
