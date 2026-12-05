#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026, 31 stories, crimson-dark, map-bottom."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
BG = (26, 5, 9); PANEL = (43, 10, 16); PANEL2 = (56, 13, 20)
CREAM = (245, 233, 220); MUT = (214, 178, 168); ACC = (230, 57, 80)
GOLD = (232, 179, 75); LINE = (122, 32, 45); MAPBG = (18, 4, 7)
LAND = (150, 52, 62); LAND2 = (196, 92, 96)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try: return ImageFont.truetype(FD + name, size)
    except Exception: return ImageFont.load_default()
FB = lambda s: F("DejaVuSans-Bold.ttf", s)
FR = lambda s: F("DejaVuSans.ttf", s)
FS = lambda s: F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill, lh, maxlines=99):
    for ln in wrap(text, font, width)[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def pin(cx, cy, n, r=11):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=GOLD, outline=BG, width=2)
    t = str(n); f = FB(12 if n < 10 else 10)
    tw = d.textlength(t, font=f)
    d.text((cx-tw/2, cy-7), t, font=f, fill=(40, 8, 12))

# ---------- masthead ----------
d.rectangle([0, 0, W, 72], fill=(64, 8, 18))
d.rectangle([0, 72, W, 76], fill=ACC)
d.text((18, 8), "THE CRIMSON SIGNAL", font=FS(34), fill=CREAM)
d.text((20, 48), "Friday 4 December 2026  ·  31 stories  ·  every number sourced", font=FB(15), fill=GOLD)
d.text((760, 14), "WORLD", font=FB(26), fill=ACC)
d.text((760, 44), "EDITION", font=FB(15), fill=CREAM)
pin(985, 36, 13, 0) if False else None
d.ellipse([962, 12, 1006, 56], outline=GOLD, width=3)
d.text((976, 22), "31", font=FB(17), fill=GOLD)

# ---------- heroes ----------
heroes = [
 (1, "INDONESIA · PAPUA", "64", "dead in unrest toll",
  "Police said Friday: 62 dead in Papua + 2 in Kendari; 69 injured, 11,111 displaced. Wamena: 39 dead. Main unrest 1–2 Dec.",
  "Reuters · AP — OFFICIAL"),
 (7, "UNITED STATES · JOBS", "-6,000", "Nov payrolls",
  "Nonfarm payrolls fell 6,000 vs +90,000 expected. Jobless 4.1% → 4.0% as workforce shrank. Oct revised +144,000.",
  "Reuters · BLS — OFFICIAL"),
 (9, "MARKETS · CRYPTO", "$50k", "Bitcoin tests the level",
  "Tested $50,000 Friday, around $51,100 — lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m Thu. Snapshot only.",
  "CoinDesk · Reuters — TODAY"),
]
for i, (n, kick, big, head, body, src) in enumerate(heroes):
    x = 14; y = 86 + i * 166; w = 330; h = 162
    d.rounded_rectangle([x, y, x+w, y+h], 10, fill=PANEL2, outline=LINE, width=2)
    d.rectangle([x, y, x+w, y+6], fill=ACC)
    pin(x+22, y+30, n, 13)
    d.text((x+44, y+18), kick, font=FB(14), fill=GOLD)
    d.text((x+16, y+42), big, font=FB(46), fill=CREAM)
    bw = d.textlength(big, font=FB(46))
    para(x+24+bw, y+54, head, FB(17), w-bw-40, ACC, 20, 3)
    para(x+16, y+90, body, FR(13), w-32, CREAM, 15, 3)
    d.text((x+16, y+h-17), src, font=FB(11), fill=MUT)

# ---------- 10 scene cards ----------
scenes = [
 (2, "RUSSIA · NUCLEAR", "5 dead at Sarov centre",
  "Staff killed Thu night 3 Dec, disclosed Fri. Gunpowder self-detonated; radiation normal.",
  "Reuters · AP — OFFICIAL"),
 (3, "UKRAINE · WAR", "Explosives plant struck",
  "Kyiv says Sverdlov plant in Dzerzhinsk hit overnight into Fri; 2 industrial sites damaged.",
  "Reuters · Ukraine GS"),
 (4, "GAZA · AID", "Camps are 'disaster zones'",
  "Committee Fri: displaced sites are disaster zones; move higher. 22,500 tents hit (Thu).",
  "Anadolu · ANTARA"),
 (5, "IRAN · HORMUZ — CLAIM", "3 tankers hit mines?",
  "IRGC CLAIMS 3 tankers mined + burned overnight. No names; NOT independently verified.",
  "AP · Arab News — CLAIM"),
 (6, "RUSSIA · UK / FRANCE", "Transcript row deepens",
  "UK envoy Casey: transcript is fake. Paris summoned senior Russian. Alleged call 16 Oct.",
  "Reuters · AP"),
 (8, "INDIA · RATES", "RBI hikes to 6.00%",
  "Repo +50bp from 5.50%, MPC 5–1. Oct inflation 6.09%, above 6% cap. Calibrated tightening.",
  "RBI · Reuters — OFFICIAL"),
 (10, "TECH · OPENAI", "Revenue flat near $50bn",
  "WSJ: ~$50bn annualised to Nov, flat ~2 months, ~20% under Q4 target. Nvidia ~-4% early.",
  "WSJ · Investopedia"),
 (11, "SOUTH KOREA · COURTS", "Yoon term cut to 23 years",
  "Seoul court: Yoon 30 → 23 years, drone case. Kim Yong-hyun 23y, Yeo In-hyung 10y.",
  "Reuters · Yonhap"),
 (12, "NORTH KOREA · SUBMARINE", "8,700-ton sub nears finish",
  "S. Korean intel Fri: first nuclear sub exterior in final stage. Reactor? Date? Unclear.",
  "Reuters · Yonhap"),
 (13, "SAUDI ARABIA · HOUTHI", "Cruise missile intercepted",
  "Houthi cruise missile toward Riyadh downed Fri, 2nd night. Debris hurting 4 was Thu.",
  "Al Jazeera · Gulf News/SPA"),
]
for i, (n, kick, head, body, src) in enumerate(scenes):
    col, row = i % 2, i // 2
    x = 356 + col * 331; y = 86 + row * 98; w = 323; h = 92
    fill = (74, 16, 24) if n == 5 else PANEL
    d.rounded_rectangle([x, y, x+w, y+h], 8, fill=fill, outline=LINE, width=1)
    pin(x+17, y+18, n, 11)
    para(x+34, y+9, kick, FB(10), w-40, GOLD, 12, 2)
    para(x+10, y+32, head, FB(15), w-20, CREAM, 16, 1)
    para(x+10, y+52, body, FR(11), w-20, MUT, 13, 2)
    d.text((x+10, y+h-13), src, font=FB(8), fill=(190, 140, 130))

# ---------- ALSO strip: stories 14-31 ----------
also = [
 "14 OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
 "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
 "16 Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws jailed for life, Hong Kong — AP · BBC",
 "18 Ethiopia proclamation: amended constitution in force 8 Dec — Abay Times · EBC",
 "19 Paris 'shadow fleet' conference, ~40 countries, UK–France led — Reuters · Le Monde",
 "20 Estonia: would close Baltic Sea to Russia if EU/NATO attacked — RND · DW",
 "21 Kyiv day of mourning; power sometimes 700MW of 1,600MW needed — Reuters · SRN",
 "22 Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA · MEE",
 "23 Trump: Putin not expected at Florida G20 14–15 Dec — AP · NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters · AP",
 "25 Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters",
 "26 France to back EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters",
 "27 Six EU public banks plan ≥€500m defence infrastructure funds — Reuters · Euronext",
 "28 Tesla rolls assisted-driving upgrade to some China models Fri — Reuters · CarNewsChina",
 "29 Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
 "30 AirAsia carbon surcharge RM2–RM15 intl from 15 Jan — Reuters · AFP",
 "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — BusinessLine",
]
d.rounded_rectangle([8, 592, 1016, 772], 8, fill=(238, 220, 196))
d.text((14, 598), "ALSO TODAY — 18 MORE", font=FB(14), fill=(140, 10, 28))
d.line([190, 606, 1010, 606], fill=(140, 10, 28), width=2)
for i, t in enumerate(also):
    col, row = i % 3, i // 3
    x = 14 + col * 336; y = 618 + row * 25
    para(x, y, t, FR(11), 326, (52, 14, 18), 13, 2)

# ---------- DATE CHECK ----------
d.rounded_rectangle([14, 778, 1010, 812], 6, fill=(64, 8, 18), outline=GOLD, width=1)
d.text((22, 782), "DATE CHECK — NOT Friday news (3 Dec): González in Venezuela · Carney 2030 miss · Kyiv mall strike 4 dead · Nepal 3,915 declared dead", font=FB(11), fill=GOLD)
d.text((22, 797), "Also 3 Dec: one-tanker Hormuz claim · Riyadh debris hurt 4 · 22,500 Gaza tents · UBS 3,302 billionaires · Europa Clipper flyby.", font=FR(11), fill=CREAM)

# ---------- world map, bottom, pins 1-13 ----------
MX, MY, MW, MH = 14, 818, 996, 170
d.rounded_rectangle([MX, MY, MX+MW, MY+MH], 8, fill=MAPBG, outline=LINE, width=2)
d.text((MX+12, MY+6), "WHERE IT HAPPENED — pins match the 13 lead stories", font=FB(12), fill=GOLD)
def proj(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + 26 + (78 - lat) / 138 * (MH - 34))
for lon in range(-150, 181, 30):
    x, _ = proj(lon, 0); d.line([x, MY+26, x, MY+MH-6], fill=(52, 14, 20))
for lat in range(-60, 76, 30):
    _, y = proj(0, lat); d.line([MX+6, y, MX+MW-6, y], fill=(52, 14, 20))
land = [
 [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,60),(-55,52),(-65,45),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,17),(-87,15),(-83,9),(-79,9),(-83,15),(-90,14),(-97,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-28),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-68,-50),(-68,-55),(-71,-54),(-73,-46),(-73,-37),(-70,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(11,34),(20,32),(30,31),(33,28),(35,24),(38,21),(40,15),(43,12),(48,11),(51,12),(48,5),(41,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(13,-12),(9,-1),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(140,72),(155,70),(170,67),(178,65),(162,60),(156,52),(142,50),(140,40),(129,38),(122,38),(120,32),(122,28),(114,22),(108,15),(105,9),(103,2),(100,6),(98,12),(94,17),(91,22),(88,22),(84,19),(80,13),(77,8),(73,16),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(42,15),(39,21),(35,28),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(8,44),(3,43),(-2,37),(-9,37),(-9,43)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(151,-20),(146,-19),(143,-15),(142,-11),(141,-13),(141,-17),(136,-15),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20),(113,-22)],
 [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(137,-7),(132,-4),(131,-1)],
 [(95,5),(100,0),(104,-3),(106,-6),(110,-7),(114,-8),(110,-8),(105,-7),(100,-2),(96,2),(95,5)],
 [(129,32),(133,34),(137,35),(140,36),(141,40),(142,44),(140,45),(139,40),(136,35),(131,33),(129,32)],
 [(-5,50),(-3,53),(-5,55),(-3,58),(-1,57),(0,53),(1,51),(-5,50)],
]
for poly in land:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND2)
pins = {1:(140,-4),2:(38,60),3:(52,52),4:(28,34),5:(60,23),6:(-4,53),
        7:(-98,39),8:(78,21),9:(-42,18),10:(-122,38),11:(122,33),
        12:(133,42),13:(44,20)}
for n, (lon, lat) in pins.items():
    x, y = proj(lon, lat); pin(x, y, n, 11)
d.text((MX+MW-300, MY+MH-20), "5 = CLAIM, unverified", font=FB(11), fill=ACC)

# ---------- ticker ----------
d.rectangle([0, 994, W, H], fill=(64, 8, 18))
d.text((14, 1001), "TICKER  Brent ~$93 · Gold ~$3,735/oz · STOXX 600 -0.25% to 654.91 · Sensex 83,796.94 · BTC ~$51,100 · RBI 6.00% · US payrolls -6,000", font=FB(13), fill=CREAM)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
