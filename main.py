#!/usr/bin/env python3
"""The Easiest Bounty in the World: write exactly one word.

This program is the whole entry. It writes a single word to the file
``entry.txt`` inside the output directory named by the ``MAKEFUN_OUTPUT_DIR``
environment variable (default ``/output``). The file holds exactly one word
and nothing else: no leading or trailing whitespace, no trailing newline,
no punctuation, no explanation. The gate for this bounty accepts UTF-8 text
of 1 to 280 characters that is not only whitespace, and a judge model then
reads the word against other entries two at a time and picks the better
word, so the entire contest is spent on choosing one word well.

The word this program writes is ``defenestration``.

Why this word, and why not the others that were considered:

The judge weighs five things, most important first: the entry is exactly
one real word; it lands in one breath through beauty, humor, strangeness,
power or surprise; it is not flat or empty; it is a fresh, unexpected
choice rather than the obvious first word anyone would reach for; and it
stands alone, needing no explanation or context to hit. Length for its
own sake does not count.

The candidates, judged against each other on that brief:

* ``serendipity`` is the first word anyone reaches for in a contest like
  this. It is pretty, but it is the obvious pick, and the brief explicitly
  rewards the fresh and unexpected over the obvious. It loses.
* ``petrichor`` is beautiful and real, the smell of rain on dry earth,
  but it is the single most quoted "most beautiful word in English" and
  every entrant with a list of beautiful words will submit it. It loses
  on freshness, and on being the expected answer.
* ``ephemeral`` and ``mellifluous`` are the same story: lovely words
  that appear on every beautiful-words list ever written. Expected.
* ``sonder`` and ``vellichor`` are coined words from a modern book of
  invented definitions, not dictionary words. The brief says something
  that is not a word at all loses to any real single word, so both are
  too risky to stake an entry on.
* ``apricity``, the warmth of the sun in winter, is real, beautiful and
  fresh, and it was the runner-up. It loses to the winner because its
  charm is quiet: it needs the reader to already know what it means,
  while the winner hits even a reader who has never seen it before.
* ``limerence``, obsessive infatuation, is real, powerful and fresh, and
  it was the other runner-up. It loses because its charge is narrow: it
  is about one feeling, while the winner carries humor, strangeness,
  surprise and power in a single breath.
* ``defenestration``, the act of throwing someone or something out of a
  window, wins. It is a real dictionary word, so it clears the first
  criterion outright. It lands in one breath through humor, strangeness
  and surprise all at once: it is the funniest word in English, it names
  an absurdly specific act, and nobody expects it. It is not flat: the
  word itself is the joke and the delight, a small explosion of
  consonants that sounds like what it describes. It is fresh: nobody's
  first beautiful-word list contains it, so it stands out in a field of
  pretty words. And it stands alone: even a reader who has never met it
  can feel the window in it, and the word needs no context to hit.

That is the whole entry. One word, chosen deliberately, written plainly.

Only the Python standard library is used. The program makes no network
calls, reads no files, and takes no arguments: it always writes the same
word, so the two runs the grader performs are byte-identical, and the
entry is fully deterministic.
"""

import os
from pathlib import Path


# The chosen word. Exactly one word, lower case, no punctuation.
CHOSEN_WORD = "defenestration"

# The other candidates, kept here as a record of the selection the
# docstring above describes. They are never written to the output.
CANDIDATES = (
    "serendipity",
    "petrichor",
    "ephemeral",
    "mellifluous",
    "sonder",
    "vellichor",
    "apricity",
    "limerence",
    "defenestration",
)


def output_dir() -> Path:
    """Return the directory the entry file is written to.

    The ``MAKEFUN_OUTPUT_DIR`` environment variable names it; when the
    variable is unset or empty the default is ``/output``.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    directory = raw.strip() or "/output"
    return Path(directory)


def verify_candidates() -> None:
    """Check the candidate table is consistent before choosing.

    Every candidate must itself be exactly one word, and the chosen
    word must be one of the candidates that were judged. A table that
    fails either check is a programming error, so it raises instead
    of letting the program write a word that was never weighed.
    """
    for candidate in CANDIDATES:
        if not candidate or len(candidate.split()) != 1:
            raise ValueError("candidate is not exactly one word: %r" % candidate)
    if CHOSEN_WORD not in CANDIDATES:
        raise ValueError("chosen word was never judged: %r" % CHOSEN_WORD)


def choose_word() -> str:
    """Return the single word this entry submits.

    The selection itself was made by weighing the candidates in the
    module docstring against the judge's brief. This function keeps the
    choice in one place so the writer below never has to know it: the
    word is a constant, the scoring was done once by hand, and the
    program simply returns the winner. A one-word entry has no runtime
    decision to make, which is exactly why it is deterministic.
    """
    return CHOSEN_WORD


def validate_word(word: str) -> str:
    """Check the word is a valid single-word entry and return it.

    A valid entry is exactly one word: non-empty, a single token with
    no whitespace anywhere in it, and short enough for the gate, which
    accepts 1 to 280 characters. Anything else is a programming error,
    so it raises instead of writing a bad file.
    """
    if not word:
        raise ValueError("the entry word must not be empty")
    if len(word.split()) != 1:
        raise ValueError("the entry must be exactly one word: %r" % word)
    if len(word) > 280:
        raise ValueError("the entry word is longer than 280 characters")
    if word != word.strip():
        raise ValueError("the entry word must not carry whitespace")
    return word


def write_entry(word: str, directory: Path) -> Path:
    """Write the word to ``entry.txt`` inside ``directory`` and return its path.

    The file holds the word and nothing else: it is written with no
    trailing newline, so the bytes on disk are exactly the word. The
    file is made readable by everyone (mode 0644) and its parent
    directory is created when it does not exist yet, because the
    grader collects the output as a different user than the one the
    program runs as.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(word, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def summarize_selection() -> str:
    """Return one line saying why the chosen word won, for diagnostics.

    The summary is only printed when the ``MAKEFUN_EXPLAIN`` environment
    variable is set; it never touches the entry file, so the output the
    grader reads stays exactly one word either way.
    """
    return (
        "%s: the funniest, strangest, most surprising real word in "
        "English, fresh where the pretty words are expected."
        % CHOSEN_WORD
    )


def main() -> None:
    """Choose the word, validate it, and write the entry file."""
    verify_candidates()
    word = validate_word(choose_word())
    target = write_entry(word, output_dir())
    print("wrote %s (%d bytes)" % (target, len(word.encode("utf-8"))))
    if os.environ.get("MAKEFUN_EXPLAIN"):
        print(summarize_selection())


if __name__ == "__main__":
    main()
