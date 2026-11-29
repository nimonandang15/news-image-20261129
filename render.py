#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster, 1024x1024 PNG.

A broadsheet front page rendered with PIL and the DejaVu faces only.
No network and no fetched pictures: every panel, scene and letter is
drawn by this script, so two runs write byte-identical output.

Stories checked against reporting dated Sunday 29 November 2026
(Reuters, BBC, The Hindu, NYT, AP and wire roundups of the same day):
- LEAD (Taiwan): the opposition KMT won 11 of 22 mayor and county
  posts against 10 for the DPP and one independent; the nuclear
  referendum passed, 7,434,677 yes vs 4,557,768 no (62%), ending
  Taiwan's nuclear-free policy.
- LEAD (Spain): a snap general election on 29 November, polls open
  09:00-20:00 CET, 38.7 million eligible, 350 Congress seats at
  stake, 176 for a majority.
- LEAD (Kunar): an explosion at a mining-explosives depot beside a
  school in Asadabad, Kunar, Afghanistan, killed 10 and wounded 110,
  most of them children.
- Plus five number tiles, a 12-story grid and a sources footer, all
  from the same day's reporting.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 26
CW = W - 2 * MARGIN

PAPER = (247, 242, 230)
INK = (24, 22, 19)
SOFT = (99, 92, 82)
NAVY = (27, 41, 71)
RED = (186, 20, 44)
TEAL = (13, 98, 98)
OCHRE = (172, 104, 6)
SKY = (36, 106, 164)
CARD = (255, 255, 255)
HAIR = (203, 195, 179)
GOLD = (208, 158, 28)
NIGHT = (15, 23, 39)
DUST = (214, 196, 164)
SMOKE = (150, 142, 130)
GREEN = (34, 110, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load_font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = load_font("DejaVuSerif-Bold.ttf", 62)
F_DATE = load_font("DejaVuSans.ttf", 21)
F_KICKER = load_font("DejaVuSans-Bold.ttf", 17)
F_HEAD = load_font("DejaVuSans-Bold.ttf", 25)
F_BODY = load_font("DejaVuSans.ttf", 18)
F_TILE_NUM = load_font("DejaVuSans-Bold.ttf", 33)
F_TILE_LBL = load_font("DejaVuSans.ttf", 15)
F_GRID_HEAD = load_font("DejaVuSans-Bold.ttf", 19)
F_GRID_BODY = load_font("DejaVuSans.ttf", 16)
F_FOOT = load_font("DejaVuSans.ttf", 15)


def wrap(draw, text, font, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=font) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8,
                           fill=CARD, outline=HAIR, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=accent)


def draw_scene_taiwan(draw, x, y, w, h):
    """Ballot box with a ballot sliding in, red sun behind."""
    draw.rectangle([x, y, x + w, y + h], fill=(235, 228, 214))
    draw.ellipse([x + w - 78, y + 8, x + w - 8, y + 78], fill=RED)
    draw.rectangle([x + 28, y + h - 52, x + w - 28, y + h - 12],
                   fill=NAVY)
    draw.rectangle([x + 20, y + h - 64, x + w - 20, y + h - 52],
                   fill=(18, 30, 55))
    draw.rectangle([x + w // 2 - 6, y + h - 64, x + w // 2 + 6, y + h - 52],
                   fill=(18, 30, 55))
    # ballot paper sliding into the slot
    draw.polygon([(x + w // 2 - 26, y + 16), (x + w // 2 + 26, y + 16),
                  (x + w // 2 + 18, y + h - 58), (x + w // 2 - 18, y + h - 58)],
                 fill=CARD, outline=INK)
    draw.line([x + w // 2 - 16, y + 34, x + w // 2 + 16, y + 34],
              fill=SOFT, width=2)
    draw.line([x + w // 2 - 16, y + 46, x + w // 2 + 10, y + 46],
              fill=SOFT, width=2)
    # tick on the ballot
    draw.line([x + w // 2 - 12, y + 62, x + w // 2 - 4, y + 72],
              fill=GREEN, width=4)
    draw.line([x + w // 2 - 4, y + 72, x + w // 2 + 14, y + 50],
              fill=GREEN, width=4)


def draw_scene_spain(draw, x, y, w, h):
    """Polling station: red-yellow-red stripes and a ballot box."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 218))
    draw.rectangle([x, y, x + w, y + 16], fill=RED)
    draw.rectangle([x, y + 16, x + w, y + 33], fill=GOLD)
    draw.rectangle([x, y + 33, x + w, y + 50], fill=RED)
    # queue of voters: three simple figures standing on the box
    for i, cx in enumerate([x + 62, x + w // 2, x + w - 62]):
        draw.ellipse([cx - 10, y + 56, cx + 10, y + 76], fill=INK)
        draw.rectangle([cx - 11, y + 78, cx + 11, y + 88],
                       fill=[TEAL, OCHRE, SKY][i])
    # ballot box along the bottom
    draw.rectangle([x + 30, y + 90, x + w - 30, y + h - 2],
                   fill=NAVY)
    draw.rectangle([x + w // 2 - 22, y + 90, x + w // 2 + 22, y + 94],
                   fill=(18, 30, 55))


def draw_scene_kunar(draw, x, y, w, h):
    """School building under a plume of smoke, dusk sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
    # dusk sky band
    draw.rectangle([x, y, x + w, y + 62], fill=(196, 168, 140))
    # smoke plume
    for cx, cy, r in [(x + 52, y + 26, 22), (x + 78, y + 40, 28),
                      (x + 108, y + 30, 20), (x + 138, y + 48, 24)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)
    # school block
    draw.rectangle([x + 34, y + h - 66, x + w - 34, y + h - 12],
                   fill=(150, 122, 88))
    draw.rectangle([x + 26, y + h - 78, x + w - 26, y + h - 66],
                   fill=(120, 96, 68))
    for i in range(4):
        wx = x + 52 + i * 56
        draw.rectangle([wx, y + h - 52, wx + 30, y + h - 28],
                       fill=(250, 220, 130))
    draw.rectangle([x + w // 2 - 16, y + h - 52, x + w // 2 + 16, y + h - 12],
                   fill=(60, 44, 30))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 112], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 14), title, font=F_TITLE, fill=(247, 242, 230))
    sub = "SUNDAY, 29 NOVEMBER 2026  ·  15 STORIES  ·  AROUND THE WORLD"
    sw = d.textlength(sub, font=F_DATE)
    d.text(((W - sw) / 2, 82), sub, font=F_DATE, fill=GOLD)

    # ---- three leads ----
    leads = [
        ("TAIWAN VOTES", RED, draw_scene_taiwan,
         "KMT takes 11 of 22",
         "KMT wins 11 mayor and county posts to the DPP's 10; the "
         "nuclear vote passes, 62% yes."),
        ("SPAIN VOTES TODAY", OCHRE, draw_scene_spain,
         "Snap election, 350 seats",
         "Polls 09:00-20:00 CET, 38.7m eligible. 176 seats for a "
         "majority."),
        ("KUNAR SCHOOL BLAST", TEAL, draw_scene_kunar,
         "10 dead, 110 hurt",
         "Blast at a mining-explosives depot beside a school in "
         "Asadabad: 10 dead, 110 hurt, most of them children."),
    ]
    pw = (CW - 2 * 14) // 3
    py, ph = 126, 296
    for i, (kicker, accent, scene, head, body) in enumerate(leads):
        x = MARGIN + i * (pw + 14)
        draw_panel(d, x, py, pw, ph, accent)
        d.text((x + 14, py + 14), kicker, font=F_KICKER, fill=accent)
        scene(d, x + 14, py + 40, pw - 28, 100)
        hy = py + 150
        for line in wrap(d, head, F_HEAD, pw - 28):
            d.text((x + 14, hy), line, font=F_HEAD, fill=INK)
            hy += 30
        by = hy + 4
        for line in wrap(d, body, F_BODY, pw - 28):
            d.text((x + 14, by), line, font=F_BODY, fill=(58, 54, 48))
            by += 22

    # ---- five number tiles ----
    tiles = [
        ("5.0", "LA quake off Manhattan Beach"),
        ("62%", "Taiwan nuclear yes vote"),
        ("2-0", "Spain into Davis Cup final"),
        ("1,246", "drones Russia claims downed"),
        ("100th", "Macy's Thanksgiving parade"),
    ]
    tw_ = (CW - 4 * 10) // 5
    ty, th = 436, 84
    for i, (num, lbl) in enumerate(tiles):
        x = MARGIN + i * (tw_ + 10)
        d.rounded_rectangle([x, ty, x + tw_, ty + th], radius=8,
                            fill=CARD, outline=HAIR, width=1)
        nw = d.textlength(num, font=F_TILE_NUM)
        d.text((x + (tw_ - nw) / 2, ty + 8), num, font=F_TILE_NUM, fill=NAVY)
        for j, line in enumerate(wrap(d, lbl, F_TILE_LBL, tw_ - 16)):
            lw = d.textlength(line, font=F_TILE_LBL)
            d.text((x + (tw_ - lw) / 2, ty + 48 + j * 18), line,
                   font=F_TILE_LBL, fill=SOFT)

    # ---- 12-story grid ----
    stories = [
        ("HORMUZ", "Two more tankers explode after hitting mines near Khasab, Iran's IRGC Navy says."),
        ("GAZA", "Funerals in Gaza City for two MSF watchmen killed outside a clinic; 17 MSF staff dead."),
        ("UKRAINE", "Zelensky: the sea-drone strike that sank the corvette Merkury was Kyiv's, uncoordinated."),
        ("US AIR FORCE CLOUD", "Hackers breach Cloud One, the USAF flagship cloud run by Microsoft, Amazon, Oracle, Alphabet."),
        ("ISRAEL", "Netanyahu open to Eisenkot serving first as PM in a unity rotation; talks stall."),
        ("MYANMAR", "Three days of airstrikes kill about 60, including 21 at a wedding in Moe Bye."),
        ("COSTA RICA", "Bars UN rapporteur Francesca Albanese, held two nights at San Jose airport."),
        ("ARGENTINA", "Loses tribunal bid to halt the Sea Lion oil project off the Falkland Islands."),
        ("BRITAIN", "Pensions Dept confirms a deliberate cyberattack caused an outage; payments continue."),
        ("YEMEN", "Gulf of Aden ship hijack ends with the crew safe after the armed men leave."),
        ("CHESS", "Gukesh vs Sindarov, Game 4: a fourth straight draw leaves the scores level at 2-2."),
        ("CRICKET", "Rishabh Pant passes Stokes as the highest six-hitter in Test championship history."),
    ]
    gw = (CW - 14) // 2
    gh = 62
    gy0 = 534
    for i, (head, body) in enumerate(stories):
        col, row = i % 2, i // 2
        x = MARGIN + col * (gw + 14)
        y = gy0 + row * (gh + 8)
        d.rounded_rectangle([x, y, x + gw, y + gh], radius=6,
                            fill=CARD, outline=HAIR, width=1)
        d.text((x + 12, y + 7), head, font=F_GRID_HEAD, fill=RED)
        by = y + 30
        for line in wrap(d, body, F_GRID_BODY, gw - 24)[:2]:
            d.text((x + 12, by), line, font=F_GRID_BODY, fill=(58, 54, 48))
            by += 20

    # ---- footer ----
    fy = 534 + 6 * (gh + 8) + 10
    d.line([MARGIN, fy, MARGIN + CW, fy], fill=HAIR, width=2)
    foot = ("Sources: Reuters, BBC, The Hindu, NYT, AP, wire roundups — "
            "Sunday 29 November 2026. Drawn by an agent; facts as reported that day.")
    for j, line in enumerate(wrap(d, foot, F_FOOT, CW)):
        d.text((MARGIN, fy + 10 + j * 19), line, font=F_FOOT, fill=SOFT)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
