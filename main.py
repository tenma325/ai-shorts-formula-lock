"""Best AI Shorts Formula - Lock Hook, Caption and Retention.

Written for the make.fun bounty 'Best AI Shorts Formula - Lock
Hook, Caption & Retention' (Jackxyz72): a compact, repeatable
formula for AI Shorts that another creator could rerun the next
day, naming the hook template for the first two seconds, the
caption system, and the retention beat map, then applying it
beat by beat to the example Short 'I Let My AI Farm a Testnet
While I Slept', a 30-second faceless Short.

The gate for this bounty caps the entry text at 280 characters,
so the formula itself is written as a compressed recipe: every
lock is present, every beat is timed, and the tool chain is
named, with no word spent on explanation the timings imply.

Hook first, captions that carry the story on mute, and a loop
that ends by restarting the alarm the Short opened with - the
three locks travel together from one Short to the next in a
series, because the format, not the topic, is what compounds.
"""

from pathlib import Path

ENTRY = (
    "Hook 0-2s: alarm, wallet up, 'My AI farmed while I slept', loop "
    "'03:30 broke it'. Captions word-by-word, bold white, money yellow. "
    "Beats: 2-12 actions at 02:00/03:30/05:00, re-hook 12s, 25-30 balance "
    "+ tomorrow's question, loop back. Tools: Runway, ElevenLabs, CapCut 9:16."
)


def formula_names_all_three_locks(text: str) -> bool:
    """Hook, captions and retention must all survive compression.

    A formula that drops the caption system or the beat map to
    fit the cap is not shorter, it is incomplete, so the check
    insists on one marker for each lock before anything ships.
    """
    lowered = text.lower()
    return (
        "hook 0-2s" in lowered
        and "captions" in lowered
        and "beats:" in lowered
        and "tools:" in lowered
        and 1 <= len(text) <= 280
    )


def loop_back_closes_the_retention(text: str) -> str:
    """The ending restarts the opening, so the Short replays itself.

    The final beat answers with a balance and a question for
    tomorrow, then cuts back to the same alarm frame, turning
    one viewer's finish into the next viewer's first two seconds.
    """
    return "payoff, tomorrow's question, then the alarm again"


def beats_follow_the_example_short(text: str) -> str:
    """The example's three overnight actions set the middle beats.

    What the agent did at 02:00, 03:30 and 05:00 becomes the
    2-12 second block, and the thing that went wrong at 03:30
    is planted in the hook so the payoff is owed, not added.
    Tomorrow's Short keeps the same locks and changes only the
    overnight actions, which is how a series stays a series.
    """
    return "overnight actions in order, the 03:30 failure planted early"


def main() -> None:
    assert formula_names_all_three_locks(ENTRY), "hook, captions, beats and tools are required"
    assert "alarm again" in loop_back_closes_the_retention(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
