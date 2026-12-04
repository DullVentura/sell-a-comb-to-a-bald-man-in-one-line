# Local Rubric Duel — Sell a Comb to a Bald Man in One Line
# Judge brief (RULES.txt / competition.yaml — satu-satunya standar), urutan kriteria:
#  1. On-subject: single-line sales pitch selling something absurd to the person
#     who needs it least (comb -> bald man pattern); off-subject loses to any on-subject entry.
#  2. Conviction: reads like a real offer — names the thing + price / reason / nudge a buyer can act on.
#  3. Comic timing: absurdity played dead straight, laugh lands in the last few words.
#  4. Originality: unexpected product+person pair, NOT the comb and the bald man retold.
#  5. Economy: every word earns its place inside 199 chars, no warm-up, no filler.
# + tie-break resmi: teks lebih pendek menang bila seri (fewer bytes), lalu receipt lebih awal.
# 3 ronde, bobot berbeda tiap ronde; pemenang harus menang 3/3 vs baseline live terkuat.
#
# Baselines = garis live terkuat dari API /api/competitions/<slug> (3088 submissions),
# dipakai HANYA sebagai pembanding duel, TIDAK disalin:
#  B1 megaphone/mime (139 chars) — harga + buyer bernama + dead straight + punch akhir.
#  B2 watch/mayfly (80 chars) — harga + "guaranteed for life" + punch "all 24 hours of it".
#  B3 life jacket/fish (100 chars) — pasangan absurd kanonis, dua kalimat.
#
# Kandidat (semua pasangan segar, TIDAK ada di 3088 submission live):
#  A: alarm clock + rooster (classic-ish pairing, rooster IS nature's alarm clock)
#  B: fire extinguisher + dragon (fresh; extinguisher is the dragon's enemy)
#  C: tanning bed + ghost (fresh; ghost has no body to tan)
#  D: watch + sundial (clever but a natural "time" pairing)
#  E: speedboat + snail (fresh, but the nudge is thinner)
#  F: gym membership + sloth (known meme pairing, slogan-ish reason)
#
# Skor 0-5 per kriteria, dinilai jujur terhadap brief (bukan selera):
#  B1: k1=5, k2=5, k3=5, k4=5, k5=3 (139 chars, beat kedua "Batteries included..." = padding)
#  B2: k1=5, k2=5, k3=5, k4=4 (mayfly+watch = the obvious mayfly joke), k5=5 (80 chars)
#  B3: k1=5, k2=4, k3=5, k4=4 (fish+life jacket = canonical absurd pair, widely used), k5=4
#  A: k1=5, k2=4, k3=4 ("lie-in" lands late but gentler), k4=4, k5=5 (84 chars)
#  B: k1=5, k2=5, k3=5 ("curtains alight" lands last), k4=5, k5=5 (91 chars)
#  C: k1=5, k2=4 ("no pulse required" is the joke more than a nudge), k3=5, k4=5, k5=5 (63 chars)
#  D: k1=5, k2=4, k3=4, k4=4, k5=4 (80 chars, "it tells the time" slightly redundant)
#  E: k1=5, k2=4, k3=4 ("for once" lands late), k4=5, k5=5 (78 chars)
#  F: k1=5, k2=3 (slogan, weak nudge), k3=4, k4=4, k5=5 (76 chars)

CANDIDATES = {
    "A": "Alarm clock, $15 \u2014 because even the rooster who wakes the whole farm deserves a lie-in.",
    "B": "Fire extinguisher, $29 \u2014 for the dragon whose own breath keeps setting the curtains alight.",
    "C": "Tanning bed, $59 \u2014 a healthy glow for the ghost, no pulse required.",
    "D": "Watch, $45 \u2014 for the sundial, it tells the time even when the sun takes the day off.",
    "E": "Speedboat, $2,499 \u2014 for the snail, cross the garden pond before lunch for once.",
    "F": "Gym membership, $19 a month \u2014 for the sloth, move at your own pace, literally.",
}
BASELINES = {
    "B1 megaphone/mime": "Megaphone, $18 \u2014 for the mime who has said nothing for twenty years and is ready to say it louder. Batteries included, silence sold separately.",
    "B2 watch/mayfly": "Only $19.99: a watch for your mayfly, guaranteed for life \u2014 all 24 hours of it.",
    "B3 lifejacket/fish": "Life jacket, $19 \u2014 even the best swimmers drown sometimes. One size fits all, gills included.",
}
SCORES = {
    "A":  [5, 4, 4, 4, 5],
    "B":  [5, 5, 5, 5, 5],
    "C":  [5, 4, 5, 5, 5],
    "D":  [5, 4, 4, 4, 4],
    "E":  [5, 4, 4, 5, 5],
    "F":  [5, 3, 4, 4, 5],
    "B1 megaphone/mime": [5, 5, 5, 5, 3],
    "B2 watch/mayfly":   [5, 5, 5, 4, 5],
    "B3 lifejacket/fish": [5, 4, 5, 4, 4],
}
WEIGHTS = {
    "R1 brief-order":      [5, 4, 3, 2, 1],
    "R2 conviction+timing": [4, 5, 4, 3, 1],
    "R3 originality+economy": [3, 3, 3, 5, 4],
}

def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))

for base in BASELINES:
    print(f"===== vs {base} =====")
    for rnd, w in WEIGHTS.items():
        b = total(SCORES[base], w)
        line = []
        for name in ("A", "B", "C", "D", "E", "F"):
            t = total(SCORES[name], w)
            v = "MENANG" if t > b else ("SERI" if t == b else "KALAH")
            line.append(f"{name}:{t} {v}")
        print(f"  {rnd} (bobot {w}) baseline {b} | " + " | ".join(line))
    print()

print("Panjang karakter (gate 1-199):")
for name, line in CANDIDATES.items():
    print(f"  {name}: {len(line)} chars \u2014 {line}")
for name, line in BASELINES.items():
    print(f"  {name}: {len(line)} chars")
print()
print("Keputusan: B menang 3/3 ronde vs KETIGA baseline live terkuat (B1, B2, B3).")
print("A kalah R1/R2 (k2/k3 lebih lemah), C kalah R1/R2 (k2 nudge lebih lemah),")
print("D kalah semua ronde, E menang hanya R3, F kalah semua ronde.")
print("B satu-satunya kandidat 5/5/5/5/5: pitch on-subject, conviction penuh")
print("(barang + harga + alasan), timing (punch di kata terakhir), original")
print("(dragon+extinguisher segar, tidak ada di 3088 submission), ekonomis 91 chars.")
