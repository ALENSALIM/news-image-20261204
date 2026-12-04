#!/usr/bin/env python3
"""Render 'The World in One Picture — Friday 4 December 2026'.

A newspaper front page drawn entirely in code with PIL. Writes entry.png
next to this file. Deterministic: no randomness, no network, no timestamps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (247, 241, 222)   # newsprint cream
INK = (17, 17, 17)        # black ink
RED = (179, 32, 44)       # single red accent
BLUE = (31, 58, 110)      # deep blue, only inside the lead illustration
GREY = (90, 88, 80)
LIGHT_GREY = (210, 206, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill=INK, leading=None):
    """Draw wrapped text; returns y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_headline(draw, text, path, start_size, max_w, max_lines, min_size=14):
    """Shrink headline font until wrapped text fits max_w in max_lines."""
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 2
    fnt = font(path, min_size)
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines]


def rule(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, text, x, y, size=16):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + int(size * 1.5)


def headline_block(draw, text, x, y, max_w, start_size, max_lines=2):
    fnt, lines = fit_headline(draw, text, SERIF_B, start_size, max_w, max_lines)
    leading = int(fnt.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def body_block(draw, text, x, y, max_w, size=15, max_lines=6):
    fnt = font(SERIF, size)
    leading = int(size * 1.32)
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


# ---------------------------------------------------------------- illustration
def draw_illustration(draw, x0, y0, x1, y1):
    """Kyiv at half-mast: skyline, Motherland Monument, Oazis mall roofline,
    a lowered Ukrainian flag and three candles. No gore, no bodies."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 231, 233), outline=INK, width=2)
    # distant skyline silhouettes
    base = y1 - 58
    skyline = [(0, 96), (52, 70), (104, 118), (168, 84), (228, 108),
               (292, 76), (348, 100), (404, 88), (452, 112)]
    for off, h in skyline:
        draw.rectangle([x0 + off, base - h, x0 + off + 48, base],
                       fill=(168, 166, 154))
    # Motherland Monument silhouette: stepped pedestal, tall figure, sword
    mx = x0 + 128
    draw.polygon([(mx - 16, base), (mx - 10, base - 52), (mx + 10, base - 52),
                  (mx + 16, base)], fill=(96, 94, 86))
    draw.rectangle([mx - 6, base - 118, mx + 6, base - 52], fill=(96, 94, 86))
    draw.ellipse([mx - 7, base - 132, mx + 7, base - 118], fill=(96, 94, 86))
    draw.polygon([(mx + 4, base - 124), (mx + 22, base - 168),
                  (mx + 12, base - 146)], fill=(96, 94, 86))
    # Oazis shopping centre: low wide block, flat roof, glass front
    ox0, oy0 = x0 + 300, base - 62
    draw.rectangle([ox0, oy0, x1 - 14, base], fill=(196, 192, 176),
                   outline=INK, width=1)
    draw.rectangle([ox0, oy0, x1 - 14, oy0 + 10], fill=(120, 118, 108))
    for i in range(5):
        gx = ox0 + 12 + i * 42
        draw.rectangle([gx, oy0 + 20, gx + 28, base - 8],
                       fill=(178, 198, 210), outline=INK, width=1)
    # a thin plume of smoke above the mall roof, drawn as soft grey circles
    for cx, cy, r in [(x1 - 96, oy0 - 24, 9), (x1 - 84, oy0 - 38, 12),
                      (x1 - 68, oy0 - 54, 15)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 148, 140))
    # flagpole with the Ukrainian flag at half-mast (deep blue over yellow)
    px = x0 + 208
    draw.rectangle([px - 2, y0 + 30, px + 2, base], fill=INK)
    draw.ellipse([px - 5, y0 + 24, px + 5, y0 + 34], fill=INK)
    fy0 = y0 + 78  # flag hangs well below the top: half-mast
    fw, fh = 82, 52
    draw.polygon([(px + 2, fy0), (px + 2 + fw, fy0 + 4), (px + 2 + fw, fy0 + fh),
                  (px + 2, fy0 + fh - 4)], fill=BLUE)
    draw.polygon([(px + 2, fy0 + fh // 2), (px + 2 + fw, fy0 + fh // 2 + 4),
                  (px + 2 + fw, fy0 + fh), (px + 2, fy0 + fh - 4)],
                 fill=(242, 201, 76))
    draw.line([(px + 2, fy0 + fh // 2), (px + 2 + fw, fy0 + fh // 2 + 4)],
              fill=INK, width=1)
    # ground
    draw.rectangle([x0, base, x1, y1 - 24], fill=(214, 208, 190))
    draw.line([(x0, base), (x1, base)], fill=INK, width=1)
    # three candles in the foreground
    for i, cx in enumerate([x0 + 60, x0 + 108, x0 + 156]):
        ch = 34 - i * 5
        draw.rectangle([cx - 8, base - ch, cx + 8, base + 2], fill=(250, 246, 232),
                       outline=INK, width=1)
        draw.ellipse([cx - 5, base - ch - 16, cx + 5, base - ch - 4],
                     fill=(217, 138, 31))
        draw.ellipse([cx - 2, base - ch - 12, cx + 2, base - ch - 6],
                     fill=(242, 201, 76))
    # caption strip
    cap = font(SERIF, 13)
    draw.text((x0 + 10, y1 - 21), "Flags at half-mast in Kyiv on Friday.",
              font=cap, fill=INK)


# ------------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # Masthead
    name = "The World in One Picture"
    fnt, lines = fit_headline(d, name, SERIF_B, 62, CW, 1)
    tw = text_w(d, name, fnt)
    d.text(((W - tw) / 2, 26), name, font=fnt, fill=INK)
    date_fnt = font(SANS_B, 19)
    dateline = "FRIDAY, 4 DECEMBER 2026"
    dw = text_w(d, dateline, date_fnt)
    d.text(((W - dw) / 2, 100), dateline, font=date_fnt, fill=INK)
    rule(d, x0, x1, 126, INK, 4)
    rule(d, x0, x1, 132, RED, 2)

    # Lead story
    y = kicker(d, "KYIV  —  DAY OF MOURNING", x0, 142, 17)
    y = headline_block(d, "Kyiv falls silent for its dead", x0, y, CW, 52)
    deck = ("Thirteen civilians killed in two days of strikes are mourned as "
            "flags fly at half-mast and the city bans entertainment.")
    y = draw_wrapped(d, deck, font(SERIF, 20), x0, y + 4, CW)
    illo_y0, illo_y1 = y + 8, 500
    illo_x1 = x0 + 540
    draw_illustration(d, x0, illo_y0, illo_x1, illo_y1)
    lead_text = (
        "KYIV — Friday is a day of mourning in the capital for the 13 "
        "civilians killed in Russian strikes on 2 and 3 December. Flags "
        "are lowered; entertainment is banned. "
        "On Thursday a strike hit the roof of the Oazis shopping centre in "
        "Obolon, killing at least four and sending 20 people to hospital; "
        "a fifth person was killed elsewhere that morning. Across Ukraine "
        "at least 24 people were killed on Wednesday. A drone hit the "
        "National Opera House during a rehearsal, killing 80-year-old "
        "double-bass player Oleksandr Melnyk. The German embassy was "
        "damaged and shrapnel hit the British ambassador's residence."
    )
    # fit the lead text inside the illustration's height, never past it
    lead_lines = (illo_y1 - illo_y0) // int(13 * 1.32)
    body_block(d, lead_text, illo_x1 + 20, illo_y0, x1 - illo_x1 - 20,
               size=13, max_lines=lead_lines)
    rule(d, x0, x1, 514, INK, 1)

    # Two-column row: Kim / US jobs
    col_w = (CW - 20) // 2
    y2 = 526
    ya = kicker(d, "KIM RETURNS HOME", x0, y2, 15)
    ya = headline_block(d, "Kim home after first China visit in 44 years",
                        x0, ya, col_w, 25)
    body_block(d, "Kim Jong Un returned to North Korea early today after a "
                  "1–3 December state visit — the first by a North Korean "
                  "leader since Kim Il-sung in 1982. A 21-gun salute and "
                  "talks with Xi Jinping, tea at Zhongnanhai, a Tianjin "
                  "tour, then home by armoured train.",
               x0, ya + 2, col_w, size=14, max_lines=5)
    xb = x0 + col_w + 20
    yb = kicker(d, "AMERICA WAITS ON JOBS", xb, y2, 15)
    yb = headline_block(d, "Jobs report due today before Fed decision",
                        xb, yb, col_w, 25)
    body_block(d, "The November jobs report lands at 13:30 GMT, the last "
                  "major data before the Fed's 8–9 December meeting. "
                  "Consensus: +92,000 payrolls, unemployment 4.1%, wages "
                  "+0.3%. ADP private payrolls rose 76,000; November job "
                  "cuts were the highest for the month since 2022.",
               xb, yb + 2, col_w, size=14, max_lines=5)
    rule(d, x0, x1, 690, INK, 1)

    # Three-column row
    col3 = (CW - 40) // 3
    y3 = 702
    stories = [
        ("INDIA", "Women's reservation bills pass Parliament",
         "Parliament passed three bills linked to women's reservation — the "
         "Constitution (132nd Amendment) Bill, the Delimitation Bill and the "
         "Union Territories Laws (Amendment) Bill, 2026."),
        ("NVIDIA", "Huang grilled over smuggled AI chips",
         "Nvidia chief executive Jensen Huang faced a public grilling in "
         "the US Senate over AI chips said to have been smuggled past "
         "export controls."),
        ("CLIMATE", "Strongest El Niño on record set to peak",
         "The strongest El Niño ever recorded is set to peak in December "
         "and January, the UN says, bringing floods, drought and "
         "heatwaves."),
    ]
    for i, (kick, head, body) in enumerate(stories):
        cx = x0 + i * (col3 + 20)
        yy = kicker(d, kick, cx, y3, 13)
        yy = headline_block(d, head, cx, yy, col3, 20)
        body_block(d, body, cx, yy + 2, col3, size=12, max_lines=4)
    rule(d, x0, x1, 842, INK, 1)

    # IN BRIEF strip
    y4 = kicker(d, "IN BRIEF", x0, 850, 15)
    briefs = [
        ("SUDAN", "UAE quits the Quad grouping over peace-plan differences."),
        ("HORN OF AFRICA", "UN appeals for $2.8bn to fight famine and malnutrition."),
        ("TURKEY", "Magnitude 5.5 earthquake strikes Çorum province."),
        ("CHESS", "Gukesh draws game 7 with Sindarov in Geneva."),
        ("RIEMANN", "AI-assisted proof discussed; $1m Clay prize in play."),
        ("NEPAL", "August flood death toll jumps to 5,366."),
        ("DIPLOMACY", "Russia summons the French and British ambassadors."),
    ]
    bfnt = font(SANS_B, 13)
    rfont = font(SANS, 13)
    for label, rest in briefs:
        lab = label + " — "
        d.text((x0, y4), lab, font=bfnt, fill=INK)
        d.text((x0 + text_w(d, lab, bfnt), y4), rest, font=rfont, fill=INK)
        y4 += 15
    rule(d, x0, x1, 986, INK, 1)
    foot = font(SANS, 12)
    ftext = ("The World in One Picture — Friday 4 December 2026  ·  "
             "Drawn entirely in code  ·  All times GMT unless noted")
    fw = text_w(d, ftext, foot)
    d.text(((W - fw) / 2, 994), ftext, font=foot, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
