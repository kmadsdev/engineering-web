# Step 3: the two programs check the novel themselves, chapter by chapter.
# Run: python3 step3.py
import hashlib
from step1 import CARD, novel, same
from step2 import BadStation, Transport

CHAPTER = 20 * CARD


def deliver(transport, text):
    """Astrid and Bertil: send a chapter, compare its fingerprint, repeat it if it's wrong."""
    done, repeats = [], []
    for start in range(0, len(text), CHAPTER):
        chapter = text[start:start + CHAPTER]
        for attempt in range(5):
            packed = hashlib.sha256(chapter).digest() + chapter       # the fingerprint travels in front
            got = transport.send(packed)
            if got and hashlib.sha256(got[32:]).digest() == got[:32]:
                break
            repeats.append(start // CHAPTER + 1)
        else:
            return None, repeats
        done.append(got[32:])
    return b"".join(done), repeats


if __name__ == "__main__":
    text = novel()
    result, repeats = deliver(Transport(BadStation(), say=lambda line: None), text)
    print("chapters sent again:", repeats)
    print("the same novel:", same(text, result))
    assert same(text, result)
