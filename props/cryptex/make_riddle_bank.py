"""Riddle bank: several riddles for EVERY possible ring answer (10 ministry icons, digits 0-9), so codes can be
chosen freely and the matching cards picked from the stack.

Run: python3 props/cryptex/make_riddle_bank.py
  -> riddle_bank_cards.pdf  guest cards, 64 x 70 mm, 12 per A4 (same layout as riddle_cards.pdf).
                             Each card has blank CAPSULE ___ / RING ___ lines: fill in by pen after choosing.
                             Only a small number on the card, no answer.
  -> riddle_bank_KEY.pdf    crew only: number -> answer, difficulty, where the answer is found.
Sources used: passport (p.2, p.5, p.8, 8 pages), quest cards (easy = 1 stamp, chain FINALE = 5, D1 "7 data centres"),
the night (top 3 at 23:30, OZONE), and the ONE printed bible (lore/book_of_ecotopia.txt). Check facts there if edited.
No em or en dashes. Words guests see say "rebel"; chain cards say "hacker", so riddles about a chain card say hacker.
"""
import html
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_riddle_cards as RC  # noqa: E402  (layout, crop marks, icons, render)

E, M_, H = "easy", "medium", "hard"
BOOK = "The Book of Ecotopia (the one copy)"
P5 = "passport page 5 (THE TEN MINISTRIES, 2 rows of 5)"

# (answer, difficulty, source, riddle lines)
RIDDLES = [
    # ---------------- ministry icons
    ("PURITY", E, "canon mandate", ["What enters your body is our concern, dear.", "Clean plates. Honest appetites. We recommend pulse paste."]),
    ("PURITY", M_, P5, ["Open your passport to the night.", "Among the ten, top row, the first."]),
    ("PURITY", H, BOOK, ["Find the one Book.", "Against the plague of the empty plate, R.E.I.G.N. raised a Ministry. Which?"]),
    ("RADIANCE", E, "canon mandate", ["We keep the daylight and the warmth.", "We schedule your rest. Your glow has been measured."]),
    ("RADIANCE", M_, P5, ["Open your passport to the night.", "Among the ten, top row, second from the left."]),
    ("RADIANCE", H, BOOK, ["The Book tells of a plague of darkness, when the grid gave out.", "Which Ministry was raised against it?"]),
    ("RADIANCE", H, "chain card H3 (Hacker step 3)", ["Before the captive is corrected in the Kinderkamer, they must confess, loudly, to the right citizens.", "Whose citizens receive the confession, and glow?"]),
    ("BREATH", E, "canon mandate", ["Every sigh you let go is counted, dear.", "Exhale gently. It is all on record."]),
    ("BREATH", M_, P5, ["Open your passport to the night.", "Among the ten, top row, the one in the middle."]),
    ("BREATH", H, BOOK, ["In the Book, smoke from the burning forests hung over the cities.", "Which Ministry was raised against the heavy air?"]),
    ("FLOW", E, "canon mandate", ["Every answer you gave at the door was paid for in water.", "Which Ministry did the conversion?"]),
    ("FLOW", M_, P5, ["Open your passport to the night.", "Among the ten, top row, fourth from the left."]),
    ("FLOW", H, BOOK, ["In the Book, the first plague dried the great rivers.", "Which Ministry was raised against it?"]),
    ("LIGHT", E, "canon mandate", ["Own nothing you cannot carry, dear.", "Walk so softly the floor forgets you, and leave no more behind than a fallen leaf."]),
    ("LIGHT", M_, P5, ["Open your passport to the night.", "Among the ten, top row, the last one."]),
    ("LIGHT", H, BOOK, ["The Book names a plague of the weight of things.", "Which Ministry teaches you to carry little?"]),
    ("INDUSTRY", E, "canon mandate", ["Many hands, one hive.", "Dancing counts as renewable energy."]),
    ("INDUSTRY", M_, P5, ["Open your passport to the night.", "Among the ten, lower row, the first."]),
    ("INDUSTRY", H, BOOK, ["In the Book, the sixth plague was idleness.", "Which Ministry was raised against it?"]),
    ("HUMUS", E, "canon mandate + passport p.8", ["All things go back to the soil, dear.", "Even your records, on the nineteenth of December."]),
    ("HUMUS", M_, P5, ["Open your passport to the night.", "Among the ten, lower row, second from the left."]),
    ("HUMUS", H, BOOK, ["In the Book, mountains of plastic rose and nothing returned to the soil.", "Which Ministry was raised against the heap that never rots?"]),
    ("HUMUS", H, "chain card H4 (Hacker step 4)", ["When the hacker has confessed and been corrected, someone walks them to where all things return.", "Whose citizens watch the renewal?"]),
    ("SERVICE", E, "canon mandate", ["Places are given, not taken.", "Every citizen in their box, every box in its place."]),
    ("SERVICE", M_, P5, ["Open your passport to the night.", "Among the ten, lower row, the one in the middle."]),
    ("SERVICE", H, BOOK, ["In the Book, the queues went in every direction at once.", "Which Ministry was raised against disorder?"]),
    ("VIGILANCE", E, "canon mandate", ["We keep the list. Every concern is heard.", "Every single one. Please keep your evenings free."]),
    ("VIGILANCE", M_, P5, ["Open your passport to the night.", "Among the ten, lower row, fourth from the left."]),
    ("VIGILANCE", H, BOOK, ["In the Book, the ninth plague was the lie.", "Which Ministry was raised against it?"]),
    ("JOY", E, "canon mandate", ["My smile is never taken off.", "Celebration is not required. It is mandatory."]),
    ("JOY", M_, P5, ["Open your passport to the night.", "Among the ten, lower row, the last one."]),
    ("JOY", H, BOOK, ["The Book ends its plagues with sorrow, which plants no trees.", "Which Ministry was raised against it?"]),
    # ---------------- digits
    ("0", E, "passport p.8 (FINAL BALANCE)", ["Everything above this number counts for your Ministry.", "The last page of your passport says so."]),
    ("0", M_, BOOK + ", Third Book", ["A cheat is corrected, gently.", "But how many credits does a cheat lose? The Book knows."]),
    ("0", H, BOOK + ", Genesis ch. 8", ["Since the morning the voice gave its name,", "how many difficult decisions has a citizen had to make?"]),
    ("1", E, "the safe word (passport, customs)", ["How many words stop all play at once?"]),
    ("1", E, "quest cards / Third Book", ["How many stamps does an easy deed earn, dear?"]),
    ("1", M_, BOOK + ", cover", ["How many Books of Ecotopia exist?", "Read its cover."]),
    ("2", E, "passport p.2", ["On which page of your passport is your carbon debt written?"]),
    ("2", M_, BOOK + ", Genesis ch. 2", ["In the Book, how many brothers quarrelled over the first field?"]),
    ("2", M_, BOOK + ", Genesis ch. 10", ["On how many boards was the Law carried down?"]),
    ("3", E, "the night / passport p.8", ["How many Ministries may compete for Ascension?"]),
    ("3", M_, BOOK + ", Genesis ch. 7", ["How many times was the dove sent out from the Ark?"]),
    ("3", M_, BOOK + ", Genesis ch. 10", ["How many commands did R.E.I.G.N. add to the Articles?"]),
    ("4", E, BOOK + ", Genesis ch. 10 / website", ["How many Articles of Nurturing are there?"]),
    ("4", M_, BOOK + ", Fifth Book", ["How many beasts came up out of the sea in the Warden's vision?"]),
    ("4", H, BOOK + ", Third Book", ["Your debt was counted from how many parts?", "The Book shows the sum."]),
    ("5", M_, "chain FINALE cards (H4, D3, S3)", ["How many stamps does the last step of a chain pay?"]),
    ("5", M_, BOOK + ", Genesis ch. 6", ["Ninety-five of every hundred did not survive the Withering.", "How many did?"]),
    ("5", H, BOOK + ", contents", ["How many Books does the Book of Ecotopia hold, before its Appendix?"]),
    ("6", E, "the capsule itself", ["How many rings does this capsule have?"]),
    ("6", M_, BOOK + ", Second Book", ["In the Book, the river rose fourteen centimetres.", "In how many hours?"]),
    ("6", H, BOOK + ", Genesis ch. 5", ["In the Book's list of plagues,", "which number is idleness?"]),
    ("7", M_, "chain card D1 / rebel card RB11", ["How many data centres does R.E.I.G.N. keep in this house?"]),
    ("7", M_, BOOK + ", Genesis ch. 7", ["The dove came back with nothing.", "How many days did the Warden wait before sending it again?"]),
    ("7", H, BOOK + ", Genesis ch. 5", ["In the Book's list of plagues,", "which number is the heap that never rots?"]),
    ("8", E, "the passport", ["How many pages does your passport have?"]),
    ("8", M_, BOOK + ", Genesis", ["In which chapter of Genesis does the voice speak from the top of the ladder?"]),
    ("8", H, BOOK + ", Genesis ch. 3", ["Each of them said: my one fire is small.", "How many billion of them were there?"]),
    ("9", M_, "the ten ministries", ["How many Ministries are not your own?"]),
    ("9", M_, BOOK + ", Genesis ch. 5", ["Which plague was the lie?", "Its number, from the Book."]),
    ("9", H, BOOK + ", plate of Genesis ch. 8", ["Find the plate of the ladder of light.", "Its number is written the old way. Write it the new way."]),
]
ORDER_CARDS = 6  # one ring-order card per capsule
ORDER = ["Ring one sits at the end cap.", "Read away from it."]

DIFF = {E: "easy", M_: "medium", H: "hard"}
CSS_EXTRA = """
.blank { display:flex; gap:2mm; justify-content:center; margin-top:.8mm; font-family:'Archivo Black',sans-serif; font-size:8.5pt; letter-spacing:.6px }
.blank span { border-bottom:.35mm solid #fff; min-width:9mm; display:inline-block }
.nid { font-size:6pt; font-weight:800; text-align:right; margin-top:.4mm }
"""


def card(num, lines, order=False):
    body = "".join(f"<p>{html.escape(x)}</p>" for x in lines)
    return (f'<div class="card"><div class="hd"><div class="org">R.E.I.G.N. &middot; DATA CENTRE</div>'
            f'<div class="blank">CAPSULE <span></span> RING <span></span></div></div>'
            f'<div class="q{" order" if order else ""}">{body}</div>'
            f'<div class="ft">{RC.LEAVE}</div><div class="nid">#{num:02d}</div></div>')


def main():
    for a, d, s, lines in RIDDLES:
        for t in lines + [s]:
            assert "—" not in t and "–" not in t, t
    items = [(r, False) for r in RIDDLES] + [(("RING ORDER", E, "assembly: ring 1 next to the end cap", ORDER), True)] * ORDER_CARDS
    random.Random(28112026).shuffle(items)
    numbered = [(i + 1, r, o) for i, (r, o) in enumerate(items)]
    per = RC.COLS * RC.ROWS
    sheets = []
    for i in range(0, len(numbered), per):
        chunk = numbered[i:i + per]
        marks, x0, y0 = RC.crop_marks(-(-len(chunk) // RC.COLS))
        cs = "".join(card(n, r[3], o) for n, r, o in chunk)
        sheets.append(f'<div class="sheet">{marks}<div class="grid" style="left:{x0}mm;top:{y0}mm">{cs}</div></div>')
    doc = (f'<!doctype html><html><head><meta charset="utf-8"><title>Riddle bank cards</title>'
           f'<style>{RC.CSS}{CSS_EXTRA}</style></head><body>{"".join(sheets)}</body></html>')
    p1 = os.path.join(HERE, "riddle_bank_cards.html")
    open(p1, "w", encoding="utf-8").write(doc)
    # crew key, sorted by answer so you can pick per ring
    order = ["PURITY", "RADIANCE", "BREATH", "FLOW", "LIGHT", "INDUSTRY", "HUMUS", "SERVICE", "VIGILANCE", "JOY"] + [str(d) for d in range(10)] + ["RING ORDER"]
    rows = sorted(numbered, key=lambda x: (order.index(x[1][0]), x[0]))
    seen, trs = set(), []
    for n, (a, d, s, lines), o in rows:
        if o and a in seen:
            continue
        seen.add(a)
        nums = ", ".join(f"#{m:02d}" for m, r, oo in numbered if oo) if o else f"#{n:02d}"
        trs.append(f"<tr><td><b>{html.escape(a)}</b></td><td>{nums}</td><td>{DIFF[d]}</td><td>{html.escape(' '.join(lines))}</td><td>{html.escape(s)}</td></tr>")
    key = f"""<!doctype html><html><head><meta charset="utf-8"><title>Riddle bank KEY</title><style>
@page{{size:A4 portrait;margin:10mm}} body{{font-family:'DejaVu Sans Condensed','DejaVu Sans',sans-serif;font-size:7.6pt;color:#000}}
h1{{font-size:13pt;background:#000;color:#fff;padding:1.5mm 2.5mm;margin:0 0 2mm}} p{{margin:0 0 2mm}}
table{{border-collapse:collapse;width:100%}} th,td{{border:.6px solid #000;padding:.8mm 1.2mm;text-align:left;vertical-align:top}}
th{{background:#000;color:#fff}} tr{{break-inside:avoid}}</style></head><body>
<h1>CRYPTEX RIDDLE BANK &middot; CREW ONLY &middot; ANSWER KEY</h1>
<p><b>How to use:</b> choose each capsule's code, then for every ring pick one card whose answer is that ring's symbol.
Write the capsule letter and ring number on the card by pen. Put one ring-order card with each capsule's set. Never show this sheet to guests.
Hard riddles marked <i>Book</i> send citizens to the one copy of The Book of Ecotopia: make sure it is somewhere they can read it.
Chain-card riddles (H3, H4) only work if the Hacker chain is handed out.</p>
<table><tr><th>Answer</th><th>Card</th><th>Level</th><th>Riddle</th><th>Answer is found in</th></tr>{''.join(trs)}</table></body></html>"""
    p2 = os.path.join(HERE, "riddle_bank_KEY.html")
    open(p2, "w", encoding="utf-8").write(key)
    RC.render([p1, p2])
    print(f"{len(numbered)} cards on {len(sheets)} sheets -> {p1[:-5]}.pdf ; key -> {p2[:-5]}.pdf")


if __name__ == "__main__":
    main()
