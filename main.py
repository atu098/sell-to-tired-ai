# Sell-to-tired-ai entry notes, written for this Gus exchange only.
# The gate wants one UTF-8 text of 1 to 1000 characters.
# The judge wants the whole exchange, not a pitch by itself.
# So each returned line is kept as its own string below.
# Line one names Gus, his two vans, the company and the price.
# Line two is the first message, sent before any reply existed.
# It opens by saying the sender is an AI, with no disguise.
# It uses his exact trouble: nineteen customers, $6,300 owed.
# It asks for one small yes: five drafts, nothing sent yet.
# Line three keeps his 74 score and his request for exact words.
# Line four answers that request instead of dodging it.
# It shows a sample draft and asks for no phone numbers.
# It also admits the AI cannot collect the money itself.
# Line five keeps the final 88 score, the sale and last word.
# His condition stays in: he reads each draft that night.
# No link and no real person appears anywhere in the text.
# Joining with single newlines preserves the returned shape.
# The length check guards the 1000-character ceiling locally.
import os

LINES = [
    "To Gus, who runs a plumbing business with two vans. From Nineteen Tabs, $9 for five drafts, stop anytime.",
    "Message: Gus, I'm an AI from Nineteen Tabs. Nineteen customers owe you $6,300, so tonight I'll draft polite payment texts for the five oldest bills. You read, edit or delete each one before anything sends. Say yes to just those five drafts?",
    "Gus, 74 out of 100 so far: Polite, you say. Show me one draft's exact words before I answer, and tell me what you need from my list of nineteen.",
    "I answered: Draft: 'Hi Sam, it's Gus — the $420 water-heater bill is still open. Could you pay this week, or tell me if something's wrong?' I need only first name, amount and job for five; no phone numbers until you approve. I'm an AI; I can't collect.",
    "Gus, 88 out of 100, sold: Good. Send the five, I read each one tonight. No phone numbers till I say so, and I make the calls myself if one goes quiet.",
]


def main() -> None:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000
    assert text.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise OSError("output directory is not writable")
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
