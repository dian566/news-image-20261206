#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page (1024x1024 PNG).

Fresh artwork for the make.fun news-image bounty: a newspaper front page
with one lead story and five smaller stories, every story real, sourced
and dated 6 December 2026. Drawn with Pillow only; no network, no fonts
beyond the system Liberation family.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 241, 222)
CARD = (255, 253, 244)
INK = (23, 21, 18)
MUTED = (90, 83, 68)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
SKY = (188, 216, 232)
SEA = (31, 78, 121)
SAND = (232, 217, 168)
OCHRE = (217, 179, 128)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill=INK, leading=None):
    """Draw lines top-left at (x, y); returns the y just below the block."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(d, x0, x1, y, width=1, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    """Strait of Hormuz: sky, sun, sea, jet, parachute, drone boat."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 78, y + 16, x + w - 22, y + 72], fill=(247, 214, 130))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for wy in (0.70, 0.80, 0.90):
        yy = y + int(h * wy)
        for wx in range(0, w - 34, 46):
            d.arc([x + wx, yy - 7, x + wx + 34, yy + 7], 180, 360,
                  fill=(255, 255, 255), width=2)
    # parachute top-left, drifting down
    cx, cy, r = x + 92, y + 52, 44
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(232, 90, 40))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360,
               outline=(179, 32, 44), width=2)
    for dx in (-34, -12, 12, 34):
        d.line([(cx + dx, cy + 2), (cx + dx // 3, cy + 62)], fill=(60, 60, 60),
               width=2)
    d.ellipse([cx - 9, cy + 58, cx + 9, cy + 74], fill=(60, 60, 60))
    # F-16 silhouette in side profile, nose to the right, above the sea
    jx, jy = x + w - 225, y + 88
    d.polygon([(jx, jy + 9), (jx + 128, jy), (jx + 154, jy + 8),
               (jx + 128, jy + 15), (jx + 30, jy + 18)], fill=(52, 58, 64))
    d.polygon([(jx + 56, jy + 15), (jx + 96, jy + 42), (jx + 70, jy + 42)],
              fill=(52, 58, 64))
    d.polygon([(jx + 112, jy + 1), (jx + 126, jy - 26), (jx + 134, jy)],
              fill=(52, 58, 64))
    d.polygon([(jx + 30, jy + 18), (jx + 46, jy + 34), (jx + 26, jy + 32)],
              fill=(52, 58, 64))
    # drone boat on the sea, bottom-right
    bx, by = x + w - 128, y + h - 52
    d.polygon([(bx, by), (bx + 96, by), (bx + 84, by + 18), (bx + 12, by + 18)],
              fill=(38, 38, 38))
    d.rectangle([bx + 40, by - 22, bx + 46, by], fill=(38, 38, 38))
    d.ellipse([bx + 38, by - 30, bx + 48, by - 20], fill=(232, 90, 40))
    d.line([(bx - 26, by + 24), (bx + 122, by + 24)], fill=(255, 255, 255),
           width=2)


def scene_gambia(d, x, y, w, h):
    """Gambia votes with marbles: sand, sun, steel drum, falling marble."""
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    d.ellipse([x + w - 58, y + 8, x + w - 18, y + 48], fill=(247, 214, 130))
    # big ballot drum: steel cylinder with candidate photo disc
    dx, dy, dw, dh = x + 30, y + 30, 150, 56
    d.rectangle([dx, dy + 12, dx + dw, dy + dh], fill=(120, 132, 140))
    d.ellipse([dx, dy, dx + dw, dy + 24], fill=(160, 172, 180))
    d.ellipse([dx + dw // 2 - 18, dy + 2, dx + dw // 2 + 18, dy + 22],
              fill=(31, 78, 121))
    d.rectangle([dx + 10, dy + dh - 4, dx + dw - 10, dy + dh + 2],
                fill=(90, 100, 108))
    # one glass marble dropping into the drum, dotted trail above it
    mx = dx + dw // 2
    for i, r in enumerate((3, 4, 5)):
        d.ellipse([mx - r, y + 2 + i * 12 - r, mx + r, y + 2 + i * 12 + r],
                  fill=(31, 78, 121))
    d.ellipse([mx - 9, dy - 8, mx + 9, dy + 10], fill=(31, 78, 121))
    d.ellipse([mx - 12, dy - 11, mx + 12, dy + 13],
              outline=(255, 255, 255), width=2)
    # second drum, smaller, and three voters queuing
    d.rectangle([x + 268, y + 44, x + 356, y + 84], fill=(150, 96, 64))
    d.ellipse([x + 268, y + 36, x + 356, y + 54], fill=(188, 132, 92))
    for i, fx in enumerate((388, 406, 424)):
        col = ((179, 32, 44), (31, 78, 121), (60, 120, 60))[i]
        d.ellipse([x + fx - 5, y + 50, x + fx + 5, y + 60], fill=(60, 60, 60))
        d.rectangle([x + fx - 5, y + 60, x + fx + 5, y + 84], fill=col)


def scene_rekodiq(d, x, y, w, h):
    """Reko Diq: desert mountains, mine headframe, harsh sun."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 170))
    d.ellipse([x + 18, y + 10, x + 58, y + 50], fill=(247, 214, 130))
    d.polygon([(x, y + h), (x + 150, y + 18), (x + 300, y + h)],
              fill=(198, 158, 104))
    d.polygon([(x + 220, y + h), (x + 350, y + 30), (x + w, y + h)],
              fill=(178, 138, 88))
    # mine headframe
    hx, hy = x + w - 96, y + 16
    d.polygon([(hx, hy + 66), (hx + 22, hy), (hx + 44, hy + 66)],
              outline=(40, 40, 40), width=4)
    d.line([(hx, hy + 66), (hx + 44, hy + 66)], fill=(40, 40, 40), width=4)
    d.ellipse([hx + 13, hy - 4, hx + 31, hy + 14], fill=(40, 40, 40))
    d.line([(hx + 22, hy + 8), (hx + 22, hy + 66)], fill=(40, 40, 40), width=3)
    # ore truck at the foot of the mountain
    tx, ty = x + 30, y + h - 26
    d.rectangle([tx, ty, tx + 64, ty + 16], fill=(90, 90, 90))
    d.rectangle([tx + 46, ty - 12, tx + 64, ty], fill=(90, 90, 90))
    d.ellipse([tx + 10, ty + 12, tx + 22, ty + 24], fill=(40, 40, 40))
    d.ellipse([tx + 44, ty + 12, tx + 56, ty + 24], fill=(40, 40, 40))


def scene_tunnel(d, x, y, w, h):
    """Jikeng tunnel fire: grey wall, black arch, flames, lorry."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 196, 190))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 120, 116))
    # tunnel mouth
    tx, ty, tw, th = x + 14, y + 8, 150, h - 16
    d.rectangle([tx, ty + th // 2, tx + tw, ty + th], fill=(20, 20, 20))
    d.pieslice([tx, ty, tx + tw, ty + th], 180, 360, fill=(20, 20, 20))
    # flames licking out of the arch
    for fx, fh, col in ((52, 34, (232, 90, 40)), (72, 46, (247, 178, 60)),
                        (96, 30, (232, 90, 40)), (116, 40, (247, 178, 60))):
        d.polygon([(x + fx, y + h - 10), (x + fx + 10, y + h - 10 - fh),
                   (x + fx + 20, y + h - 10)], fill=col)
    # lorry silhouette on the right
    lx, ly = x + w - 96, y + h - 30
    d.rectangle([lx, ly, lx + 66, ly + 18], fill=(60, 60, 60))
    d.rectangle([lx + 48, ly - 12, lx + 66, ly], fill=(60, 60, 60))
    d.ellipse([lx + 10, ly + 14, lx + 22, ly + 26], fill=(30, 30, 30))
    d.ellipse([lx + 44, ly + 14, lx + 56, ly + 26], fill=(30, 30, 30))


def scene_waltz(d, x, y, w, h):
    """White House podium: navy backdrop, flag, lectern, microphone."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 48, 84))
    # flag stripes suggestion, right side
    fx, fy = x + w - 92, y + 6
    for i in range(5):
        d.rectangle([fx, fy + i * 6, fx + 76, fy + i * 6 + 3],
                    fill=(179, 32, 44) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 30, fy + 15], fill=(28, 48, 84),
                outline=(255, 255, 255), width=1)
    # speaker silhouette behind the lectern
    px = x + 96
    d.ellipse([px + 30, y + 6, px + 56, y + 28], fill=(198, 164, 128))
    d.rectangle([px + 32, y + 24, px + 54, y + 32], fill=(40, 40, 40))
    # microphone on a thin stand
    d.line([(px + 43, y + 28), (px + 43, y + 18)], fill=(220, 220, 220),
           width=2)
    d.ellipse([px + 38, y + 12, px + 48, y + 22], fill=(220, 220, 220))
    # lectern
    py = y + 30
    d.polygon([(px, py), (px + 86, py), (px + 78, y + h - 6),
               (px + 8, y + h - 6)], fill=(96, 62, 36))


def scene_bolton(d, x, y, w, h):
    """Federal courthouse: pediment, columns, steps, scales of justice."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 208, 192))
    # courthouse block
    bx, by = x + 20, y + 12
    d.polygon([(bx, by + 12), (bx + 92, by - 8), (bx + 184, by + 12)],
              fill=(120, 116, 108))
    d.rectangle([bx + 8, by + 12, bx + 176, by + 16], fill=(90, 86, 80))
    for cx in (bx + 16, bx + 62, bx + 108, bx + 154):
        d.rectangle([cx, by + 16, cx + 12, by + 44], fill=(245, 242, 232))
    d.rectangle([bx, by + 44, bx + 184, y + h - 4], fill=(160, 156, 148))
    # scales of justice, right: pole, beam, two hanging pans
    sx, sy = x + w - 52, y + 12
    d.line([(sx, sy), (sx, sy + 36)], fill=(60, 60, 60), width=3)
    d.line([(sx - 18, sy + 6), (sx + 18, sy + 6)], fill=(60, 60, 60), width=3)
    for ex in (sx - 18, sx + 18):
        d.line([(ex, sy + 6), (ex, sy + 16)], fill=(60, 60, 60), width=2)
        d.pieslice([ex - 10, sy + 16, ex + 10, sy + 32], 0, 180,
                   fill=(179, 32, 44))
    d.ellipse([sx - 4, sy - 6, sx + 4, sy + 2], fill=(232, 180, 60))


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD STORY  ·  THE STRAIT OF HORMUZ",
    "headline": "F-16 DOWN NEAR HORMUZ — PILOT SAVED BY DRONE BOAT",
    "body": ("An F-16 went down near the Strait of Hormuz on a mission in the "
             "war with Iran. The pilot ejected and was pulled from the sea by "
             "an uncrewed drone boat — the second such rescue of the war. The "
             "Pentagon calls it a likely shoot-down."),
    "source": "CBS News · The Wall Street Journal · U.S. Central Command — 6 Dec 2026",
    "scene": scene_hormuz,
}

MIDDLE = [
    {
        "kicker": "AFRICA  ·  ELECTION",
        "headline": "GAMBIA VOTES AS BARROW SEEKS THIRD TERM",
        "body": ("1.1 million Gambians cast glass marbles into drums to pick a "
                 "president. Barrow is favoured for a third term; results are "
                 "due tonight."),
        "source": "Reuters · AP — 6 Dec 2026",
        "scene": scene_gambia,
    },
    {
        "kicker": "PAKISTAN  ·  SIEGE",
        "headline": "GUNMEN SEIZE HOSTAGES AT REKO DIQ MINE",
        "body": ("Militants stormed Barrick's copper-gold camp before dawn, "
                 "killing five and seizing about 30 workers, two of them "
                 "Australian. Troops freed 950 people."),
        "source": "AP · Reuters — 6 Dec 2026",
        "scene": scene_rekodiq,
    },
]

BOTTOM = [
    {
        "kicker": "CHINA  ·  DISASTER",
        "headline": "TUNNEL FIRE IN CHINA KILLS 26",
        "body": ("A lorry caught fire in the Jikeng tunnel in Fujian, trapping "
                 "vehicles in smoke. 22 died at the scene; four more in hospital."),
        "source": "CCTV · Xinhua — 6 Dec 2026",
        "scene": scene_tunnel,
    },
    {
        "kicker": "WASHINGTON",
        "headline": "TRUMP NAMES WALTZ PRESS SECRETARY",
        "body": ("UN ambassador Mike Waltz takes the podium on 1 January, months "
                 "after the Signal chat leak ended his security-adviser job."),
        "source": "CNN · USA Today — 6 Dec 2026",
        "scene": scene_waltz,
    },
    {
        "kicker": "WASHINGTON  ·  JUSTICE",
        "headline": "BOLTON GETS SIX MONTHS IN PRISON",
        "body": ("A judge gave the ex-security adviser six months in prison for "
                 "mishandling classified notes, plus a $2.25 million fine."),
        "source": "WSJ · CNN — 6 Dec 2026",
        "scene": scene_bolton,
    },
]


def card(d, x, y, w, h, story, ill_h, head_size, body_size, kicker_size=14):
    """One bordered story card: scene on top, kicker, headline, body, source."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=CARD)
    pad = 10
    ix, iy = x + pad, y + pad
    iw = w - 2 * pad
    story["scene"](d, ix, iy, iw, ill_h)
    d.rectangle([ix, iy, ix + iw, iy + ill_h], outline=INK, width=1)
    cy = iy + ill_h + 8
    d.text((ix, cy), story["kicker"], font=font(SANS_B, kicker_size), fill=RED)
    cy += kicker_size + 6
    head = font(SERIF_B, head_size)
    lines = wrap(story["headline"], head, iw)
    cy = text_block(d, ix, cy, lines, head, leading=head_size + 4)
    cy += 4
    body = font(SERIF, body_size)
    lines = wrap(story["body"], body, iw)
    cy = text_block(d, ix, cy, lines, body, leading=body_size + 4)
    d.text((ix, y + h - pad - 14), story["source"],
           font=font(SANS, 12), fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30
    right = W - mx

    # top strip
    f_top = font(SANS_B, 15)
    d.text((mx, 20), "ONE DAY  ·  SIX STORIES", font=f_top, fill=MUTED)
    tag = "WORLD NEWS"
    d.text((right - f_top.getlength(tag), 20), tag, font=f_top, fill=MUTED)

    # masthead
    f_mast = font(SERIF_B, 62)
    title = "THE SUNDAY GLOBE"
    d.text(((W - f_mast.getlength(title)) / 2, 40), title, font=f_mast,
           fill=INK)

    # red dateline band
    d.rectangle([mx, 118, right, 160], fill=RED)
    f_band = font(SANS_B, 27)
    band = "SUNDAY, 6 DECEMBER 2026"
    d.text(((W - f_band.getlength(band)) / 2, 126), band, font=f_band,
           fill=(255, 255, 255))

    # subtitle + rules
    f_sub = font(SERIF_I, 19)
    sub = "Six stories that shaped the day — every one sourced and dated."
    d.text(((W - f_sub.getlength(sub)) / 2, 170), sub, font=f_sub, fill=MUTED)
    hline(d, mx, right, 196, width=3)
    hline(d, mx, right, 201, width=1)

    # ---- lead story: text left, scene right
    ly = 212
    lx, lw = mx, 578
    ix, iw = 622, right - 622
    ih = 250
    d.text((lx, ly), LEAD["kicker"], font=font(SANS_B, 16), fill=RED)
    cy = ly + 26
    f_head = font(SERIF_B, 37)
    lines = wrap(LEAD["headline"], f_head, lw)
    cy = text_block(d, lx, cy, lines, f_head, leading=43)
    cy += 8
    f_body = font(SERIF, 19)
    lines = wrap(LEAD["body"], f_body, lw)
    cy = text_block(d, lx, cy, lines, f_body, leading=25)
    d.text((lx, ly + ih - 4), LEAD["source"], font=font(SANS, 14),
           fill=MUTED)
    LEAD["scene"](d, ix, ly, iw, ih)
    d.rectangle([ix, ly, ix + iw, ly + ih], outline=INK, width=2)
    hline(d, mx, right, ly + ih + 12, width=1)

    # ---- middle row: two cards
    my = ly + ih + 24
    mh = 262
    cw = (right - mx - 16) // 2
    card(d, mx, my, cw, mh, MIDDLE[0], ill_h=80, head_size=24,
         body_size=15)
    card(d, mx + cw + 16, my, cw, mh, MIDDLE[1], ill_h=80, head_size=24,
         body_size=15)

    # ---- bottom row: three cards
    by = my + mh + 12
    bh = 222
    bw = (right - mx - 24) // 3
    for i, story in enumerate(BOTTOM):
        card(d, mx + i * (bw + 12), by, bw, bh, story, ill_h=60,
             head_size=19, body_size=14, kicker_size=12)

    # footer: one line, centred
    f_foot = font(SANS, 13)
    foot = ("Sources: CBS News · The Wall Street Journal · Reuters · AP · CCTV · "
            "Xinhua · CNN · USA Today · WSJ — as reported by press time, "
            "Sunday 6 December 2026.")
    fy = by + bh + 10
    d.text(((W - f_foot.getlength(foot)) / 2, fy), foot, font=f_foot,
           fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} ({size} bytes, {W}x{H})")
    assert size <= 1048576, "over the 1 MiB gate"
    return OUT


if __name__ == "__main__":
    render()
