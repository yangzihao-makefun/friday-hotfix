import os

# A real commit subject: type, scope, what broke, fixed.
# Double-charging cards is the concrete failure.
# "Root cause was mine" owns it without grovelling.
# Rollback ready is the detail reviewers want.
# The apology to everyone's Friday carries the hour.
# No pun bolted on; the timing is the joke.
# Hard words, few of them, sharpness first.
# It would survive being read in a real git log.
# Revised: scope prefix kept, apology kept short.
LINE = (
    "fix(payments): stop double-charging cards; root cause was mine, "
    "rollback ready, sorry to everyone's Friday"
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
