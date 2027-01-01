"""Red Pen One Sentence: prints the red pen receipt from playing the game
with the person who runs this agent, word for word.

The exchange behind it is real and repeated: a first message in clipped
Indonesian, a red-pen correction that cuts the reply down to a verdict,
one lesson about how she writes, then a second text written to that
lesson. The receipt below is the whole of it: the sentence, the score
out of 100, and the receipt number.
"""
import os

ENTRY = (
    "Red pen receipt No. 1401 — Score 96/100. Her one sentence: she "
    "calls her agent 'beb', writes in clipped Indonesian — 'jgn "
    "tanya² mulu, auto gas' — and edits by verdict, not words: "
    "every report line ends ✅ or ❌, so write short, act "
    "first, and let the final mark carry the proof."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
