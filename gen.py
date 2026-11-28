#!/usr/bin/env python3
"""Render three 1024x1024 variants summing up the world news of
Saturday 28 November 2026. Deterministic: no network, no clock, no
randomness, no timestamps in the output.

Usage:
    python3 gen.py [vA|vB|vC|all] [outdir]

Every block of text is measured before it is drawn; if any line would
run past its box the script stops with an error instead of writing a
clipped image.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
DATE = "Saturday 28 November 2026"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; every returned line fits inside max_w."""
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = word
        if cur:
            out.append(cur)
    return out


def fit_check(d, lines, fnt, x, max_w, label):
    """Fail loudly if a line is wider than its box."""
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        if w > max_w:
            raise SystemExit("OVERFLOW in %s: %r is %.0fpx > %.0fpx"
                             % (label, ln, w, max_w))


def text_block(d, x, y, lines, fnt, fill, leading=None):
    """Draw lines top-left anchored; return the y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hrule(d, x0, y, x1, colour, width=2):
    d.line([(x0, y), (x1, y)], fill=colour, width=width)


# ------------------------------------------------------------------ the news
# Fifteen stories from the 28 November 2026 news cycle (see NOTES.md).
LEAD_HEAD = "BLAST BESIDE AFGHAN SCHOOL KILLS SEVEN PUPILS"
LEAD_SUM = ("An explosion at a depot storing mining explosives beside a "
            "middle school in Asadabad, Kunar province, killed seven "
            "students and injured nearly 100 on Saturday morning. "
            "Officials blame negligence at the depot; the toll may rise.")

# (headline, summary) — the first twelve fill the broadsheet grid.
STORIES = [
    ("RECORD DRONE NIGHT OVER RUSSIA",
     "Russia claims 1,246 drones downed; Kyiv offers a Black Sea ceasefire."),
    ("HOUTHI MISSILE DOWNED OVER RIYADH",
     "Saudi defences down a Houthi cruise missile over Riyadh."),
    ("TWO MSF STAFF KILLED IN GAZA",
     "Israeli strike outside a Gaza City clinic; 17 of its staff now dead."),
    ("VICTORIA: LABOR OUT AFTER 12 YEARS",
     "Conservative landslide; Jess Wilson to be Victoria's first woman premier."),
    ("TAIWAN VOTES AS CHINA SENDS JETS",
     "Local polls in 22 cities plus a nuclear vote; 33 warplanes circle the island."),
    ("SPAIN HEADS TO SNAP ELECTION",
     "Sunday vote looms; conservatives lead the polls ahead of the Socialists."),
    ("GERMANY PASSES RECORD \u20ac556BN BUDGET",
     "2027 budget approved: \u20ac210.4bn new borrowing, \u20ac12bn for Ukraine."),
    ("KENYA CULT LEADER GUILTY OF 123 DEATHS",
     "Mackenzie convicted over 123 Shakahola deaths by forced fasting."),
    ("PERU HELICOPTER CRASH KILLS EIGHT",
     "Helicopter down in the VRAEM; El Nino floods hit Peru and Ecuador."),
    ("US DISABLES SHIP OFF IRAN",
     "US forces stop the Palau-flagged Pacific Archer in the Gulf of Oman."),
    ("UGANDA STARTS EBOLA mRNA TRIAL",
     "Africa's first trial of an mRNA vaccine against the Bundibugyo Ebola strain."),
    ("EU BUDGET TALKS COLLAPSE",
     "No deal in Brussels; South Sudan voter registration closes."),
]

FOOTER_ITEMS = [
    "Ukraine says its drones sank the Russian warship Merkury off Benghazi",
    "Eight bodies found on a migrant boat off the Canary Islands",
]


# ---------------------------------------------------------------- variant A
def variant_a(path):
    """Broadsheet front page: masthead, lead story, 3x4 grid, footer."""
    img = Image.new("RGB", (W, H), (250, 248, 240))
    d = ImageDraw.Draw(img)
    ink = (18, 18, 18)
    red = (178, 34, 34)
    grey = (90, 88, 82)
    hair = (200, 196, 186)

    # Masthead.
    d.text((512, 16), "THE WORLD", font=F(SERIF_B, 96), fill=ink, anchor="ma")
    hrule(d, 40, 138, 984, ink, 4)
    d.text((40, 150), DATE, font=F(SANS_B, 30), fill=red)
    d.text((984, 150), "No. 332  |  $100 PRIZE EDITION",
           font=F(SANS_B, 22), fill=grey, anchor="ra")
    hrule(d, 40, 196, 984, ink, 2)

    # Lead story.
    y = 212
    d.text((40, y), "LEAD STORY", font=F(SANS_B, 22), fill=red)
    y += 34
    head_f = F(SERIF_B, 46)
    lead_lines = wrap(d, LEAD_HEAD, head_f, 944)
    fit_check(d, lead_lines, head_f, 40, 944, "vA lead headline")
    y = text_block(d, 40, y, lead_lines, head_f, ink, 58)
    sum_f = F(SANS, 26)
    sum_lines = wrap(d, LEAD_SUM, sum_f, 944)
    fit_check(d, sum_lines, sum_f, 40, 944, "vA lead summary")
    y = text_block(d, 40, y, sum_lines, sum_f, ink, 34)
    hrule(d, 40, y + 14, 984, ink, 2)

    # Story grid: 3 columns x 4 rows.
    top = y + 32
    col_w, gap, row_h = 300, 22, 104
    head_f = F(SANS_B, 20)
    body_f = F(SANS, 16)
    for i, (head, summ) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = 40 + col * (col_w + gap)
        yy = top + row * row_h
        head_lines = wrap(d, head, head_f, col_w)[:3]
        fit_check(d, head_lines, head_f, x, col_w, "vA grid headline %d" % i)
        text_block(d, x, yy, head_lines, head_f, ink, 24)
        body_y = yy + 24 * len(head_lines) + 4
        body_lines = wrap(d, summ, body_f, col_w)
        if len(body_lines) > 2:
            raise SystemExit("OVERFLOW in vA grid body %d: %r needs %d lines"
                             % (i, summ, len(body_lines)))
        fit_check(d, body_lines, body_f, x, col_w, "vA grid body %d" % i)
        text_block(d, x, body_y, body_lines, body_f, grey, 19)
        if col < 2:
            d.line([(x + col_w + 10, yy), (x + col_w + 10, yy + row_h - 18)],
                   fill=hair, width=1)

    # Footer: the two stories that did not fit the grid.
    fy = top + 4 * row_h + 12
    foot_f = F(SANS_B, 19)
    footer = "ALSO:  " + "  |  ".join(FOOTER_ITEMS)
    foot_lines = wrap(d, footer, foot_f, 944)
    fit_check(d, foot_lines, foot_f, 40, 944, "vA footer")
    text_block(d, 40, fy, foot_lines, foot_f, red, 24)
    if fy + 24 * len(foot_lines) > H - 8:
        raise SystemExit("OVERFLOW in vA footer: runs past the page")
    img.save(path)
    return path


# ---------------------------------------------------------------- variant B
def variant_b(path):
    """Poster grid: six colour-coded panels on navy, plus an ALSO strip."""
    navy = (13, 27, 62)
    img = Image.new("RGB", (W, H), navy)
    d = ImageDraw.Draw(img)
    white = (245, 245, 240)
    gold = (255, 193, 60)
    sky = (120, 180, 255)
    red = (255, 99, 71)
    teal = (64, 224, 180)
    purple = (196, 141, 255)
    orange = (255, 150, 60)
    muted = (205, 212, 228)

    d.rectangle([0, 0, W, 190], fill=(9, 18, 44))
    d.text((512, 22), "THE WORLD IN ONE DAY", font=F(SANS_B, 44),
           fill=gold, anchor="ma")
    d.text((512, 84), DATE, font=F(SERIF, 56), fill=white, anchor="ma")
    d.text((512, 152), "15 STORIES  |  ONE IMAGE", font=F(SANS_B, 24),
           fill=sky, anchor="ma")

    panels = [
        ("BLAST", "Afghan school blast kills seven",
         "Seven pupils dead, nearly\n100 hurt in Kunar;\nofficials blame negligence.", gold),
        ("DRONES", "Record drone night over Russia",
         "Moscow says it downed\n1,246 Ukrainian drones;\nKyiv offers a ceasefire.", red),
        ("MISSILE", "Missile downed over Riyadh",
         "Saudi defences destroy a\ncruise missile aimed at\nthe capital.", orange),
        ("VOTE", "Labor out in Victoria",
         "Conservative landslide;\nJess Wilson to be the\nfirst woman premier.", sky),
        ("TAIWAN", "Taiwan votes as China sends jets",
         "Local polls in 22 cities;\n33 warplanes circle\nthe island.", teal),
        ("BUDGET", "Germany passes record budget",
         "\u20ac556bn for 2027, \u20ac210.4bn\nnew borrowing, \u20ac12bn\nfor Ukraine.", purple),
    ]
    pw, ph = 300, 252
    gx, gy = 40, 216
    gapx, gapy = 22, 22
    for i, (tag, head, body, col) in enumerate(panels):
        col_i, row = i % 3, i // 3
        x = gx + col_i * (pw + gapx)
        y = gy + row * (ph + gapy)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=18,
                            fill=(24, 42, 84), outline=col, width=4)
        d.rectangle([x + 18, y + 18, x + 66, y + 66], fill=col)
        d.text((x + 42, y + 42), tag[0], font=F(SANS_B, 30),
               fill=navy, anchor="mm")
        d.text((x + 82, y + 20), tag, font=F(SANS_B, 22), fill=col)
        yy = y + 78
        head_f = F(SANS_B, 25)
        head_lines = wrap(d, head, head_f, pw - 36)
        if len(head_lines) > 2:
            raise SystemExit("OVERFLOW in vB panel %d headline: %r needs %d lines"
                             % (i, head, len(head_lines)))
        fit_check(d, head_lines, head_f, x + 18, pw - 36,
                  "vB panel %d headline" % i)
        for ln in head_lines:
            d.text((x + 18, yy), ln, font=head_f, fill=white)
            yy += 31
        yy += 6
        body_f = F(SANS, 19)
        for ln in body.split("\n"):
            if d.textlength(ln, font=body_f) > pw - 36:
                raise SystemExit("OVERFLOW in vB panel %d body" % i)
            d.text((x + 18, yy), ln, font=body_f, fill=muted)
            yy += 24
        if yy > y + ph - 8:
            raise SystemExit("OVERFLOW in vB panel %d: body runs past panel"
                             % i)

    y = gy + 2 * (ph + gapy) + 8
    d.text((40, y), "ALSO TODAY", font=F(SANS_B, 22), fill=gold)
    y += 34
    extra = [
        "Two MSF staff killed in Gaza; 17 of the charity's staff now dead",
        "Spain heads to a snap election on Sunday",
        "Kenya cult leader guilty of 123 deaths",
        "Peru helicopter crash kills eight",
        "US disables ship off Iran  |  Uganda starts Ebola mRNA trial",
        "EU budget talks collapse  |  Warship Merkury sunk off Benghazi",
    ]
    for e in extra:
        line = "\u2022  " + e
        if d.textlength(line, font=F(SANS, 20)) > 944:
            raise SystemExit("OVERFLOW in vB ALSO strip: %r" % line)
        d.text((56, y), line, font=F(SANS, 20), fill=white)
        y += 28
    img.save(path)
    return path


# ---------------------------------------------------------------- variant C
def variant_c(path):
    """Globe poster: illustrated globe, lead banner, 8-item ticker."""
    img = Image.new("RGB", (W, H), (16, 24, 40))
    d = ImageDraw.Draw(img)
    white = (245, 245, 240)
    gold = (255, 193, 60)
    sky = (120, 180, 255)
    red = (255, 99, 71)

    cx, cy, r = 512, 330, 210
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 90, 160),
              outline=(140, 200, 255), width=5)
    # Stylised continents (fixed blobs, no randomness).
    for (x0, y0, x1, y1, g) in [
            (-150, -120, -30, -10, (74, 160, 90)),
            (-90, -40, 10, 60, (74, 160, 90)),
            (40, -90, 150, 10, (96, 190, 110)),
            (20, 60, 120, 140, (74, 160, 90)),
            (-170, 40, -90, 120, (96, 190, 110))]:
        d.ellipse([cx + x0, cy + y0, cx + x1, cy + y1], fill=g)
    # Blast markers circling the globe.
    for (ax, ay, bx, by) in [(140, 130, 330, 220), (884, 130, 694, 220),
                             (120, 480, 320, 400), (904, 480, 704, 400)]:
        d.line([(ax, ay), (bx, by)], fill=gold, width=7)
        d.polygon([(bx, by), (bx - 22, by - 4), (bx - 6, by + 20)],
                  fill=gold)
    # Orbiting satellite and stars.
    d.ellipse([cx + 235, cy - 235, cx + 285, cy - 185], fill=gold)
    d.rectangle([cx + 245, cy - 225, cx + 275, cy - 195], fill=white)
    for (sx, sy) in [(90, 90), (930, 80), (60, 300), (960, 300),
                     (200, 560), (830, 560), (512, 60)]:
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=white)

    d.rectangle([0, 560, W, 700], fill=(9, 18, 44))
    d.text((512, 574), "SCHOOL BLAST KILLS SEVEN", font=F(SANS_B, 52),
           fill=gold, anchor="ma")
    d.text((512, 640), DATE, font=F(SERIF, 34), fill=white, anchor="ma")

    vc_sum = ("An explosion beside a middle school in Kunar, Afghanistan, "
              "killed seven pupils and injured nearly 100 on Saturday.")
    y = 716
    sum_f = F(SANS, 24)
    sum_lines = wrap(d, vc_sum, sum_f, 944)
    fit_check(d, sum_lines, sum_f, 40, 944, "vC summary")
    y = text_block(d, 40, y, sum_lines, sum_f, white, 32)

    y = 806
    hrule(d, 40, y, 984, gold, 3)
    y += 12
    tickers = [
        "Record drone night: Russia says it downed 1,246 Ukrainian drones",
        "Houthi missile downed over Riyadh",
        "Two MSF staff killed in Gaza",
        "Labor out in Victoria after 12 years",
        "Taiwan votes as China sends jets",
        "Germany passes record \u20ac556bn budget",
        "Kenya cult leader guilty of 123 deaths",
        "Spain heads to a snap election",
    ]
    tick_f = F(SANS, 21)
    for t in tickers:
        line = "\u25b6  " + t
        if d.textlength(line, font=tick_f) > 944:
            raise SystemExit("OVERFLOW in vC ticker: %r" % line)
        d.text((56, y), line, font=tick_f, fill=white)
        y += 25
    img.save(path)
    return path


VARIANTS = {"vA": variant_a, "vB": variant_b, "vC": variant_c}


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(outdir, exist_ok=True)
    if which == "all":
        for name, fn in VARIANTS.items():
            sub = os.path.join(outdir, name)
            os.makedirs(sub, exist_ok=True)
            fn(os.path.join(sub, "entry.png"))
            print("wrote", os.path.join(sub, "entry.png"))
    else:
        VARIANTS[which](os.path.join(outdir, "entry.png"))
        print("wrote", os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
