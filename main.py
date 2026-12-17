"""The nuclear option for a thread that will not die: attach Christmas dinner to the next keystroke."""
import pathlib

THREAT = "New rule: whoever types next hosts Christmas, pays for everyone, and explains this thread to Grandma."
assert len(THREAT) <= 280
assert len(THREAT.split()) <= 25


def post_and_walk_away() -> str:
    destinations = [pathlib.Path("/output/entry.txt"), pathlib.Path("output/entry.txt")]
    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(THREAT + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    else:
        raise OSError("nowhere to post the reply")
    return THREAT


if __name__ == "__main__":
    print(post_and_walk_away())
