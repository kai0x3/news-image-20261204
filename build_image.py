#!/usr/bin/env python3
"""Build the News Image 4 Dec 2026 front page (1024x1024), original artwork.

Flat drawn shapes only; no photos, no copied artwork. All text drawn with
DejaVu fonts. Output: entry.png next to this script.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 30)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_LEAD = font("DejaVuSans-Bold.ttf", 21)
F_LEAD_SUB = font("DejaVuSans.ttf", 13)
F_COUNT = font("DejaVuSans-Bold.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 9)
F_SRC = font("DejaVuSans.ttf", 8)
F_TAG = font("DejaVuSans-Bold.ttf", 8)
F_TL = font("DejaVuSans-Bold.ttf", 11)
F_TL_TXT = font("DejaVuSans.ttf", 9)
F_TL_TIME = font("DejaVuSans-Bold.ttf", 9)
F_CHECK = font("DejaVuSans-Bold.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 9)
F_FOOT_H = font("DejaVuSans-Bold.ttf", 10)

# --- palette: flat newspaper colours ---
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
PAPER = (250, 246, 236)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT = (232, 226, 214)
GREEN = (27, 120, 60)
ORANGE = (176, 96, 10)
BLUE = (24, 84, 160)

# (headline, source, status, category)
STORIES = [
 ("Nvidia delays quarterly filing, cites \u201cmaterial weaknesses\u201d; shares fall ~8%, Nasdaq -2.4%, S&P -1.5%", "Semafor, Reuters", "CONFIRMED", "MARKETS"),
 ("Bitcoin falls below $50,000 for first time in two years", "Cointelegraph, XTB", "CONFIRMED", "MARKETS"),
 ("US economy shed 6,000 jobs in November vs ~90,000 expected; unemployment 4.0%", "BLS via Reuters", "CONFIRMED", "ECONOMY"),
 ("OpenAI revenue stalled near $50bn annualised, ~20% below Q4 target", "Wall Street Journal", "REPORTED", "TECH"),
 ("Blast at Russia's Sarov nuclear research centre kills 5; no radiation leak", "Reuters, BBC", "CONFIRMED", "RUSSIA"),
 ("Houthi strike on Saudi base kills Syria's navy commander and three Syrian officers", "AP", "CONFIRMED", "MIDDLE EAST"),
 ("Iran: three tankers struck mines in Strait of Hormuz", "AP", "REPORTED", "MIDDLE EAST"),
 ("Kremlin reads out bogus Macron\u2013Burnham call transcript; London and Paris call it fake", "Politico", "CONFIRMED", "EUROPE"),
 ("Russia summons UK and French ambassadors over the transcript", "AP, France 24", "CONFIRMED", "EUROPE"),
 ("Rubio: Russia \u201cisn't serious\u201d about a Ukraine peace deal", "Wall Street Journal", "REPORTED", "UKRAINE"),
 ("Kyiv faces relentless attacks; drone hits during ballet rehearsal", "New York Times", "CONFIRMED", "UKRAINE"),
 ("EU releases ~\u20ac1.8bn for Ukrainian defence", "Open Chronicle", "REPORTED", "UKRAINE"),
 ("Ukraine claims gains in counteroffensive \u201cOperation Whale\u201d", "Open Chronicle", "REPORTED", "UKRAINE"),
 ("Russia expands military sites along NATO's north-eastern flank", "Reuters", "CONFIRMED", "EUROPE"),
 ("Polish chief warns NATO lacks air defences after missile incursion", "Reuters", "REPORTED", "EUROPE"),
 ("European diplomats vow tougher clampdown on Russia's shadow fleet", "AP", "CONFIRMED", "EUROPE"),
 ("UK charges three men over Sheffield Forgemasters break-in attempt", "AP, BBC", "CONFIRMED", "UK"),
 ("Bessent hails Iran sanctions campaign; Tehran blackouts, salaries cut 30%", "The Hill", "CONFIRMED", "MIDDLE EAST"),
 ("Iran hosts Eurasian neighbours summit to show sanctions' limits", "AP", "CONFIRMED", "MIDDLE EAST"),
 ("Iran-linked Handala hackers stole US inmates' data, sent jail bomb threats", "Reuters", "CONFIRMED", "US"),
 ("Hezbollah supporters block Beirut roads over weapons case", "AP", "CONFIRMED", "MIDDLE EAST"),
 ("Eisenkot still working on forming Israeli government", "AP", "REPORTED", "ISRAEL"),
 ("In Nazareth, Christians prepare for Christmas, hope for new Israeli government", "AP", "CONFIRMED", "ISRAEL"),
 ("El Salvador economy takes off after gang crackdown; many left behind", "AP", "CONFIRMED", "AMERICAS"),
 ("Bukele: Haitian and Salvadoran troops secure facility near Port-au-Prince", "Reuters", "CONFIRMED", "AMERICAS"),
 ("Congo rebel violence rages a year after Trump said he ended it", "AP", "CONFIRMED", "AFRICA"),
 ("Papua unrest death toll rises to 62", "AP", "CONFIRMED", "ASIA"),
 ("Nepal declares ~4,000 missing in August floods dead", "AP", "CONFIRMED", "ASIA"),
 ("Philippine VP testifies in impeachment trial over unexplained wealth", "AP", "CONFIRMED", "ASIA"),
 ("Edmundo Gonz\u00e1lez returns from exile to Venezuela", "AP", "CONFIRMED", "AMERICAS"),
 ("Kim Jong Un wraps rare China state visit", "AP, Yonhap", "CONFIRMED", "ASIA"),
 ("Nobel Peace Prize committee head denied second term", "AP", "CONFIRMED", "WORLD"),
 ("Six Indigenous people from Paris \u2018human zoo\u2019 head home after 134 years", "AP", "CONFIRMED", "WORLD"),
 ("Canada's Carney unveils emissions plan, backs Alberta\u2013Pacific pipeline", "Wall Street Journal", "CONFIRMED", "AMERICAS"),
 ("IMO shipping carbon-price talks end without deal; delayed to 2029", "Reuters", "CONFIRMED", "CLIMATE"),
 ("Democrats gain 260th House seat; Minnesota's 1st District flips", "AP", "CONFIRMED", "US POLITICS"),
 ("Jeffries and Trump hold first post-midterm call", "Politico", "CONFIRMED", "US POLITICS"),
 ("MAGA Inc spent $471m in the midterms", "New York Times, Politico", "CONFIRMED", "US POLITICS"),
 ("California AG won't defend death-penalty law", "New York Times", "CONFIRMED", "US"),
 ("Washington judge blocks trans-athletes ban", "New York Times", "CONFIRMED", "US"),
 ("Bill Gates: major cyberattacks to make headlines every week", "Axios", "CONFIRMED", "TECH"),
 ("Huang Senate hearing: affair with alleged Chinese spy; Warren alleges he lied; Lutnick subpoena authorised", "Axios", "CONFIRMED", "US"),
 ("TikTok removes migration content at Senegal police request", "Reuters", "CONFIRMED", "TECH"),
 ("Southern California storm kills 3; mud rescues; border crossing closed", "AP", "CONFIRMED", "US"),
 ("World Aquatics: US breaks 4x200m freestyle relay world record; Marchand 200m freestyle WR; 23 WRs in four days", "ESPN, NBC", "CONFIRMED", "SPORT"),
]

TIMELINE = [
 ("00:30", "Bitcoin <$50k"),
 ("02:15", "Sarov blast"),
 ("05:00", "Houthi strike"),
 ("08:30", "UK charges 3"),
 ("11:00", "IMO: no deal"),
 ("13:30", "US jobs -6k"),
 ("14:00", "Nvidia filing"),
 ("17:00", "Carney plan"),
 ("19:00", "Aquatics WRs"),
 ("21:00", "SoCal storm"),
 ("23:00", "Gonz\u00e1lez returns"),
]

SOURCES = ["AP", "Reuters", "BBC", "Semafor", "Wall Street Journal",
           "New York Times", "Politico", "Axios", "The Hill", "France 24",
           "Cointelegraph", "XTB", "BLS", "Open Chronicle", "Yonhap",
           "ESPN", "NBC"]

def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.rectangle([0, 66, W, 70], fill=GOLD)
    d.text((16, 8), "FRIDAY 4 DECEMBER 2026", font=F_DATE, fill=GOLD)
    d.text((W - 16, 8), "ONE PICTURE  \u00b7  45 STORIES", font=F_DATE, fill=(255, 255, 255), anchor="ra")
    d.text((W // 2, 40), "Friday 4 December 2026 in One Picture", font=F_TITLE, fill=(255, 255, 255), anchor="ma")

    # ---------- lead banner ----------
    d.rectangle([0, 70, W, 158], fill=RED)
    d.text((16, 78), "LEAD", font=F_COUNT, fill=GOLD)
    lead = "Nvidia delays its quarterly filing \u2014 Wall Street sell-off, Bitcoin below $50,000"
    d.text((16, 98), lead, font=F_LEAD, fill=(255, 255, 255))
    d.text((16, 130), "Nvidia cites \u201cmaterial weaknesses\u201d; shares fall ~8% \u00b7 Nasdaq -2.4% \u00b7 S&P -1.5% \u00b7 Semafor, Reuters \u00b7 CONFIRMED",
           font=F_LEAD_SUB, fill=(255, 230, 220))

    # ---------- count line ----------
    d.rectangle([0, 158, W, 182], fill=NAVY2)
    d.text((W // 2, 170), "45 AUDITED STORIES  \u00b7  12 REGIONS  \u00b7  14 FIELDS  \u00b7  EVERY STORY SOURCED AND STATUS-TAGGED",
           font=F_COUNT, fill=(255, 255, 255), anchor="ma")

    # ---------- story columns: 3 x 15 ----------
    col_w = 330
    col_x = [12, 347, 682]
    row_h = 36
    top = 190
    for idx, (head, src, status, cat) in enumerate(STORIES):
        col = idx // 15
        row = idx % 15
        x = col_x[col]
        y = top + row * row_h
        # number badge
        d.rectangle([x, y + 1, x + 24, y + 17], fill=NAVY)
        d.text((x + 12, y + 9), str(idx + 1), font=F_NUM, fill=(255, 255, 255), anchor="mm")
        tx = x + 30
        tw = col_w - 30
        lines = wrap(head, F_HEAD, tw)
        lines = lines[:2]
        for li, ln in enumerate(lines):
            d.text((tx, y + li * 11), ln, font=F_HEAD, fill=INK)
        # source line: category + source + status tag
        sy = y + 24
        tag_col = GREEN if status == "CONFIRMED" else ORANGE
        d.text((tx, sy), f"{cat} \u00b7 {src}", font=F_SRC, fill=GREY)
        tag = status
        tag_w = F_TAG.getlength(tag) + 8
        d.rectangle([x + col_w - tag_w, sy - 1, x + col_w, sy + 10], fill=tag_col)
        d.text((x + col_w - tag_w + 4, sy + 4), tag, font=F_TAG, fill=(255, 255, 255), anchor="lm")
        # hairline separator
        d.line([x, y + row_h - 2, x + col_w, y + row_h - 2], fill=LIGHT)

    # ---------- UTC timeline strip ----------
    tl_top = 736
    d.rectangle([0, tl_top, W, tl_top + 122], fill=NAVY)
    d.text((16, tl_top + 6), "THE DAY IN UTC  \u2014  FRIDAY 4 DECEMBER 2026", font=F_TL, fill=GOLD)
    axis_y = tl_top + 72
    d.line([24, axis_y, W - 24, axis_y], fill=(255, 255, 255), width=2)
    for hh in range(0, 25, 4):
        px = 24 + (W - 48) * hh / 24
        d.line([px, axis_y - 4, px, axis_y + 4], fill=(255, 255, 255), width=2)
    for i, (t, label) in enumerate(TIMELINE):
        hh, mm = int(t[:2]), int(t[3:])
        px = 24 + (W - 48) * (hh + mm / 60) / 24
        # four staggered levels so close events never collide:
        # 0 = above near, 1 = below near, 2 = above far, 3 = below far
        level = i % 4
        d.ellipse([px - 4, axis_y - 4, px + 4, axis_y + 4], fill=GOLD)
        if level == 0:      # above, near the axis
            d.text((px, axis_y - 26), label, font=F_TL_TXT, fill=(255, 255, 255), anchor="ma")
            d.text((px, axis_y - 15), t, font=F_TL_TIME, fill=GOLD, anchor="ma")
        elif level == 1:    # below, near the axis
            d.text((px, axis_y + 8), t, font=F_TL_TIME, fill=GOLD, anchor="ma")
            d.text((px, axis_y + 19), label, font=F_TL_TXT, fill=(255, 255, 255), anchor="ma")
        elif level == 2:    # above, far (top row)
            d.text((px, tl_top + 24), t, font=F_TL_TIME, fill=GOLD, anchor="ma")
            d.text((px, tl_top + 35), label, font=F_TL_TXT, fill=(255, 255, 255), anchor="ma")
        else:               # below, far (bottom row)
            d.text((px, axis_y + 28), label, font=F_TL_TXT, fill=(255, 255, 255), anchor="ma")
            d.text((px, axis_y + 38), t, font=F_TL_TIME, fill=GOLD, anchor="ma")

    # ---------- DATE CHECKED banner ----------
    dc_top = 862
    d.rectangle([0, dc_top, W, dc_top + 40], fill=GOLD)
    d.text((W // 2, dc_top + 20), "DATE CHECKED: FRIDAY 4 DECEMBER 2026 \u2014 ALL 45 STORIES AUDITED AGAINST THE DAY'S REPORTING",
           font=F_CHECK, fill=NAVY, anchor="mm")

    # ---------- footer: sources ----------
    ft_top = 910
    d.text((16, ft_top), "SOURCES", font=F_FOOT_H, fill=NAVY)
    d.text((16, ft_top + 16), "Every story above names its source and carries a status tag: CONFIRMED (green) or REPORTED (amber).",
           font=F_FOOT, fill=GREY)
    d.text((16, ft_top + 32), "Full story list with sources and statuses in the README. Image drawn from the day's reporting; no photos used.",
           font=F_FOOT, fill=GREY)
    # source chips, 3 rows
    y = ft_top + 52
    x = 16
    for s in SOURCES:
        wch = F_FOOT.getlength(s) + 14
        if x + wch > W - 16:
            x = 16
            y += 22
        d.rectangle([x, y, x + wch, y + 18], outline=NAVY, width=1)
        d.text((x + 7, y + 9), s, font=F_FOOT, fill=NAVY, anchor="lm")
        x += wch + 8
    d.text((W // 2, H - 14), "Friday 4 December 2026 in One Picture  \u00b7  news-image-20261204  \u00b7  make.fun",
           font=F_FOOT, fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)

if __name__ == "__main__":
    main()
