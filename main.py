import os

# Works on My Machine: one funny line, 280 maximum.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The premise is the oldest excuse in software, so
#   the only way to win freshness is to confess what
#   "my machine" actually was: a toy database, a
#   loopback network, and zero real users.
# - Three escalating specifics, each one a real
#   reason production behaves differently: data
#   volume, network distance, and human beings.
# - The last item is the punchline, so "users" goes
#   at the very end where the laugh lands; reversing
#   the list would spend the joke in the middle.
# - Voice is deadpan confession, not defensiveness:
#   the speaker is not arguing, just describing the
#   tiny laboratory where everything was true.
# - Cut candidates about Docker and "ship my laptop":
#   they are the first jokes everyone reaches for,
#   and this bounty judges freshness explicitly.

LINE = (
    "It worked on my machine, where the database was three rows, "
    "the network was localhost, and nobody had yet invented users."
)


# Revision: 121/280 chars checked; short on purpose, the
# three-item escalation needs no fourth item diluting it.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
