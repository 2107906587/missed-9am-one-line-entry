"""One-line entry for the 'Missed the 9 AM Call?' bounty.

The joke is built around a very ordinary remote-work failure:
the speaker was punctual, prepared, and completely in the wrong
meeting.  That keeps the excuse believable while making the
speaker, rather than an alarm clock or traffic, the problem.

Design notes for this entry:
- The opening is a plain apology, as a real message would be.
- The 8:59 timestamp shows effort instead of laziness.
- Presenting for six minutes raises the embarrassment without
  needing a second scene or a second excuse.
- A stale meeting link is a specific, recognisable detail.
- The final words land on the empty link, so the reversal is
  saved for the end instead of being explained afterwards.
- Only one scene is used; there is no second excuse stacked on.

Running this module writes the entry, and nothing else, to
/output/entry.txt using UTF-8 encoding.  The output directory
is created first so the script also works in a fresh container
where /output may not exist yet.
"""

from pathlib import Path


# The complete contest entry.  Keep this as a single line and
# within the bounty's 1-120 character limit.
ENTRY = "Sorry I missed the 9 AM call — I joined at 8:59 and presented for 6 minutes to last Tuesday's empty link."


def main() -> None:
    """Write ENTRY exactly as defined above to /output/entry.txt.

    No trailing newline or extra decoration is added, because
    the expected output is the entry text itself.  Parent
    directories are created with exist_ok=True so repeated runs
    are harmless and do not raise if the folder is already there.
    """
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
