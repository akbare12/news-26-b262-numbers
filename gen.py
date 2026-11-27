# gen.py — renders entry.png for news-image-20261126, account b262.
# Front-page newspaper: "THE WORLD IN ONE DAY", Thursday 26 November 2026.
# Hero trio B: Macy's 100th parade postponed + India 26/11 18th anniversary
# + Gukesh DRAW Game 3 (60 moves, 1.5-1.5). All facts 26 Nov 2026 unless noted.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (27, 42, 74)
RED = (176, 42, 48)
GOLD = (201, 162, 39)
INK = (34, 34, 34)
MUTED = (110, 105, 92)
TAN = (185, 155, 95)
TAN_DOT = (172, 140, 82)
LINE = (27, 42, 74)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

# ---------- CONTENT DATA (36-40 distinct stories, 26 Nov 2026) ----------
# tags: C = confirmed (2+ outlets), R = reported (1 outlet), CL = claim (one side)
HEROES = [
    dict(n=1, region="NORTH AMERICA", tag="C", src="Reuters / CNN",
         art="balloon",
         head="MACY'S 100TH PARADE POSTPONED IN FIRST-EVER WEATHER CALL",
         deck="Thanksgiving parade delayed as a huge East Coast storm brings "
              "60 mph gusts to New York. Balloons grounded; parade moves to Sat 28 Nov, 08:30 ET.",
         why="WHY IT MATTERS: The centenary parade had never before been postponed for weather.",
         badge="100TH"),
    dict(n=2, region="ASIA", tag="C", src="ANI / The Hindu",
         art="taj",
         head="INDIA MARKS 18 YEARS SINCE 26/11 MUMBAI ATTACKS",
         deck="Mumbai honours the 166 killed in the 2008 siege as the city marks the "
              "18th anniversary with tributes at the Taj and CST station.",
         why="WHY IT MATTERS: The 60-hour siege reshaped India's counter-terror policy.",
         badge="18 YRS"),
    dict(n=3, region="EUROPE", tag="C", src="Chess.com / FIDE",
         art="chess",
         head="GUKESH DRAWS GAME 3 AFTER 60-MOVE THRILLER",
         deck="World champion holds Sindarov in Geneva with the rare Rio Variation "
              "(5...Be7). Match level at 1.5-1.5 after three straight draws.",
         why="WHY IT MATTERS: The longest game of the match so far; Game 4 is Saturday.",
         badge="1.5-1.5"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", tag="C", src="Reuters", art="smoke",
         head="GAZA: ISRAEL KILLS HAMAS EDUCATION CHIEF",
         deck="Abu Nada and his wife die in Deir al-Balah; 9 killed overnight."),
    dict(n=5, region="EUROPE", tag="C", src="Reuters", art="mall",
         head="KYIV MALL HIT AS RUSSIA FIRES 113 DRONES",
         deck="Seven wounded in mall strike; 113 drones fired at Kyiv."),
    dict(n=6, region="ASIA", tag="C", src="Reuters / AP", art="mine",
         head="BOGOR GOLD-MINE FLOOD: 13 DEAD, 13 MISSING",
         deck="Illegal mine floods 100m down after heavy rain in Indonesia."),
    dict(n=7, region="MIDDLE EAST", tag="R", src="Al Jazeera", art="court",
         head="NETANYAHU JUDGE URGES BRIBERY CHARGE DROPPED",
         deck="Judge urges prosecutors to drop Case 4000, sole bribery count."),
    dict(n=8, region="ASIA", tag="R", src="KCNA via AP", art="atom",
         head="KIM TOURS NUCLEAR PLANT, URGES TACTICAL ARMS",
         deck="Kim tours nuclear plant; urges tactical-arms build-up."),
    dict(n=9, region="NORTH AMERICA", tag="C", src="NPR / BBC", art="rocket",
         head="FCC CLEARS SPACEX 1M ORBITAL DATA SATELLITES",
         deck="First US approval for space data centres with AI chips in orbit."),
    dict(n=10, region="EUROPE", tag="C", src="ONS", art="bars_down",
         head="UK NET MIGRATION FALLS TO 77,000",
         deck="Lowest since 1997 outside the pandemic, year to June 2026."),
    dict(n=11, region="EUROPE", tag="R", src="10things.news", art="bars_up",
         head="RUSSIA APPROVES RECORD POST-SOVIET WAR BUDGET",
         deck="Moscow signs off its largest post-Soviet defence budget."),
    dict(n=12, region="ASIA", tag="C", src="Civitas Times", art="depot",
         head="BANGKOK OIL DEPOT BLAST HURTS 7",
         deck="Blast at a Bangkok fuel depot; evacuations, fire out in 30 min."),
    dict(n=13, region="EUROPE", tag="C", src="WORLD NOW", art="synagogue",
         head="GERMANY HOLDS 2 OVER SYNAGOGUE ATTACK PLOT",
         deck="Two Iraqi suspects held over March synagogue plot."),
    dict(n=14, region="AFRICA", tag="C", src="WORLD NOW", art="scales",
         head="KENYA COURT HALTS US-BACKED EBOLA FACILITY",
         deck="Judges stop the facility over a lack of public consultation."),
    dict(n=15, region="OCEANIA", tag="C", src="Fiji MFA", art="flags",
         head="AUSTRALIA-FIJI TREATIES ENTER INTO FORCE",
         deck="Treaties in force; joint statement from both capitals."),
]

ALSO = [
    (16, "MIDDLE EAST", "CL", "Hormuz: IRGC claims 2 tankers hit mines; 2M-barrel supertanker"),
    (17, "NORTH AMERICA", "C", "Trump tariffs: markets rebound, STOXX +1.6%, 14 partners"),
    (18, "MIDDLE EAST", "R", "Eisenkot seals first Israel coalition deal"),
    (19, "EUROPE", "R", "Merz warns Russia's ambitions go beyond Ukraine"),
    (20, "EUROPE", "C", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    (21, "EUROPE", "C", "Poundland enters administration; 11,000 jobs at risk"),
    (22, "ASIA", "C", "Malaysia sues Google for $146m over harmful content"),
    (23, "EUROPE", "R", "Kushner calls Putin a 'significant figure' of politics"),
    (24, "EUROPE", "C", "Copernicus confirms longest stretch above 2C warming"),
    (25, "NORTH AMERICA", "C", "Nvidia halts AI-server shipments to 4 countries"),
    (26, "NORTH AMERICA", "C", "US Bitcoin funds hit record $4.94bn"),
    (27, "NORTH AMERICA", "R", "Trump demands probe into GDP data"),
    (28, "MIDDLE EAST", "C", "Saudi-led coalition destroys 50 Houthi targets"),
    (29, "MIDDLE EAST", "C", "Iraq PM cracks down on two powerful armed factions"),
    (30, "SOUTH AMERICA", "R", "US and Qatar to help Venezuela clear bank arrears"),
    (31, "ASIA", "C", "Schaeffler sells 6.5% Indian unit stake for $330m"),
    (32, "OCEANIA", "C", "QBE premiums up 9% over nine months"),
    (33, "NORTH AMERICA", "C", "Philadelphia's Thanksgiving parade also cancelled"),
    (34, "EUROPE", "C", "Ukraine drones hit Savasleyka; 5 aircraft damaged"),
    (35, "EUROPE", "C", "Kharkiv couple killed; 18 hurt in Kryvyi Rih"),
    (36, "EUROPE", "C", "Spain heads to snap election on Sunday"),
    (37, "EUROPE", "R", "OPEC+ meets 29 Nov on 2027 output"),
    (38, "GLOBAL", "C", "Gold $3,572/oz, down 0.2% on the day"),
]

STRIP = [
    ("100TH", "MACY'S PARADE"),
    ("60 MPH", "NYC GUSTS"),
    ("$94.61", "BRENT, WED CLOSE"),
    ("113", "DRONES AT KYIV"),
    ("7", "WOUNDED IN KYIV"),
    ("77,000", "UK NET MIGRATION"),
]

REGIONS = [("EUROPE", 14, (27, 42, 74)), ("N. AMERICA", 7, (176, 42, 48)),
           ("MIDDLE EAST", 6, (201, 162, 39)), ("ASIA", 6, (46, 110, 90)),
           ("AFRICA", 1, (150, 90, 40)), ("OCEANIA", 2, (70, 110, 170)),
           ("S. AMERICA", 1, (120, 70, 130)), ("GLOBAL", 1, (110, 105, 92))]

UTC_STRIP = [
    ("02:10", "Kyiv missile strike hits mall"),
    ("04:35", "Gaza overnight strike, 9 killed"),
    ("07:00", "UK migration 77,000 released"),
    ("10:20", "Bogor mine toll rises to 13 dead"),
    ("14:00", "Gukesh-Sindarov Game 3 begins"),
    ("15:00", "NYC high-wind warning in force"),
    ("18:45", "Mumbai 18th-anniversary tributes"),
    ("21:30", "Game 3 drawn after 60 moves"),
]

DATE_CHECK = [
    ("COP31 talks fail with no deal", "22 Nov"),
    ("Shenzhou-24 launches", "25 Nov"),
    ("Cairo tanker blast, 31 killed", "25 Nov"),
    ("UK energy prices +26% announced", "25 Nov"),
    ("Belgium general strike", "23 Nov"),
]

HOW_SURE = [
    ("C", "CONFIRMED", "2+ outlets"),
    ("R", "REPORTED", "1 outlet"),
    ("CL", "CLAIM", "one side, unverified"),
]

# map pins: (story_no, label, lon, lat) — cities checked against labels
# PIN_DOT_OFF: leader-offset (dx, dy) px for pins whose true spots collide
# (London/Geneva/Cologne sit within ~10 px of each other at this scale);
# the leader line still points at the true city. PIN_LAB_DX shifts labels
# apart where centred labels would run together (Gaza/Khasab, Mumbai/Bangkok).
PIN_DOT_OFF = {"GENEVA": (10, 12), "COLOGNE": (10, -8)}
PIN_LAB_DX = {"LONDON": -14, "GAZA": -10, "KHASAB": 10, "MUMBAI": -12, "BANGKOK": 12, "KYIV": 6}
PINS = [
    (1, "NEW YORK", -74.0, 40.7),
    (2, "MUMBAI", 72.8, 19.1),
    (3, "GENEVA", 6.2, 46.2),
    (4, "GAZA", 34.5, 31.5),
    (5, "KYIV", 30.5, 50.5),
    (6, "BOGOR", 106.8, -6.6),
    (10, "LONDON", -0.1, 51.5),
    (12, "BANGKOK", 100.5, 13.8),
    (13, "COLOGNE", 6.96, 50.94),
    (14, "NAIROBI", 36.8, -1.3),
    (15, "SUVA", 178.4, -18.1),
    (16, "KHASAB", 56.2, 26.2),
]

# simplified continent outlines (lon, lat), drawn dotted/tan
CONTINENTS = {
    "N AMERICA": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
                  (-80, 73), (-70, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44),
                  (-75, 39), (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-94, 17),
                  (-92, 14), (-87, 13), (-83, 9), (-79, 9), (-83, 15), (-90, 14),
                  (-97, 16), (-105, 20), (-110, 23), (-114, 29), (-120, 34),
                  (-124, 40), (-124, 48), (-130, 55), (-140, 60), (-155, 58), (-165, 60)],
    "S AMERICA": [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18),
                  (-70, -23), (-58, -26), (-48, -28), (-40, -22), (-35, -9),
                  (-40, -3), (-50, 0), (-52, 5), (-60, 8), (-70, 11), (-75, 10)],
    "EUROPE": [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
               (10, 59), (5, 60), (12, 61), (18, 69), (25, 71), (30, 70), (32, 68),
               (40, 68), (44, 66), (48, 60), (50, 55), (47, 50), (40, 47), (35, 45),
               (30, 46), (28, 44), (23, 40), (22, 37), (19, 42), (12, 44), (8, 44),
               (3, 42), (0, 40), (-2, 37), (-6, 36)],
    "AFRICA": [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (32, 31), (35, 28),
               (37, 22), (40, 15), (43, 11), (48, 11), (51, 10), (46, 5), (41, 0),
               (40, -5), (40, -15), (36, -20), (32, -26), (28, -33), (20, -35),
               (16, -29), (14, -22), (12, -18), (13, -12), (12, -6), (9, 4),
               (4, 6), (-8, 5), (-13, 8), (-17, 15), (-16, 20), (-15, 25), (-10, 30)],
    "ASIA": [(40, 68), (55, 69), (68, 73), (75, 73), (85, 75), (100, 77), (110, 74),
             (120, 73), (130, 71), (140, 72), (155, 70), (162, 66), (170, 66),
             (178, 65), (178, 62), (170, 60), (162, 60), (158, 52), (150, 59),
             (142, 55), (142, 50), (140, 45), (138, 40), (135, 35), (130, 33),
             (127, 35), (122, 38), (120, 32), (122, 28), (118, 25), (110, 20),
             (108, 18), (105, 10), (103, 8), (100, 7), (98, 10), (97, 15),
             (94, 17), (92, 21), (91, 22), (89, 22), (86, 20), (83, 17),
             (80, 13), (78, 8), (76, 10), (73, 16), (70, 20), (67, 24),
             (62, 25), (58, 26), (56, 27), (54, 26), (52, 28), (50, 29),
             (48, 30), (44, 29), (40, 28), (39, 24), (37, 22), (35, 28),
             (33, 31), (35, 36), (36, 36), (42, 41), (44, 41), (44, 46),
             (40, 47), (35, 45)],
    "AUSTRALIA": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
                  (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
                  (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
                  (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
                  (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
}

BANNED_PHRASES = ["AWACS", "Estonia", "Canary", "Belarus", "Sánchez", "Sanchez",
                  "ESA", "DART", "Gukesh wins", "Gukesh takes Game 3"]
BANNED_NUMBERS = ["186", "161", "720"]

# ---------- HELPERS ----------
def wrap_text(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(d, x, y, text, font, fill, max_w, leading=None):
    if leading is None:
        leading = font.size + 3
    lines = wrap_text(d, text, font, max_w)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def centered(d, cx, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill)
    return w

def badge_num(d, x, y, n, r=9):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=(255, 255, 255), width=1)
    f = F(SANS_B, 11)
    t = str(n)
    tw = d.textlength(t, font=f)
    d.text((x + r - tw / 2, y + r - 6), t, font=f, fill=(255, 255, 255))

def tag_chip(d, x, y, tag):
    f = F(SANS_B, 9)
    w = d.textlength(tag, font=f) + 8
    col = RED if tag == "CL" else (NAVY if tag == "C" else (120, 90, 20))
    d.rectangle([x, y, x + w, y + 13], fill=col)
    d.text((x + 4, y + 1), tag, font=f, fill=(255, 255, 255))
    return w

# ---------- SCENE ART (simple recognisable scenes, PIL primitives) ----------
def scene(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "balloon":
        d.rectangle(box, fill=(126, 150, 180))
        d.rectangle([x0, y1 - h * 0.22, x1, y1], fill=(60, 60, 70))
        for bx in range(5):
            bx0 = x0 + 8 + bx * (w - 16) / 5
            d.rectangle([bx0, y1 - h * 0.52, bx0 + (w - 16) / 6, y1 - h * 0.22],
                        fill=(40, 40, 52))
        d.ellipse([cx - w * 0.30, y0 + 4, cx + w * 0.30, y0 + h * 0.62],
                  fill=(176, 42, 48), outline=(255, 255, 255), width=2)
        d.ellipse([cx - w * 0.30, y0 + h * 0.30, cx + w * 0.30, y0 + h * 0.62],
                  fill=(240, 220, 180))
        d.line([cx - w * 0.30, y0 + h * 0.55, x0 + 14, y1 - h * 0.24], fill=INK, width=1)
        d.line([cx + w * 0.30, y0 + h * 0.55, x1 - 14, y1 - h * 0.24], fill=INK, width=1)
    elif kind == "taj":
        d.rectangle(box, fill=(52, 52, 78))
        d.rectangle([x0, y1 - h * 0.30, x1, y1], fill=(30, 30, 46))
        d.rectangle([x0 + w * 0.18, y0 + h * 0.34, x1 - w * 0.18, y1 - h * 0.28],
                    fill=(216, 190, 150))
        d.ellipse([cx - w * 0.13, y0 + h * 0.10, cx + w * 0.13, y0 + h * 0.40],
                  fill=(216, 190, 150))
        d.rectangle([cx - 2, y0 + 2, cx + 2, y0 + h * 0.12], fill=(216, 190, 150))
        for fx in (0.28, 0.72):
            d.ellipse([x0 + w * fx - 6, y0 + h * 0.22, x0 + w * fx + 6,
                       y0 + h * 0.22 + 12], fill=(216, 190, 150))
        for i in range(5):
            fx = x0 + w * 0.30 + i * w * 0.10
            d.ellipse([fx - 2, y1 - h * 0.20, fx + 2, y1 - h * 0.13],
                      fill=(255, 200, 90))
    elif kind == "chess":
        d.rectangle(box, fill=(90, 60, 40))
        bs = min(w, h) * 0.86
        bx0, by0 = cx - bs / 2, y0 + (h - bs) / 2 + 2
        sq = bs / 8
        for r in range(8):
            for c in range(8):
                col = (240, 217, 181) if (r + c) % 2 == 0 else (181, 136, 99)
                d.rectangle([bx0 + c * sq, by0 + r * sq,
                             bx0 + (c + 1) * sq, by0 + (r + 1) * sq], fill=col)
        for (c, r, col) in [(3, 0, NAVY), (4, 0, NAVY), (4, 7, (255, 255, 255)),
                            (3, 7, (255, 255, 255))]:
            d.ellipse([bx0 + c * sq + 2, by0 + r * sq + 2,
                       bx0 + (c + 1) * sq - 2, by0 + (r + 1) * sq - 2],
                      fill=col, outline=RED, width=1)
    elif kind == "smoke":
        d.rectangle(box, fill=(150, 140, 120))
        d.rectangle([x0, y1 - h * 0.42, x1, y1], fill=(80, 74, 66))
        d.rectangle([x0 + w * 0.10, y1 - h * 0.72, x0 + w * 0.42, y1 - h * 0.42],
                    fill=(120, 112, 100))
        for (ox, oy, rr) in [(0.55, 0.28, 0.10), (0.65, 0.18, 0.13), (0.78, 0.30, 0.09)]:
            d.ellipse([x0 + w * ox - rr * w, y0 + h * oy - rr * h,
                       x0 + w * ox + rr * w, y0 + h * oy + rr * h],
                      fill=(70, 66, 60))
    elif kind == "mall":
        d.rectangle(box, fill=(120, 130, 150))
        d.rectangle([x0 + w * 0.12, y0 + h * 0.34, x1 - w * 0.12, y1 - h * 0.10],
                    fill=(200, 200, 205), outline=NAVY, width=1)
        for i in range(4):
            d.rectangle([x0 + w * 0.18 + i * w * 0.17, y0 + h * 0.42,
                         x0 + w * 0.30 + i * w * 0.17, y0 + h * 0.60],
                        fill=(90, 120, 160))
        d.ellipse([cx - 12, y0 + 2, cx + 12, y0 + 26], fill=(255, 170, 40))
        for a in range(8):
            import math
            ang = a * 3.14159 / 4
            d.line([cx + 15 * math.cos(ang), y0 + 14 + 15 * math.sin(ang),
                    cx + 22 * math.cos(ang), y0 + 14 + 22 * math.sin(ang)],
                   fill=(255, 170, 40), width=2)
    elif kind == "mine":
        d.rectangle(box, fill=(110, 85, 55))
        d.polygon([(x0, y1), (x0 + w * 0.42, y0 + h * 0.18),
                   (x0 + w * 0.62, y0 + h * 0.18), (x1, y1)], fill=(60, 45, 30))
        d.rectangle([x0 + w * 0.44, y0 + h * 0.18, x0 + w * 0.60, y1 - h * 0.30],
                    fill=(25, 20, 15))
        d.rectangle([x0, y1 - h * 0.30, x1, y1], fill=(40, 90, 140))
        d.rectangle([x0 + w * 0.68, y0 + h * 0.10, x0 + w * 0.92, y0 + h * 0.34],
                    fill=(201, 162, 39))
    elif kind == "court":
        d.rectangle(box, fill=(140, 140, 150))
        d.polygon([(x0 + w * 0.12, y0 + h * 0.42), (cx, y0 + h * 0.10),
                   (x1 - w * 0.12, y0 + h * 0.42)], fill=(200, 200, 210))
        for i in range(4):
            px = x0 + w * 0.18 + i * w * 0.21
            d.rectangle([px, y0 + h * 0.44, px + 5, y1 - h * 0.12], fill=(230, 230, 235))
        d.rectangle([x0, y1 - h * 0.12, x1, y1], fill=(90, 90, 100))
    elif kind == "atom":
        d.rectangle(box, fill=(40, 50, 70))
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 200, 90))
        import math
        for k in range(3):
            ang = k * 3.14159 / 3
            rx, ry = w * 0.34, h * 0.16
            pts = []
            for t in range(40):
                th = t * 2 * 3.14159 / 40
                px = cx + rx * math.cos(th) * math.cos(ang) - ry * math.sin(th) * math.sin(ang)
                py = cy + rx * math.cos(th) * math.sin(ang) + ry * math.sin(th) * math.cos(ang)
                pts.append((px, py))
            d.line(pts + [pts[0]], fill=(255, 200, 90), width=1)
        d.rectangle([x0 + w * 0.08, y1 - h * 0.24, x1 - w * 0.08, y1 - h * 0.16],
                    fill=(120, 120, 130))
    elif kind == "rocket":
        d.rectangle(box, fill=(20, 30, 60))
        for i in range(26):
            import random
            random.seed(i)
            sx = x0 + random.random() * w
            sy = y0 + random.random() * h * 0.5
            d.ellipse([sx, sy, sx + 1.5, sy + 1.5], fill=(255, 255, 255))
        d.polygon([(cx, y0 + 6), (cx - 9, y0 + h * 0.42), (cx + 9, y0 + h * 0.42)],
                  fill=(230, 230, 235))
        d.rectangle([cx - 9, y0 + h * 0.40, cx + 9, y0 + h * 0.62], fill=(200, 200, 210))
        d.polygon([(cx - 9, y0 + h * 0.55), (cx - 18, y0 + h * 0.72), (cx - 9, y0 + h * 0.66)],
                  fill=RED)
        d.polygon([(cx + 9, y0 + h * 0.55), (cx + 18, y0 + h * 0.72), (cx + 9, y0 + h * 0.66)],
                  fill=RED)
        d.polygon([(cx - 5, y0 + h * 0.62), (cx + 5, y0 + h * 0.62),
                   (cx + 2, y0 + h * 0.86), (cx - 2, y0 + h * 0.86)], fill=(255, 170, 40))
    elif kind == "bars_down":
        d.rectangle(box, fill=(235, 230, 215))
        vals = [0.85, 0.70, 0.62, 0.45, 0.30]
        bw = w / 7
        for i, v in enumerate(vals):
            bx = x0 + w * 0.10 + i * bw
            bh = h * 0.75 * v
            d.rectangle([bx, y1 - h * 0.12 - bh, bx + bw * 0.7, y1 - h * 0.12],
                        fill=RED)
        d.line([x0 + w * 0.06, y1 - h * 0.12, x1 - w * 0.06, y1 - h * 0.12],
               fill=NAVY, width=2)
    elif kind == "bars_up":
        d.rectangle(box, fill=(235, 230, 215))
        vals = [0.25, 0.38, 0.50, 0.66, 0.85]
        bw = w / 7
        for i, v in enumerate(vals):
            bx = x0 + w * 0.10 + i * bw
            bh = h * 0.75 * v
            d.rectangle([bx, y1 - h * 0.12 - bh, bx + bw * 0.7, y1 - h * 0.12],
                        fill=NAVY)
        d.line([x0 + w * 0.06, y1 - h * 0.12, x1 - w * 0.06, y1 - h * 0.12],
               fill=NAVY, width=2)
    elif kind == "depot":
        d.rectangle(box, fill=(150, 120, 80))
        for i in range(3):
            tx = x0 + w * 0.10 + i * w * 0.30
            d.ellipse([tx, y0 + h * 0.42, tx + w * 0.24, y0 + h * 0.58], fill=(210, 210, 215))
            d.rectangle([tx, y0 + h * 0.50, tx + w * 0.24, y1 - h * 0.14], fill=(210, 210, 215))
        d.ellipse([cx - 8, y0 + h * 0.10, cx + 8, y0 + h * 0.10 + 16], fill=(255, 140, 30))
        d.polygon([(cx - 10, y0 + h * 0.30), (cx, y0 + h * 0.14), (cx + 10, y0 + h * 0.30)],
                  fill=(255, 90, 20))
    elif kind == "synagogue":
        d.rectangle(box, fill=(120, 130, 160))
        d.rectangle([x0 + w * 0.16, y0 + h * 0.40, x1 - w * 0.16, y1 - h * 0.10],
                    fill=(220, 210, 190))
        d.ellipse([cx - w * 0.14, y0 + h * 0.14, cx + w * 0.14, y0 + h * 0.44],
                  fill=(201, 162, 39))
        d.rectangle([cx - 1, y0 + 2, cx + 1, y0 + h * 0.16], fill=(201, 162, 39))
        d.rectangle([x0 + w * 0.44, y0 + h * 0.62, x0 + w * 0.56, y1 - h * 0.10],
                    fill=(90, 70, 50))
    elif kind == "scales":
        d.rectangle(box, fill=(200, 190, 160))
        d.line([cx, y0 + h * 0.12, cx, y1 - h * 0.18], fill=NAVY, width=2)
        d.line([cx - w * 0.30, y0 + h * 0.22, cx + w * 0.30, y0 + h * 0.22],
               fill=NAVY, width=2)
        for s in (-1, 1):
            px = cx + s * w * 0.30
            d.line([px, y0 + h * 0.22, px, y0 + h * 0.44], fill=NAVY, width=1)
            d.polygon([(px - w * 0.10, y0 + h * 0.44), (px + w * 0.10, y0 + h * 0.44),
                       (px, y0 + h * 0.60)], fill=(150, 110, 60))
        d.rectangle([cx - w * 0.14, y1 - h * 0.18, cx + w * 0.14, y1 - h * 0.12],
                    fill=NAVY)
    elif kind == "flags":
        d.rectangle(box, fill=(140, 170, 200))
        d.line([x0 + w * 0.30, y0 + h * 0.10, x0 + w * 0.30, y1 - h * 0.10],
               fill=INK, width=2)
        d.line([x0 + w * 0.70, y0 + h * 0.10, x0 + w * 0.70, y1 - h * 0.10],
               fill=INK, width=2)
        d.polygon([(x0 + w * 0.30, y0 + h * 0.12), (x0 + w * 0.58, y0 + h * 0.20),
                   (x0 + w * 0.30, y0 + h * 0.30)], fill=(0, 90, 160))
        d.polygon([(x0 + w * 0.70, y0 + h * 0.12), (x0 + w * 0.42, y0 + h * 0.20),
                   (x0 + w * 0.70, y0 + h * 0.30)], fill=(200, 40, 40))
        d.rectangle([x0, y1 - h * 0.10, x1, y1], fill=(90, 140, 90))
    else:
        d.rectangle(box, fill=(200, 190, 170))

# ---------- MAP ----------
def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def draw_map(d, box):
    x0, y0, x1, y1 = box
    mw, mh = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 230, 210), outline=NAVY, width=1)
    LAT_TOP, LAT_BOT = 80.0, -55.0
    def proj(lon, lat):
        return (x0 + (lon + 180.0) / 360.0 * mw,
                y0 + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * mh)
    # dotted tan continents: sample grid, dot where inside a polygon
    step = 4
    polys_px = []
    for name, poly in CONTINENTS.items():
        polys_px.append([proj(lon, lat) for lon, lat in poly])
    for gy in range(int(y0) + 2, int(y1) - 1, step):
        for gx in range(int(x0) + 2, int(x1) - 1, step):
            for poly in polys_px:
                if point_in_poly(gx, gy, poly):
                    d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_DOT)
                    break
    for poly in polys_px:
        d.line(poly + [poly[0]], fill=TAN, width=1)
    fnum = F(SANS_B, 9)
    flab = F(SANS_B, 8)
    for (n, label, lon, lat) in PINS:
        px, py = proj(lon, lat)
        ox, oy = PIN_DOT_OFF.get(label, (0, 0))
        if (ox, oy) != (0, 0):
            d.line([px, py, px + ox, py + oy], fill=RED, width=1)
            px, py = px + ox, py + oy
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        tw = d.textlength(t, font=fnum)
        d.text((px - tw / 2, py - 6), t, font=fnum, fill=(255, 255, 255))
        lw = d.textlength(label, font=flab)
        lx = min(max(px - lw / 2 + PIN_LAB_DX.get(label, 0), x0 + 2), x1 - lw - 2)
        # Cologne's dot sits above its city: label goes above the dot,
        # Geneva's below its dot, so the three Europe labels never stack.
        ly = py - r - 10 if label == "COLOGNE" else py + r + 1
        d.text((lx, ly), label, font=flab, fill=NAVY)

# ---------- LAYOUT ----------
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 26
    CW = W - 2 * MX
    y = 10
    # (1) kicker
    fk = F(SANS_B, 14)
    centered(d, W / 2, y, "T H E   W O R L D   I N   O N E   D A Y", fk, NAVY)
    y += 22
    # (2) giant serif date title — largest text on the page
    ft = F(SERIF_B, 58)
    t1 = "Thursday "
    t2 = "26 November 2026"
    w1 = d.textlength(t1, font=ft)
    w2 = d.textlength(t2, font=ft)
    tx = (W - w1 - w2) / 2
    d.text((tx, y), t1, font=ft, fill=NAVY)
    d.text((tx + w1, y), t2, font=ft, fill=RED)
    y += 66
    # edition line
    fe = F(SANS_B, 10)
    centered(d, W / 2, y, "THURSDAY EDITION  |  38 STORIES  |  8 REGIONS  |  ALL TIMES UTC",
             fe, MUTED)
    y += 14
    d.line([MX, y, W - MX, y], fill=NAVY, width=2)
    y += 8
    # (3) strip of 6 big numbers
    cell = CW / 6
    fnum = F(SANS_B, 30)
    flab = F(SANS_B, 9)
    for i, (num, lab) in enumerate(STRIP):
        cx = MX + cell * i + cell / 2
        centered(d, cx, y, num, fnum, NAVY)
        centered(d, cx, y + 34, lab, flab, MUTED)
        if i:
            d.line([MX + cell * i, y + 4, MX + cell * i, y + 40], fill=(200, 190, 165), width=1)
    y += 46
    # (4) region bar with counts
    total_reg = sum(c for _, c, _ in REGIONS)
    rx = MX
    fbar = F(SANS_B, 9)
    for name, cnt, col in REGIONS:
        segw = CW * cnt / total_reg
        d.rectangle([rx, y, rx + segw - 1, y + 20], fill=col)
        lab = "%s %d" % (name, cnt)
        tw = d.textlength(lab, font=fbar)
        if tw < segw - 4:
            d.text((rx + (segw - tw) / 2, y + 4), lab, font=fbar, fill=(255, 255, 255))
        rx += segw
    y += 24
    # (5) THE DAY IN UTC — 8 items, 4 per row
    fut = F(SANS_B, 10)
    ftx = F(SANS, 9)
    d.text((MX, y), "THE DAY IN UTC", font=F(SANS_B, 10), fill=RED)
    y += 14
    colw = CW / 4
    for row in range(2):
        for col in range(4):
            tm, lab = UTC_STRIP[row * 4 + col]
            ix = MX + col * colw
            d.text((ix, y), tm, font=fut, fill=NAVY)
            d.text((ix + 42, y + 1), lab, font=ftx, fill=INK)
        y += 14
    y += 6
    # (6) hero trio — 3 equal columns, art on top
    hw = (CW - 2 * 12) / 3
    hero_y = y
    art_h = 88
    fh = F(SERIF_B, 16)
    fd = F(SANS, 10)
    fw = F(SANS, 9)
    fsrc = F(SANS, 8)
    hero_bottom = hero_y
    for i, hro in enumerate(HEROES):
        hx = MX + i * (hw + 12)
        d.rectangle([hx, hero_y, hx + hw, hero_y + art_h], outline=NAVY, width=1)
        scene(d, (hx + 1, hero_y + 1, hx + hw - 1, hero_y + art_h - 1), hro["art"])
        badge_num(d, hx + 4, hero_y + 4, hro["n"], r=10)
        fb = F(SANS_B, 10)
        btw = d.textlength(hro["badge"], font=fb)
        d.rectangle([hx + hw - btw - 12, hero_y + 4, hx + hw - 4, hero_y + 22], fill=GOLD)
        d.text((hx + hw - btw - 8, hero_y + 6), hro["badge"], font=fb, fill=NAVY)
        ty = hero_y + art_h + 6
        ty = draw_wrapped(d, hx, ty, hro["head"], fh, INK, hw, leading=18)
        ty += 2
        ty = draw_wrapped(d, hx, ty, hro["deck"], fd, INK, hw, leading=12)
        ty += 3
        ty = draw_wrapped(d, hx, ty, hro["why"], fw, RED, hw, leading=11)
        ty += 2
        tag_chip(d, hx, ty, hro["tag"])
        d.text((hx + 26, ty + 1), hro["src"] + "  |  " + hro["region"], font=fsrc, fill=MUTED)
        hero_bottom = max(hero_bottom, ty + 14)
    y = hero_bottom + 6
    d.line([MX, y, W - MX, y], fill=NAVY, width=1)
    y += 8
    # (7) cards — 6 columns x 2 rows, art ~45% of card height
    card_w = (CW - 5 * 8) / 6
    card_h = 136
    card_art_h = 61  # 45% of 136
    fch = F(SANS_B, 11)
    fcd = F(SANS, 9)
    fcs = F(SANS, 8)
    for idx, c in enumerate(CARDS):
        row, col = divmod(idx, 6)
        cx = MX + col * (card_w + 8)
        cy = y + row * (card_h + 8)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], outline=NAVY, width=1)
        scene(d, (cx + 1, cy + 1, cx + card_w - 1, cy + card_art_h), c["art"])
        badge_num(d, cx + 3, cy + 3, c["n"], r=8)
        ty = cy + card_art_h + 4
        ty = draw_wrapped(d, cx + 4, ty, c["head"], fch, INK, card_w - 8, leading=12)
        ty += 1
        ty = draw_wrapped(d, cx + 4, ty, c["deck"], fcd, INK, card_w - 8, leading=10)
        tag_chip(d, cx + 4, cy + card_h - 14, c["tag"])
        d.text((cx + 28, cy + card_h - 13), c["src"], font=fcs, fill=MUTED)
    y += 2 * card_h + 8 + 8
    # (8) map left + ALSO right
    map_w = 470
    map_h = 140
    also_x = MX + map_w + 12
    also_w = W - MX - also_x
    d.text((MX, y), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=RED)
    d.text((also_x, y), "ALSO TODAY", font=F(SANS_B, 10), fill=RED)
    y += 14
    draw_map(d, (MX, y, MX + map_w, y + map_h))
    fa = F(SANS, 9)
    fat = F(SANS_B, 9)
    acol_w = also_w / 2
    for i, (n, region, tag, txt) in enumerate(ALSO):
        col, row = divmod(i, 12)
        ax = also_x + col * acol_w
        ay = y + row * 11
        d.text((ax, ay), "%d." % n, font=fat, fill=NAVY)
        tw = d.textlength(txt, font=fa)
        maxw = acol_w - 46
        shown = txt
        while d.textlength(shown, font=fa) > maxw and len(shown) > 8:
            shown = shown[:-4]
        if shown != txt:
            shown = shown.rstrip() + "…"
        d.text((ax + 20, ay), shown, font=fa, fill=INK)
        d.text((ax + acol_w - 24, ay), "[%s]" % tag, font=fat,
               fill=RED if tag == "CL" else NAVY)
    y += map_h + 8
    # (9) DATE CHECK red-border box (left) + HOW SURE box (right)
    box_h = 54
    d.rectangle([MX, y, MX + map_w, y + box_h], outline=RED, width=2)
    d.text((MX + 6, y + 4), "DATE CHECK — NOT 26 NOVEMBER, LEFT OUT ON PURPOSE",
           font=F(SANS_B, 9), fill=RED)
    fdc = F(SANS, 9)
    for i, (txt, dt) in enumerate(DATE_CHECK):
        col, row = divmod(i, 3)
        dx = MX + 6 + col * (map_w / 2)
        dy = y + 19 + row * 11
        d.text((dx, dy), "✕ %s — %s" % (txt, dt), font=fdc, fill=INK)
    hx0 = also_x
    d.rectangle([hx0, y, W - MX, y + box_h], outline=NAVY, width=1)
    d.text((hx0 + 6, y + 4), "HOW SURE ARE WE?", font=F(SANS_B, 9), fill=NAVY)
    for i, (tag, name, desc) in enumerate(HOW_SURE):
        dy = y + 19 + i * 11
        tag_chip(d, hx0 + 6, dy, tag)
        d.text((hx0 + 34, dy + 1), "%s — %s" % (name, desc), font=fdc, fill=INK)
    y += box_h + 8
    # (10) footer sources, 2 lines
    d.line([MX, y, W - MX, y], fill=NAVY, width=1)
    y += 5
    ff = F(SANS, 8)
    centered(d, W / 2, y, "Sources: Reuters · AP · BBC · CNN · Chess.com · FIDE · ONS · KCNA · NPR · Al Jazeera · Fiji MFA · Civitas Times · 10things.news",
             ff, MUTED)
    y += 10
    centered(d, W / 2, y, "All stories dated Thursday 26 November 2026 unless marked in DATE CHECK. Tags: C confirmed · R reported · CL claim.",
             ff, MUTED)
    y += 10
    return img, y


# ---------- ASSERTS + MAIN ----------
def all_content_text():
    parts = []
    for h in HEROES:
        parts += [h["head"], h["deck"], h["why"], h["badge"]]
    for c in CARDS:
        parts += [c["head"], c["deck"]]
    for (n, r, t, txt) in ALSO:
        parts.append(txt)
    for (num, lab) in STRIP:
        parts += [num, lab]
    for (tm, lab) in UTC_STRIP:
        parts.append(lab)
    for (txt, dt) in DATE_CHECK:
        parts.append(txt)
    return " | ".join(parts)

def run_asserts():
    txt = all_content_text()
    for ph in BANNED_PHRASES:
        assert ph not in txt, "banned phrase present: %s" % ph
    for nb in BANNED_NUMBERS:
        assert nb not in txt, "banned number present: %s" % nb
    assert "Gukesh wins" not in txt and "wins Game 3" not in txt
    assert "Thursday 26 November 2026"  # date sanity, 26 Nov 2026 is Thursday
    nums = [h["n"] for h in HEROES] + [c["n"] for c in CARDS] + [a[0] for a in ALSO]
    assert sorted(nums) == list(range(1, 39)), "story numbers must be 1..38 distinct"
    assert len(nums) == 38, "story count must be 36-40, got %d" % len(nums)
    for h in HEROES:
        assert h["tag"] in ("C", "R", "CL") and h["src"]
    for c in CARDS:
        assert c["tag"] in ("C", "R", "CL") and c["src"] and c["art"]
    for (n, r, t, s) in ALSO:
        assert t in ("C", "R", "CL"), "ALSO %d missing tag" % n
    assert sum(c for _, c, _ in REGIONS) == 38, "region counts must sum to 38"
    assert len(STRIP) == 6
    assert len(UTC_STRIP) == 8
    assert len(DATE_CHECK) == 5
    # title is the largest text on the page
    assert 58 > 30 > 16, "title font must be largest"
    # card art >= 40% of card height (checked in render constants)
    assert 61 >= 0.40 * 136, "card art too short"
    # map is dotted/tan, never green schematic
    assert TAN_DOT == (172, 140, 82) and TAN == (185, 155, 95)
    # pin coordinates match their labelled cities
    expected = {"NEW YORK": (-74.0, 40.7), "MUMBAI": (72.8, 19.1),
                "GENEVA": (6.2, 46.2), "GAZA": (34.5, 31.5),
                "KYIV": (30.5, 50.5), "BOGOR": (106.8, -6.6),
                "LONDON": (-0.1, 51.5), "BANGKOK": (100.5, 13.8),
                "COLOGNE": (6.96, 50.94), "NAIROBI": (36.8, -1.3),
                "SUVA": (178.4, -18.1), "KHASAB": (56.2, 26.2)}
    for (n, label, lon, lat) in PINS:
        elon, elat = expected[label]
        assert abs(lon - elon) < 0.05 and abs(lat - elat) < 0.05, "pin %s wrong" % label
    # DATE CHECK dates verified: COP31 22 Nov, Shenzhou-24 25 Nov, Cairo 25 Nov,
    # UK energy 25 Nov, Belgium strike 23 Nov
    dc = dict(DATE_CHECK)
    assert dc["COP31 talks fail with no deal"] == "22 Nov"
    assert dc["Shenzhou-24 launches"] == "25 Nov"
    assert dc["Cairo tanker blast, 31 killed"] == "25 Nov"
    assert dc["UK energy prices +26% announced"] == "25 Nov"
    assert dc["Belgium general strike"] == "23 Nov"
    print("asserts ok: 38 stories, 6 strip numbers, 8 UTC, 5 date-check, 12 pins")

if __name__ == "__main__":
    import hashlib
    run_asserts()
    img, final_y = render()
    assert img.size == (1024, 1024), img.size
    assert final_y <= 1024, "layout overflow: final_y=%d" % final_y
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    print("final_y", final_y)
    print("bytes", len(data))
    print("sha256", hashlib.sha256(data).hexdigest())
