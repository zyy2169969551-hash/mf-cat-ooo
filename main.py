"""Cat's out-of-office auto-reply, written to /output/entry.txt."""

from pathlib import Path

AUTO_REPLY = (
    "Out of office: my human is on vacation, so all urgent matters will be "
    "handled by knocking them off the counter until they stop being urgent."
)
CHAR_LIMIT = 200


def validate(reply: str) -> str:
    if len(reply) > CHAR_LIMIT:
        raise SystemExit(f"reply too long: {len(reply)}/{CHAR_LIMIT} chars")
    if not reply.startswith("Out of office:"):
        raise SystemExit("an auto-reply should announce itself")
    return reply


def main() -> None:
    import os

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(AUTO_REPLY) + "\n", encoding="utf-8")
    print(AUTO_REPLY)


if __name__ == "__main__":
    main()
