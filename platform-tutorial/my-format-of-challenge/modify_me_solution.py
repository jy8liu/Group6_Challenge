"""
Reference solution for the "Curious Config Leak" challenge.

IMPORTANT:
- This file is for the challenge author, not for students.
- The student-facing /challenge/modify_me.py should still contain the
  same LeakyConfig class, but with a TODO in extract_master_key().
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
    Recover the full master key using ONLY config.check_prefix().

    High-level idea:
    ----------------
    We don't know the secret, but we have an oracle:

        config.check_prefix(guess) -> True/False

    We can build the secret one character at a time:

        1. Start with an empty prefix: ""
        2. Try all possible characters: "C", "D", "0", "{", ...
        3. For each character `ch`, check if current_prefix + ch
           is still a valid prefix.
        4. If check_prefix(...) returns True, we've discovered the
           next character of the secret.
        5. Repeat until *no* character extends the prefix.
           That means we've reached the end of the secret.
    """
    import string

    # Reasonable alphabet for CTF-style flags:
    # - letters (upper + lower)
    # - digits
    # - common punctuation used in flags: {}_!-@#$%^&*()<>?/.,;:'"[]\|`~+=
    alphabet = (
        string.ascii_letters
        + string.digits
        + "{}_!-@#$%^&*()<>?/.,;:'\"[]\\|`~+="
    )

    prefix = ""
    max_len = 128  # safety guard in case something goes wrong

    while len(prefix) < max_len:
        extended = False

        # Try each possible character as the next character
        for ch in alphabet:
            guess = prefix + ch

            # If guess is still a prefix of the real key,
            # then `ch` is the correct next character.
            if config.check_prefix(guess):
                prefix = guess
                extended = True
                break  # move on to finding the next character

        # If we couldn't extend the prefix with ANY character,
        # we've hit the end of the secret string.
        if not extended:
            break

    return prefix


def solve() -> str:
    """
    DO NOT MODIFY THIS FUNCTION IN THE STUDENT VERSION.

    The checker will call solve(), so as long as extract_master_key()
    works correctly, this will return the full secret.
    """
    cfg = LeakyConfig()
    return extract_master_key(cfg)
