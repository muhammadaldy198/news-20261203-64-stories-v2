#!/usr/bin/env python3
"""Draw a one-page broadsheet of Thursday 3 December 2026 world news.

1024x1024 PNG. Everything is drawn in code with Pillow; the scenes are
simple drawings, not photographs. Deterministic: no clock, no random.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (24, 26, 34)
NAVY = (10, 38, 74)
RED = (178, 34, 34)
GOLD = (201, 148, 42)
GREY = (96, 98, 108)
LINE = (205, 198, 182)
GREEN = (22, 122, 62)
BLUE = (28, 84, 168)
ORANGE = (214, 104, 22)
PURPLE = (122, 62, 158)
STATUS = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": ORANGE, "CLAIM": PURPLE}

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_C = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
SANS_CB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, width, leading, fill=INK, max_lines=4):
    for i, ln in enumerate(wrap(s, font, width)[:max_lines]):
        text(x, y + i * leading, ln, font, fill)
    return y + min(len(wrap(s, font, width)), max_lines) * leading


# ---------------------------------------------------------------- scenes
def scene(kind, x0, y0, x1, y1, accent):
    """Small drawn scene band inside a card."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 240, 244))
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "mall":  # building + blast
        d.rectangle([x0 + 14, y1 - 26, x0 + w * 0.55, y1 - 6], fill=(120, 130, 145))
        for i in range(6):
            d.rectangle([x0 + 20 + i * 22, y1 - 20, x0 + 32 + i * 22, y1 - 11],
                        fill=(240, 220, 150))
        d.polygon([(x1 - 70, y0 + 6), (x1 - 52, y0 + 20), (x1 - 34, y0 + 8),
                   (x1 - 44, y0 + 26), (x1 - 60, y0 + 30)], fill=RED)
        d.ellipse([x1 - 66, y0 + 12, x1 - 42, y0 + 32], fill=(245, 160, 40))
    elif kind == "heat":  # warming bars
        for i in range(14):
            bh = 6 + i * (h - 14) / 13
            col = (240, 190, 90) if i < 5 else (232, 120, 50) if i < 10 else RED
            d.rectangle([x0 + 12 + i * (w - 90) / 14, y1 - 6 - bh,
                         x0 + 12 + (i + 0.72) * (w - 90) / 14, y1 - 6], fill=col)
        d.line([x0 + 8, y0 + 12, x1 - 74, y0 + 12], fill=RED, width=2)
    elif kind == "parliament":  # dome + seat dots
        d.pieslice([cx - 90, y0 + 2, cx - 10, y0 + 52], 180, 360, fill=(150, 120, 80))
        d.rectangle([cx - 96, y1 - 14, cx - 4, y1 - 6], fill=(120, 96, 64))
        for r in range(4):
            for i in range(11 - r):
                px = cx + 6 + i * 13 + r * 6
                py = y1 - 10 - r * 10
                d.ellipse([px, py, px + 8, py + 8],
                          fill=[RED, GOLD, GREEN, BLUE][(i + r) % 4])
    elif kind == "tower":  # tower + debris
        d.rectangle([cx - 12, y0 + 6, cx + 12, y1 - 6], fill=(130, 140, 155))
        for i in range(4):
            d.rectangle([cx - 8, y0 + 12 + i * 9, cx + 8, y0 + 17 + i * 9],
                        fill=(245, 225, 160))
        for dx, dy in [(-46, 4), (-30, 16), (34, 8), (50, 20), (24, 24)]:
            d.polygon([(cx + dx, cy + dy), (cx + dx + 7, cy + dy + 3),
                       (cx + dx + 2, cy + dy + 8)], fill=RED)
    elif kind == "train":
        d.rectangle([x0 + 16, cy - 8, x1 - 30, cy + 12], fill=(52, 74, 110))
        for i in range(7):
            d.rectangle([x0 + 24 + i * 24, cy - 4, x0 + 40 + i * 24, cy + 4],
                        fill=(240, 224, 170))
        d.line([x0 + 8, y1 - 8, x1 - 8, y1 - 8], fill=GREY, width=3)
        d.ellipse([x1 - 34, cy - 16, x1 - 12, cy + 6], fill=(70, 90, 120))
    elif kind == "flood":
        for r in range(3):
            pts = []
            for i in range(25):
                px = x0 + 8 + i * (w - 16) / 24
                py = y0 + 12 + r * 12 + (4 if i % 2 else -4)
                pts.append((px, py))
            d.line(pts, fill=(60, 120, 190), width=4)
        d.polygon([(cx - 26, y0 + 16), (cx, y0 + 2), (cx + 26, y0 + 16)], fill=RED)
    elif kind == "tents":
        for i, tx in enumerate(range(int(x0) + 18, int(x1) - 30, 44)):
            d.polygon([(tx, y1 - 8), (tx + 18, y0 + 10), (tx + 36, y1 - 8)],
                      fill=(196, 178, 150) if i % 2 else (170, 152, 124))
        d.line([x0 + 6, y1 - 7, x1 - 6, y1 - 7], fill=(90, 140, 200), width=4)
    elif kind == "votes":  # ballot rows
        for r in range(3):
            for i in range(9):
                px, py = x0 + 16 + i * 20, y0 + 8 + r * 13
                d.rectangle([px, py, px + 13, py + 9],
                            fill=[GREEN, GOLD, BLUE][(i + r) % 3])
    elif kind == "jobs":  # falling line
        pts = [(x0 + 12 + i * (w - 70) / 8, y0 + 8 + i * i * (h - 18) / 64)
               for i in range(9)]
        d.line(pts, fill=GREEN, width=4)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=GREEN)
    elif kind == "steps":
        for i in range(8):
            d.rectangle([x0 + 14 + i * 22, y1 - 8 - i * 4,
                         x0 + 34 + i * 22, y1 - 8], fill=BLUE if i < 7 else RED)
    elif kind == "chip":
        d.rectangle([cx - 30, cy - 16, cx + 30, cy + 16], fill=(30, 34, 48))
        for i in range(-2, 3):
            d.line([cx + i * 12, cy - 16, cx + i * 12, cy - 24], fill=GREY, width=3)
            d.line([cx + i * 12, cy + 16, cx + i * 12, cy + 24], fill=GREY, width=3)
        text(cx, cy, "AI", F(SANS_B, 20), (250, 220, 120), "mm")
    elif kind == "shield":
        d.polygon([(cx, y0 + 4), (cx + 30, y0 + 12), (cx + 30, cy + 8),
                   (cx, y1 - 4), (cx - 30, cy + 8), (cx - 30, y0 + 12)],
                  fill=(40, 70, 140))
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(250, 220, 120))
    elif kind == "orbit":
        d.rectangle([x0, y0, x1, y1], fill=(16, 26, 54))
        for sx, sy in [(30, 10), (70, 26), (120, 8), (160, 30), (52, 34)]:
            if x0 + sx < x1 - 6:
                d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3],
                          fill=(255, 255, 255))
        d.ellipse([cx - 34, cy - 13, cx + 34, cy + 13], outline=GOLD, width=3)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(210, 180, 130))
        d.ellipse([cx + 26, cy - 16, cx + 36, cy - 6], fill=(240, 240, 240))
    d.rectangle([x0, y0, x1, y1], outline=LINE)


# ------------------------------------------------------------------ cards
def card(x, y, w, h, n, kicker, head, body, src, status, kind, badge,
         head_size=19, body_size=12.5, why=None):
    d.rectangle([x, y, x + w, y + h], fill=(255, 253, 248), outline=LINE, width=1)
    band = 46 if head_size > 17 else 36
    scene(kind, x + 1, y + 1, x + w - 1, y + band, RED)
    d.ellipse([x + 7, y + 6, x + 29, y + 28], fill=RED)
    text(x + 18, y + 17, str(n), F(SANS_B, 13), (255, 255, 255), "mm")
    bw = d.textlength(badge, font=F(SANS_CB, 12)) + 14
    d.rectangle([x + w - bw - 6, y + 6, x + w - 6, y + 24], fill=NAVY)
    text(x + w - bw / 2 - 6, y + 15, badge, F(SANS_CB, 12), (255, 235, 190), "mm")
    ty = y + band + 6
    text(x + 9, ty, kicker, F(SANS_CB, 11.5), RED)
    ty += 16
    ty = para(x + 9, ty, head, F(SERIF, head_size), w - 18, head_size + 3,
              max_lines=3)
    ty += 2
    ty = para(x + 9, ty, body, F(SANS_C, body_size), w - 18, body_size + 3.5,
              fill=(52, 54, 64), max_lines=4)
    if why:
        ty += 2
        para(x + 9, ty, why, F(SANS_C, body_size), w - 18, body_size + 3.5,
             fill=GREY, max_lines=3)
    text(x + 9, y + h - 17, src, F(SANS_C, 11.5), GREY)
    pw = d.textlength(status, font=F(SANS_CB, 11)) + 12
    d.rounded_rectangle([x + w - pw - 7, y + h - 21, x + w - 7, y + h - 4],
                        4, fill=STATUS[status])
    text(x + w - pw / 2 - 7, y + h - 12.5, status, F(SANS_CB, 11),
         (255, 255, 255), "mm")


# ----------------------------------------------------------------- header
d.rectangle([0, 0, W, 24], fill=NAVY)
text(12, 12, "THE WORLD IN ONE DAY", F(SANS_CB, 14), (255, 235, 190), "lm")
text(W - 12, 12, "64 DATED STORIES · 14 REGIONS · 13 DRAWN SCENES + MAP · SOURCED · TIMES UTC",
     F(SANS_CB, 13), (255, 255, 255), "rm")

text(12, 30, "Thursday 3 December 2026", F(SERIF, 44), INK)
text(13, 86, "Kyiv mall strike kills five · November past 2°C · India backs 850-seat house",
     F(SERIF_R, 15), RED)

# world map panel with numbered pins for the 13 drawn stories
mx0, my0, mx1, my1 = 692, 30, 1012, 128
d.rectangle([mx0, my0, mx1, my1], fill=(232, 239, 246), outline=LINE)
text(mx0 + 8, my0 + 4, "WHERE IT HAPPENED", F(SANS_CB, 11), NAVY)
text(mx1 - 8, my0 + 4, "PINS 1–13", F(SANS_CB, 11), GREY, "ra")
LAND = (176, 196, 168)
# rough continent silhouettes in panel coordinates
continents = [
    [(706, 58), (742, 46), (770, 52), (766, 72), (748, 84), (752, 100),
     (736, 118), (724, 100), (712, 82)],                                   # Americas N
    [(748, 100), (766, 104), (762, 124), (750, 126)],                      # Americas S
    [(812, 52), (838, 44), (852, 56), (842, 66), (820, 66), (810, 60)],    # Europe
    [(820, 70), (848, 70), (856, 92), (842, 118), (828, 104), (818, 86)],  # Africa
    [(854, 48), (930, 40), (972, 52), (958, 72), (920, 78), (900, 96),
     (884, 78), (862, 70)],                                                # Asia
    [(940, 100), (972, 98), (980, 114), (950, 120)],                       # Oceania
]
for poly in continents:
    d.polygon(poly, fill=LAND, outline=(140, 165, 135))
pins = {1: (850, 50), 2: (798, 98), 3: (904, 78), 4: (870, 72), 5: (948, 58),
        6: (916, 68), 7: (858, 82), 8: (850, 98), 9: (734, 60), 10: (834, 60),
        11: (754, 70), 12: (820, 50), 13: (990, 62)}
for n, (px, py) in pins.items():
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
    text(px, py, str(n), F(SANS_B, 9.5), (255, 255, 255), "mm")

# numbers strip
stats = [("5", "killed in Kyiv strikes Thu"), ("+2.05°C", "November above pre-industrial"),
         ("550>850", "India seat cap backed 177–65"), ("181,000", "US jobless filings, 1969 low"),
         ("4,902", "Gaza families hit by flooding"), ("3,915", "Nepal missing declared dead")]
sy = 136
d.line([12, sy, W - 12, sy], fill=INK, width=2)
text(12, sy + 8, "THURSDAY\nIN NUMBERS", F(SANS_CB, 13), RED)
colw = (W - 130) / 6
for i, (big, small) in enumerate(stats):
    x = 118 + i * colw
    if i:
        d.line([x - 8, sy + 8, x - 8, sy + 42], fill=LINE)
    text(x, sy + 6, big, F(SERIF, 24), NAVY)
    para(x, sy + 36, small, F(SANS_C, 11), colw - 14, 12, fill=GREY, max_lines=2)

# timeline
ty = 196
d.rectangle([12, ty, W - 12, ty + 22], fill=NAVY)
text(20, ty + 11, "THURSDAY IN UTC", F(SANS_CB, 12.5), (255, 235, 190), "lm")
text(150, ty + 11,
     "01:59 Riyadh debris  ·  02:21 Mackay quake  ·  morning Kyiv mall hit  ·  India vote 177–65  ·  15:00 Huang at Senate  ·  20:14 Clipper flyby",
     F(SANS_C, 13.5), (255, 255, 255), "lm")

# lead cards
leads = [
    (1, "UKRAINE · WAR · KYIV", "Russian strike hits Kyiv mall, killing five",
     "Daytime drone hit Obolon's Oasis mall after an all-clear; 31+ hurt, metro shut.",
     "WHY IT MATTERS: Third straight day of daylight strikes.",
     "3 Dec · AP · Kyiv Post", "CONFIRMED", "mall", "5 KILLED"),
    (2, "GLOBAL · CLIMATE", "November first month past 2°C of warming",
     "Preliminary Copernicus data: November 2.05°C above pre-industrial, a monthly record.",
     "WHY IT MATTERS: One month is not the Paris average.",
     "3 Dec · AFP · Copernicus", "OFFICIAL", "heat", "+2.05°C"),
    (3, "INDIA · PARLIAMENT · NEW DELHI", "India votes to grow lower house to 850 seats",
     "Upper house passed it 177–65; Lok Sabha may rise 543 to 850, a third for women.",
     "WHY IT MATTERS: States must still ratify the new map.",
     "3 Dec · BBC · The Hindu", "CONFIRMED", "parliament", "177–65"),
]
cw = (W - 24 - 16) / 3
for i, (n, k, hd, bd, why, src, st, kind, badge) in enumerate(leads):
    card(12 + i * (cw + 8), 224, cw, 192, n, k, hd, bd, src, st, kind, badge,
         head_size=19, body_size=12.5, why=why)

rows = [
    [(4, "SAUDI · WAR · RIYADH", "Houthi missile debris hits Riyadh tower",
      "Debris from an intercepted missile fell at 01:59, hurting four.",
      "3 Dec · AFP · Civil Defence", "OFFICIAL", "tower", "4 HURT"),
     (5, "CHINA · NORTH KOREA", "Kim Jong Un wraps three-day China visit",
      "Tours Tianjin port and a factory, then boards his armoured train.",
      "3 Dec · AP · Yonhap", "CONFIRMED", "train", "VISIT ENDS"),
     (6, "NEPAL · DISASTER", "Nepal declares 3,915 flood missing dead",
      "3,292 Nepalis, 623 foreigners from August floods; families can claim aid.",
      "3 Dec · AP · CNN", "OFFICIAL", "flood", "3,915 DEAD"),
     (7, "GAZA · HUMANITARIAN", "Winter storm floods 67 Gaza tent camps",
      "Rain hit 4,902 displaced families; a boy of five drowned.",
      "3 Dec · Anadolu · Reuters", "REPORTED", "tents", "4,902 FAMILIES"),
     (8, "ETHIOPIA · POLITICS · ADDIS ABABA", "Ethiopia votes to turn presidential",
      "Both houses back executive presidency; Abiy set for April 2027.",
      "3 Dec · Reuters · AP", "CONFIRMED", "votes", "NEW SYSTEM")],
    [(9, "US · ECONOMY · WASHINGTON", "US jobless claims fall to lowest since 1969",
      "Weekly filings fell to 181,000 in a tight labour market.",
      "3 Dec · US Labor Dept", "OFFICIAL", "jobs", "181,000"),
     (10, "EUROPE · DIPLOMACY · BRUSSELS", "EU ministers agree to curb Russian visas",
      "Eight-step plan cuts non-essential Russian travel to a minimum.",
      "3 Dec · EU Council", "OFFICIAL", "steps", "8 STEPS"),
     (11, "US · TECH · WASHINGTON", "US Senate questions Nvidia chief on chips",
      "Huang vows probe into China chip diversion; warns bans aid rivals.",
      "3 Dec · US Senate · AP", "OFFICIAL", "chip", "CHIP PROBE"),
     (12, "EUROPE · DEFENCE · PARIS", "Denmark joins France's nuclear pact",
      "Pact signed with Macron; no warheads hosted.",
      "3 Dec · Reuters", "CONFIRMED", "shield", "NUCLEAR PACT"),
     (13, "SPACE · SCIENCE", "Europa Clipper completes Earth flyby",
      "3,200 km off Africa at 20:14 UTC, Jupiter-bound.",
      "3 Dec · NASA", "OFFICIAL", "orbit", "20:14 UTC")],
]
cw5 = (W - 24 - 32) / 5
for r, row in enumerate(rows):
    for i, (n, k, hd, bd, src, st, kind, badge) in enumerate(row):
        card(12 + i * (cw5 + 8), 422 + r * 152, cw5, 146, n, k, hd, bd, src,
             st, kind, badge, head_size=14.5, body_size=11.5)


# briefs 14-64: (text, source, status)
briefs = [
    ("Serbia: arrests two Russians in $294m crypto case", "REUTERS", "CONFIRMED"),
    ("Global: WMO: El Niño strongest on record since 1950", "WMO", "OFFICIAL"),
    ("Markets: Bitcoin plunges 14% at worst, near $50,800", "BLOOMBERG", "CONFIRMED"),
    ("Seoul: Kim Keon Hee five-year jail term made final", "AP", "CONFIRMED"),
    ("DR Congo: rebels force 1,725 to flee to Burundi", "IRC", "OFFICIAL"),
    ("Brazil: Congress enacts sweeping security law", "WASH. POST", "CONFIRMED"),
    ("Australia: M5.3 quake shakes Mackay coast", "GEOSCI. AUST.", "OFFICIAL"),
    ("Venezuela: González flies home from exile", "REPORTS", "REPORTED"),
    ("Saudi base: Syria navy chief among 4 officers killed", "AP", "CONFIRMED"),
    ("Papua: mob violence kills at least 17 people", "REPORTS", "REPORTED"),
    ("Pakistan: roadside bomb kills four in northwest", "REPORTS", "REPORTED"),
    ("Washington: Trump clears Syria for US military aid", "GUARDIAN", "CONFIRMED"),
    ("Gaza force: 500 troops could deploy within 60 days", "AP", "CONFIRMED"),
    ("Israel: Eisenkot gains six lawmakers", "GUARDIAN", "CONFIRMED"),
    ("Lebanon: Hezbollah supporters clash in Beirut", "AP", "CONFIRMED"),
    ("Iran: mine alleged at Hormuz; US doubts claim", "CBS", "REPORTED"),
    ("Haiti: forces retake Carrefour power plant", "WASH. POST", "CONFIRMED"),
    ("EU–Meta: Commission faults Meta over AI scam ads", "EU COMM.", "OFFICIAL"),
    ("Markets: Nasdaq +0.3%, Dow −0.2% at close", "NASDAQ", "OFFICIAL"),
    ("Japan: yen breaches 161 per dollar; FX talks held", "TREASURY", "OFFICIAL"),
    ("Oil: Brent falls 2.5% to $92.94 on US supply", "RIGZONE", "CONFIRMED"),
    ("Chess: Game 8 drawn; Sindarov leads 5–3", "FIDE", "OFFICIAL"),
    ("Argentina: BHP, Lundin OK $8.7bn copper mine", "BHP", "OFFICIAL"),
    ("Malaysia: court acquits ex-PM Muhyiddin of sedition", "THE STAR", "CONFIRMED"),
    ("Sudan: 19m acutely hungry, UN warns", "UN", "OFFICIAL"),
    ("Yemen: drone kills four children in Lahij tent", "AL JAZEERA", "REPORTED"),
    ("Tatarstan: Ukraine drones hit Taneco refinery", "KYIV INDEP.", "REPORTED"),
    ("Russia: claims 918 Ukrainian drones downed", "CLAIM", "CLAIM"),
    ("Berlin: Germany summons Russian envoy", "REUTERS", "CONFIRMED"),
    ("Vatican: panel: many nuns, friars abused", "GUARDIAN", "CONFIRMED"),
    ("US policy: Trump signs permitting overhaul", "GUARDIAN", "CONFIRMED"),
    ("Paris: Le Pen vows to revoke Palestine move", "REPORTS", "REPORTED"),
    ("Lugano: OSCE ministers meet, split on Ukraine", "REUTERS", "CONFIRMED"),
    ("Belgrade: two Russians held in crypto-laundering raid", "REPORTS", "REPORTED"),
    ("Plesetsk: Soyuz lofts Russia's Rassvet satellites", "TASS", "OFFICIAL"),
    ("Jerusalem: Bennett MPs split to court Eisenkot", "AL JAZEERA", "CONFIRMED"),
    ("Tel Aviv: Flydubai flights to Israel resume", "REPORTS", "REPORTED"),
    ("Khartoum: Sudan hails UAE exit from the Quad", "ALLAFRICA", "CONFIRMED"),
    ("Pretoria: Ramaphosa: coalition fate up to DA", "NEWS24", "CONFIRMED"),
    ("Dhaka: Hasina to return; arrest warned", "TBS NEWS", "REPORTED"),
    ("Sylhet: mall fire kills one, injures about 15", "DAILY STAR", "REPORTED"),
    ("UNESCO: N. Korea taekwondo on heritage list", "AFP", "OFFICIAL"),
    ("Jakarta: Prabowo claims $200bn rare-earth find", "REPORTS", "CLAIM"),
    ("Sydney: record December heat passes 41°C", "REPORTS", "REPORTED"),
    ("Canberra: ASIO warns of copycat threat at Hanukkah", "ABC", "OFFICIAL"),
    ("Mexico: four mayors held in extortion sweep", "BLOOMBERG", "CONFIRMED"),
    ("Ottawa: Canada will miss 2030 climate target", "CBC", "OFFICIAL"),
    ("IUCN: Arabian oryx recover on Red List", "IUCN", "OFFICIAL"),
    ("Ohio: recount starts after 2,567 ballots missed", "AP", "OFFICIAL"),
    ("Bahamas: Tiger Woods back with a 77", "REUTERS", "CONFIRMED"),
    ("Lima: 7,000-year-old Chancay burials unearthed", "AFP", "CONFIRMED"),
]
assert len(briefs) == 51

by = 730
d.rectangle([12, by, W - 12, by + 22], fill=NAVY)
text(20, by + 11, "ALSO ON THURSDAY 3 DECEMBER", F(SANS_CB, 13),
     (255, 235, 190), "lm")
text(W - 20, by + 11, "51 MORE STORIES · EACH SOURCED · SQUARE = HOW SURE",
     F(SANS_CB, 13), (255, 235, 190), "rm")
colw3 = (W - 24 - 24) / 3
for idx, (txt, src, st) in enumerate(briefs):
    col, row = divmod(idx, 17)
    x = 12 + col * (colw3 + 12)
    y = by + 28 + row * 12.6
    text(x, y, str(14 + idx), F(SANS_CB, 11.5), RED)
    d.rectangle([x + 24, y + 2, x + 33, y + 11], fill=STATUS[st])
    text(x + 38, y, txt, F(SANS_C, 11.8), INK)
    text(x + colw3, y, src, F(SANS_C, 9.5), GREY, "ra")

# date check + legend
dy = 980
d.rounded_rectangle([12, dy - 8, W - 12, dy + 14], 6, outline=ORANGE, width=1)
text(20, dy - 4, "DATE CHECK · NOT 3 DEC:", F(SANS_CB, 11.5), ORANGE)
text(168, dy - 4,
     "29 Nov Spain vote · 30 Nov Duterte trial · 1 Dec Buffett dies, Mauritania boat, Estonia crossings shut · 2 Dec Kyiv 24 dead, MLB lockout",
     F(SANS_C, 11.5), INK)
text(20, dy + 9,
     "Excluded above. November 2.05°C is a monthly figure released 3 Dec. Every numbered story happened or first broke Thu 3 Dec 2026 (any time zone).",
     F(SANS_C, 11), GREY)

ly = 1010
x = 12
for name, desc in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "agency / data"),
                   ("REPORTED", "one outlet / tally"), ("CLAIM", "unverified")]:
    pw = d.textlength(name, font=F(SANS_CB, 10.5)) + 10
    d.rounded_rectangle([x, ly - 7, x + pw, ly + 7], 3, fill=STATUS[name])
    text(x + pw / 2, ly, name, F(SANS_CB, 10.5), (255, 255, 255), "mm")
    text(x + pw + 5, ly, desc, F(SANS_C, 11), GREY, "lm")
    x += pw + 5 + d.textlength(desc, font=F(SANS_C, 11)) + 26
text(W - 12, ly, "Scenes are drawings, not photographs.", F(SANS_C, 11), GREY, "rm")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
