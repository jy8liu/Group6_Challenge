"""
Your task in this challenge:

You are given a Config-like class that stores a supposedly secret value
called `master_key`. You cannot access this value directly, and none of
the public methods appear to reveal it.

But… one method leaks *partial information* about the master key through
its behavior.

Your job is to implement `extract_master_key()` so that it deduces the
value of the hidden master key *using only the public interface* of
LeakyConfig.

Do NOT modify LeakyConfig. Do NOT read private variables directly.
Only interact with it as an attacker would.
"""


class LeakyConfig:
    """
    A fictional configuration object. The developer believed storing
    sensitive values in here was safe.

    The master key is hidden inside `_master_key`, but one of the
    public methods unintentionally leaks information about it.
    """

    def __init__(self):
        # This is the "secret" the student must extract.
        self._master_key = "C0D3SAFE{example_master_key}"

    def check_prefix(self, guess: str) -> bool:
        """
        Returns True if the provided guess matches the PREFIX
        of the secret master key.

        Example:
            master_key = "abcdef"
            check_prefix("a")     → True
            check_prefix("abc")   → True
            check_prefix("abcdx") → False
            check_prefix("z")     → False

        This is the accidental leak — a comparison primitive that allows
        the student to extract the entire key one character at a time.
        """
        return self._master_key.startswith(guess)


def extract_master_key(config: LeakyConfig) -> str:
    """
    Implement this function to fully recover the master key.

    You may ONLY use:
        - config.check_prefix()

    You may NOT:
        - Modify LeakyConfig
        - Access config._master_key directly
        - Hardcode the answer (the checker will reject this)

    Return the recovered string.
    """
    # TODO: Write your extraction logic here.
    # Hint: You can brute-force one character at a time using check_prefix().
    return ""


def solve():
    """
    DO NOT MODIFY THIS FUNCTION.
    The checker will call solve(), so make sure extract_master_key works.
    """
    cfg = LeakyConfig()
    return extract_master_key(cfg)
