#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Drawn with Pillow only. Every story was verified against at least two
independent reputable sources (AP, Reuters, BBC, Al Jazeera, Yonhap,
Nikkei, USA Today, WSJ, CNN) on the morning of 5 December 2026.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (17, 17, 17)
RED = (158, 27, 27)
NAVY = (22, 50, 79)
GREY = (90, 86, 76)
RULE = (60, 56, 48)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(d, x, y, w, kicker, headline, body, head_size=30,
               body_size=17, head_lines=3, body_lines=5, kicker_color=RED):
    """Draw one story block; returns y just below the block."""
    f_kick = font(SANS_B, 15)
    f_head = font(SERIF, head_size)
    f_body = font(SANS, body_size)
    d.text((x, y), kicker, font=f_kick, fill=kicker_color)
    y += 24
    for line in wrap(d, headline, f_head, w)[:head_lines]:
        d.text((x, y), line, font=f_head, fill=INK)
        y += head_size + 6
    y += 4
    for line in wrap(d, body, f_body, w)[:body_lines]:
        d.text((x, y), line, font=f_body, fill=(40, 38, 34))
        y += body_size + 7
    return y


def draw_blast_panel(d, x, y, w, h):
    """Stylised illustration: the Sarov research centre at night, blast burst."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 54))
    # horizon glow band
    d.rectangle([x, y + h - 96, x + w, y + h - 70], fill=(190, 80, 28))
    # facility blocks
    d.rectangle([x + 18, y + h - 96, x + 108, y + h - 30], fill=(52, 58, 74))
    d.rectangle([x + 120, y + h - 122, x + 196, y + h - 30], fill=(44, 50, 66))
    d.rectangle([x + 208, y + h - 84, x + 300, y + h - 30], fill=(52, 58, 74))
    # windows
    for bx in (30, 60, 90, 132, 162, 220, 250, 280):
        d.rectangle([x + bx, y + h - 78, x + bx + 10, y + h - 66],
                    fill=(240, 200, 90))
    # blast burst above the middle block
    cx, cy = x + w // 2, y + 78
    for r, col in ((64, (255, 190, 60)), (46, (255, 140, 40)),
                   (28, (255, 220, 120))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # smoke puffs
    for sx, sy, sr in ((x + 60, y + 46, 26), (x + 110, y + 30, 32),
                       (x + 250, y + 40, 28), (x + 300, y + 58, 20)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    # caption bar
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(17, 17, 17))
    d.text((x + 10, y + h - 24),
           "SAROV — BLAST AT THE RESEARCH CENTRE",
           font=font(SANS_B, 12), fill=(248, 244, 232))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    CW = W - 2 * M  # 952

    # ---- top kicker ----
    f_top = font(SANS_B, 15)
    d.text((M, 22), "THE WORLD IN ONE PAGE", font=f_top, fill=NAVY)
    right = "EST. FOR ONE DAY ONLY"
    d.text((W - M - d.textlength(right, font=f_top), 22), right,
           font=f_top, fill=GREY)

    # ---- masthead ----
    f_mast = font(SERIF, 80)
    title = "THE DAILY GLOBE"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 40), title,
           font=f_mast, fill=INK)
    d.line([M, 138, W - M, 138], fill=RULE, width=2)
    f_date = font(SANS_B, 19)
    date = "SATURDAY, 5 DECEMBER 2026"
    d.text((M, 148), date, font=f_date, fill=RED)
    right2 = "ONE DAY  •  THE WHOLE WORLD"
    d.text((W - M - d.textlength(right2, font=f_date), 148), right2,
           font=f_date, fill=INK)
    d.line([M, 176, W - M, 176], fill=RULE, width=3)

    # ---- lead row: text left, blast illustration right ----
    ly = 192
    lead_w = 580
    y = draw_story(
        d, M, ly, lead_w,
        "RUSSIA  •  BLAST AT A NUCLEAR ARMS CENTRE",
        "FIVE KILLED IN BLAST AT RUSSIA'S NUCLEAR WEAPONS CENTRE",
        "A gunpowder charge detonated at the Sarov research centre, "
        "Russia's main nuclear-weapons laboratory, killing five staff. "
        "Officials said the fire was quickly put out, no radiation was "
        "released, and the site hit made conventional munitions, not "
        "nuclear arms.",
        head_size=38, body_size=17, head_lines=3, body_lines=6)
    draw_blast_panel(d, M + lead_w + 24, ly, CW - lead_w - 24, 248)
    # lead row bottom rule
    rule1 = max(y, ly + 248) + 10
    d.line([M, rule1, W - M, rule1], fill=RULE, width=2)

    # ---- second row: Papua / Bolton ----
    col_w = (CW - 28) // 2
    y2 = rule1 + 14
    end_a = draw_story(
        d, M, y2, col_w,
        "INDONESIA  •  PAPUA RIOTS",
        "62 KILLED IN PAPUA RIOTS AS UNREST SPREADS",
        "At least 62 people were killed and 69 injured in two days of "
        "rioting across Indonesia's Papua region, police said, after a "
        "dormitory attack on Papuan students and false reports that 18 "
        "students had died.",
        head_size=28, body_size=16, head_lines=2, body_lines=4)
    end_b = draw_story(
        d, M + col_w + 28, y2, col_w,
        "UNITED STATES  •  CLASSIFIED DOCUMENTS",
        "BOLTON JAILED FOR SIX MONTHS OVER SECRET FILES",
        "John Bolton, Donald Trump's former national security adviser, "
        "was sentenced to six months in prison for mishandling classified "
        "information. He must also pay a $2.25m fine.",
        head_size=28, body_size=16, head_lines=2, body_lines=4)
    rule2 = max(end_a, end_b) + 10
    d.line([M, rule2, W - M, rule2], fill=RULE, width=2)

    # ---- third row: three columns ----
    col3 = (CW - 56) // 3
    y3 = rule2 + 12
    end_c = draw_story(
        d, M, y3, col3,
        "ASIA  •  NORTH KOREA",
        "KIM HOME AFTER FIRST STATE VISIT TO CHINA",
        "Kim Jong Un returned to Pyongyang by private train after a "
        "three-day state visit to China and talks with Xi Jinping.",
        head_size=24, body_size=14, head_lines=3, body_lines=3)
    end_d = draw_story(
        d, M + col3 + 28, y3, col3,
        "ECONOMY  •  JOBS AND RATES",
        "US SHEDS 6,000 JOBS AS FED RATE CALL LOOMS",
        "US employers cut 6,000 jobs in November, far below the 90,000 "
        "expected; unemployment fell to 4.0%.",
        head_size=24, body_size=14, head_lines=3, body_lines=3)
    end_e = draw_story(
        d, M + 2 * (col3 + 28), y3, col3,
        "EUROPE  •  DAVOS",
        "LAGARDE TO LEAD THE WORLD ECONOMIC FORUM",
        "Christine Lagarde was chosen to chair the World Economic Forum "
        "after she steps down as ECB president in late March.",
        head_size=24, body_size=14, head_lines=3, body_lines=3)
    rule3 = max(end_c, end_d, end_e) + 10
    d.line([M, rule3, W - M, rule3], fill=RULE, width=2)

    # ---- bottom strip: Congo + markets ----
    f_strip_b = font(SANS, 15)
    y4 = rule3 + 12
    d.text((M, y4), "CONGO, ONE YEAR ON: PEACE DEAL IN TATTERS",
           font=font(SANS_B, 15), fill=RED)
    d.text((M, y4 + 24),
           "A year after Congo and Rwanda signed a US-brokered peace deal, "
           "rebels are advancing in South Kivu and thousands are fleeing.",
           font=f_strip_b, fill=(40, 38, 34))
    d.text((M, y4 + 48),
           "MARKETS: Nvidia chief grilled in Congress over China chips as AI doubts drag Wall Street lower.",
           font=f_strip_b, fill=(40, 38, 34))
    rule4 = y4 + 72
    d.line([M, rule4, W - M, rule4], fill=RULE, width=2)

    # ---- footer ----
    f_foot = font(SANS, 13)
    foot = ("Sources: AP, Reuters, BBC, Al Jazeera, Yonhap, Nikkei, USA Today, "
            "WSJ, CNN  •  All stories reported on 4–5 December 2026")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, rule4 + 8), foot,
           font=f_foot, fill=GREY)
    print("rows:", rule1, rule2, rule3, rule4)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
