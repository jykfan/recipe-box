"""Every painting in the archive. Each function returns a Painting."""
import math
import numpy as np
from brush import Painting, smooth, ellipse

LEAF = ["#1f5a3c", "#3b8a47", "#7dba4b"]


def lemon_at(p, cx, cy, r, rot=0):
    a = math.radians(rot)
    def t(x, y):
        return (cx + r * (x * math.cos(a) - y * math.sin(a)), cy + r * (x * math.sin(a) + y * math.cos(a)))
    body = [(-1.32, 0), (-1.08, -.2), (-.75, -.62), (0, -.86), (.75, -.62), (1.1, -.2), (1.38, -.03),
            (1.1, .22), (.72, .64), (0, .86), (-.75, .62), (-1.08, .2)]
    p.shape(smooth([t(*q) for q in body]), ["#d9740c", "#f2a413", "#ffdf4a", "#fff6ad"], size=r * .5, contrast=1.15)
    for _ in range(26):
        x, y = p.r.uniform(-.8, .8), p.r.uniform(-.55, .55)
        p.stroke(*t(x, y), r * .06, r * .045, 0, "#e79a16", .55)
    p.stroke(*t(-.35, -.48), r * .55, r * .13, rot - 22, "#fffbe0", .9)


def lemons():
    p = Painting(1100, 900, 3)
    p.line([(120, 130), (330, 170), (560, 250), (800, 230)], 17, "#7a5a35")
    p.line([(560, 250), (720, 350), (800, 420)], 12, "#7a5a35")
    p.leaf(300, 165, -50, 230, 105, LEAF)
    p.leaf(760, 232, -30, 250, 105, LEAF)
    lemon_at(p, 390, 470, 215, 62)
    lemon_at(p, 760, 590, 195, 20)
    p.leaf(430, 215, 150, 270, 110, LEAF)
    p.leaf(560, 250, 60, 240, 100, ["#2f7a45", "#5fa748", "#a8cf5a"])
    p.leaf(620, 240, -75, 200, 90, ["#2f7a45", "#5fa748", "#a8cf5a"])
    return p


def tomato_at(p, cx, cy, r, ramp=("#a3152a", "#dc2f26", "#f4573a", "#ff9468")):
    out = [(-1, .05), (-.86, -.5), (-.45, -.76), (0, -.66), (.45, -.78), (.88, -.5), (1.02, .06),
           (.8, .6), (.35, .82), (-.35, .82), (-.82, .58)]
    p.shape(smooth([(cx + r * x, cy + r * y) for x, y in out]), ramp, size=r * .55)
    for k in (-.5, .48):
        p.line([(cx + r * k * .35, cy - r * .55), (cx + r * k * 1.1, cy - r * .1), (cx + r * k * .95, cy + r * .5)],
               r * .05, ramp[0], alpha=.4)
    p.stroke(cx - r * .5, cy - r * .32, r * .42, r * .13, -50, "#ffe3d0", .9)
    for a in (-165, -120, -62, -15, 35, 140):
        p.leaf(cx, cy - r * .62, a, r * .52, r * .16, LEAF, vein=None, bend=.18)
    p.line([(cx, cy - r * .6), (cx + r * .05, cy - r * .85), (cx + r * .18, cy - r * 1.02)], r * .1, "#3b7a3c")


def tomatoes():
    p = Painting(1200, 800, 4)
    tomato_at(p, 770, 400, 270, ("#c2410c", "#f07a1c", "#fba52c", "#ffd56b"))
    tomato_at(p, 370, 440, 300)
    tomato_at(p, 640, 620, 145, ("#a3152a", "#e2352b", "#f7633f", "#ffa27a"))
    return p


def artichoke():
    p = Painting(1000, 1200, 5)
    p.shape(smooth([(455, 850), (545, 850), (560, 1000), (575, 1150), (470, 1160), (462, 1000)]),
            ["#4b7a3f", "#7faa52", "#b6cf74"], flow=90, size=80)
    cx = 500
    p.shape(smooth([(500, 120), (740, 330), (810, 600), (690, 850), (500, 910), (310, 850), (190, 600), (260, 330)]),
            ["#2d5a45", "#4d8a55", "#8dba63"], size=90)
    for j, (n, rx, ln) in enumerate([(5, 130, 330), (6, 210, 330), (7, 270, 320), (7, 285, 300), (6, 240, 270), (5, 160, 220)]):
        by = 480 + j * 88
        order = sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2))
        for i in order:
            u = (i - (n - 1) / 2) / max((n - 1) / 2, 1)
            x = cx + u * rx
            w = 165
            tipx, tipy = x + u * 55, by - ln + abs(u) * 95
            pts = [(x - w * .4, by), (x - w * .55, by - ln * .42), (tipx - 26, tipy + 42), (tipx, tipy),
                   (tipx + 26, tipy + 42), (x + w * .55, by - ln * .42), (x + w * .4, by), (x, by + 34)]
            p.shape(smooth(pts), ["#2f6a50", "#5c9a58", "#93bf66", "#c4d987"], flow=90 + u * 14, size=70, light=(-.5, .75))
            p.stroke(tipx, tipy + 26, 62, 32, 90, "#8b4a94", .85)
            p.line([(x - w * .5, by - ln * .3), (tipx - 24, tipy + 46), (tipx, tipy)], 4, "#1f4f42", alpha=.65)
            p.line([(x + w * .5, by - ln * .3), (tipx + 24, tipy + 46), (tipx, tipy)], 4, "#1f4f42", alpha=.65)
    return p


def pom_seed(p, x, y, r, ang=0):
    p.shape(ellipse(x, y, r, r * .74, ang), ["#8f0f3a", "#d11f4b", "#f0486a"], size=r * 1.1, n=9, wobble=.4)
    p.stroke(x - r * .25, y - r * .25, r * .6, r * .26, ang - 20, "#ffc6cf", .9)


def pomegranate():
    p = Painting(1300, 1000, 6)
    # whole fruit behind
    p.shape(smooth([(430, 150), (640, 220), (720, 430), (650, 660), (430, 760), (210, 670), (120, 440), (210, 230)]),
            ["#8d1238", "#cf2747", "#ec5a55", "#ffa276"], size=120)
    for a, l in ((-130, 90), (-105, 118), (-80, 118), (-52, 92)):
        p.leaf(432, 190, a, l + 20, 48, ["#a01b3c", "#d9414b", "#f58a63"], vein=None)
    p.stroke(290, 330, 150, 42, -50, "#ffd9c2", .85)
    # half fruit
    cx, cy = 860, 610
    p.shape(ellipse(cx, cy, 345, 325, 10), ["#8d1238", "#c92444", "#ea5250"], size=100)
    p.shape(ellipse(cx, cy, 306, 286, 10), ["#f1c46b", "#fbe3a6", "#fff3cf"], size=80)
    for k in range(6):
        a0 = k * 60 + 12
        a = math.radians(a0 + 30)
        ccx, ccy = cx + 168 * math.cos(a), cy + 157 * math.sin(a)
        p.shape(ellipse(ccx, ccy, 118, 74, a0 + 120), ["#7c0c33", "#a81640"], size=50)
        pts = []
        for _ in range(500):
            u, v = p.r.uniform(-1, 1, 2)
            if u * u + v * v > 1:
                continue
            b = math.radians(a0 + 120)
            q = (ccx + 112 * u * math.cos(b) - 70 * v * math.sin(b), ccy + 112 * u * math.sin(b) + 70 * v * math.cos(b))
            if all(math.dist(q, z) > 37 for z in pts):
                pts.append(q)
        for q in pts:
            pom_seed(p, *q, 25, p.r.uniform(0, 180))
    for x, y in ((470, 890), (535, 930), (410, 945)):
        pom_seed(p, x, y, 32, p.r.uniform(-40, 40))
    return p


def figs():
    p = Painting(1100, 900, 7)
    p.shape(smooth([(330, 90), (375, 90), (420, 230), (590, 420), (610, 630), (470, 790), (270, 790), (130, 640), (150, 420), (290, 230)]),
            ["#2f1b52", "#57307a", "#86509a", "#b98bc0"], flow=lambda x, y: 90 + (x - 360) * .16, size=110)
    for x in (230, 300, 400, 480):
        p.line([(355 + (x - 355) * .3, 200), (x, 430), (355 + (x - 355) * .8, 730)], 5, "#d3b0d8", alpha=.45)
    p.stroke(350, 105, 90, 46, 90, "#8fae58")
    cx, cy = 770, 600
    p.shape(smooth([(cx - 30, cy - 330), (cx + 20, cy - 330), (cx + 70, cy - 200), (cx + 225, cy - 10), (cx + 195, cy + 185),
                    (cx, cy + 260), (cx - 195, cy + 185), (cx - 225, cy - 10), (cx - 70, cy - 200)]),
            ["#3b2160", "#6b3a86"], size=90)
    p.shape(smooth([(cx - 8, cy - 285), (cx + 45, cy - 180), (cx + 190, cy), (cx + 165, cy + 165), (cx, cy + 226),
                    (cx - 165, cy + 165), (cx - 190, cy), (cx - 55, cy - 180)]), ["#f3d9a4", "#fdf0cf"], size=70)
    p.shape(smooth([(cx, cy - 170), (cx + 145, cy + 5), (cx + 120, cy + 135), (cx, cy + 180), (cx - 120, cy + 135), (cx - 145, cy + 5)]),
            ["#a51f45", "#de4a5c", "#f58a77"], flow="radial", size=70)
    for _ in range(80):
        a, r = p.r.uniform(0, 6.28), p.r.uniform(.25, .92)
        x, y = cx + 122 * r * math.cos(a), cy + 20 + 128 * r * math.sin(a)
        p.stroke(x, y, 17, 9, math.degrees(a), "#ffe5a6", .95)
    p.shape(ellipse(cx, cy + 20, 26, 40), ["#7d1238", "#a51f45"], size=30)
    return p


def olive_branch():
    p = Painting(1500, 640, 8)
    path = smooth([(60, 420), (380, 330), (760, 330), (1130, 270), (1420, 170)], False)
    p.line([(60, 420), (380, 330), (760, 330), (1130, 270), (1420, 170)], 13, "#7a6440")
    for i, k in enumerate(range(5, len(path) - 3, 4)):
        x, y = path[k]
        s = -1 if i % 2 else 1
        p.leaf(x, y, s * p.r.uniform(38, 62) - 8, p.r.uniform(170, 225), 50,
               [["#2f5a46", "#5a8a5c", "#9dbb7e"], ["#6f8f5c", "#a3bb84", "#d5dfae"]][i % 2], vein="#e7edc2", bend=.08 * s)
    for x, y, r, c in ((330, 440, 52, 0), (560, 425, 56, 1), (820, 235, 50, 1), (900, 420, 55, 0), (1170, 375, 48, 1)):
        ramp = [["#3d5a26", "#7c9a35", "#b9c95c"], ["#2b1c45", "#533569", "#8a6a9c"]][c]
        p.shape(ellipse(x, y, r * .82, r * 1.1, 14), ramp, size=48)
        p.stroke(x - r * .3, y - r * .45, 34, 13, -60, "#fbf7dc", .85)
    p.leaf(1405, 178, -28, 90, 32, ["#6f8f5c", "#a3bb84", "#d5dfae"])
    return p


def carrots():
    p = Painting(1100, 1300, 9)
    for (x, y, a, l, w, ramp) in ((390, 520, 102, 640, 150, ["#c2410c", "#ee6c1a", "#ff9a3c", "#ffc878"]),
                                  (720, 540, 76, 600, 135, ["#7a1f5c", "#a93a78", "#cf6d9a", "#efa8bd"]),
                                  (555, 500, 90, 740, 165, ["#d97706", "#f59b1b", "#ffc13d", "#ffe08a"])):
        for d in np.linspace(-34, 34, 7):
            b = math.radians(-90 + d + (90 - a) * .4 * -1)
            L = p.r.uniform(300, 440)
            ex, ey = x + L * math.cos(b), y + L * math.sin(b)
            mx, my = (x + ex) / 2 + p.r.normal() * 14, (y + ey) / 2
            p.line([(x, y), (mx, my), (ex, ey)], 9, "#4f9a45")
            for t in np.linspace(.35, 1, 8):
                qx, qy = x + (ex - x) * t, y + (ey - y) * t
                for s in (-1, 1):
                    p.stroke(qx + s * 16, qy - 6, 52, 17, math.degrees(b) + s * 48,
                             ["#2f7a45", "#5fa748", "#8cc552"][p.r.integers(3)], .9)
        r = math.radians(a)
        u, v = np.array([math.cos(r), math.sin(r)]), np.array([-math.sin(r), math.cos(r)])
        o = np.array([x, y], float)
        pr = [(-.02, .3), (.04, .5), (.25, .47), (.5, .35), (.75, .2), (.92, .07)]
        pts = [o + u * l * t + v * w * k for t, k in pr] + [o + u * l] + [o + u * l * t - v * w * k for t, k in pr[::-1]]
        p.shape(smooth(pts), ramp, flow=a + 90, size=75, light=(-1, -.1))
        for t in (.1, .2, .34, .47, .62):
            s = 1 if p.r.random() > .5 else -1
            c = o + u * l * t + v * w * .2 * s
            p.line([c - v * 24, c + u * 5, c + v * 24], 5, ramp[0], alpha=.6)
    return p


def sardine():
    p = Painting(1400, 560, 10)
    p.shape(smooth([(1090, 280), (1220, 190), (1340, 90), (1300, 280), (1345, 470), (1215, 370)]),
            ["#1f4f8f", "#4a86c4", "#93c4e0"], flow=0, size=80)
    p.shape(smooth([(620, 130), (700, 40), (830, 60), (820, 140)]), ["#1f4f8f", "#4a86c4"], flow=-60, size=60)
    p.shape(smooth([(560, 420), (640, 510), (720, 500), (700, 410)]), ["#3f7bb8", "#7eb3d8"], flow=60, size=50)
    body = smooth([(60, 290), (180, 190), (420, 120), (760, 130), (1040, 220), (1130, 275), (1040, 340), (760, 430), (420, 440), (180, 380)])
    p.shape(body, ["#f4f1df", "#d7e9ec", "#8fc3dd", "#3b7fc0", "#1d4e94"], flow=2, size=110, light=(0, -1), contrast=1.25)
    for j, y in enumerate((225, 275, 325, 372)):
        for x in np.arange(370 + (j % 2) * 28, 990 - abs(j - 1) * 50, 56):
            p.line([(x, y - 21), (x + 21, y), (x, y + 21)], 6, "#fdfbe9" if j < 2 else "#5f9fc8", alpha=.75)
    p.line([(310, 165), (345, 270), (310, 395)], 11, "#1d4e94")
    p.shape(ellipse(190, 265, 34, 34), ["#ffd93b", "#fff08a"], size=26)
    p.shape(ellipse(190, 265, 17, 17), ["#1b2559"], size=14)
    p.line([(75, 305), (125, 322), (165, 318)], 6, "#1d4e94")
    for x in (430, 540, 650, 760, 870):
        p.stroke(x, 178 + abs(x - 600) * .06, 44, 26, 0, "#1b2f6e", .85)
    return p


def radishes():
    p = Painting(1000, 1200, 11)
    for x, y, r, a in ((310, 700, 150, -14), (690, 710, 155, 12), (500, 800, 165, 0)):
        for d in (-26, 0, 24):
            p.leaf(x + d, y - r * .7, -90 + a + d, p.r.uniform(420, 520), 150, LEAF, vein="#e9b3c0")
    for x, y, r in ((310, 700, 150), (690, 710, 155), (500, 800, 165)):
        p.line([(x, y + r * .8), (x + 8, y + r * 1.4), (x - 16, y + r * 2.1)], 15, "#f6e3e6")
        p.shape(smooth([(x, y - r), (x + r * .8, y - r * .62), (x + r, y), (x + r * .62, y + r * .72), (x, y + r * 1.12),
                        (x - r * .62, y + r * .72), (x - r, y), (x - r * .8, y - r * .62)]),
                ["#fff3f0", "#f3a5b8", "#e23d74", "#f0588a"], size=80, light=(-.15, -1), contrast=1.3)
        p.stroke(x - r * .42, y - r * .4, 75, 24, -52, "#ffe6ee", .9)
    return p


def oil():
    p = Painting(700, 1300, 12)
    p.shape(smooth([(300, 60), (400, 60), (405, 160), (295, 160)]), ["#a9713d", "#d9a566"], flow=90, size=50)
    p.shape(smooth([(290, 150), (410, 150), (412, 360), (470, 470), (560, 560), (570, 800), (560, 1180), (500, 1225),
                    (200, 1225), (140, 1180), (130, 800), (140, 560), (230, 470), (288, 360)]),
            ["#5b7a1f", "#8ba62c", "#bccb45", "#e4e67c"], flow=90, size=130, light=(-1, -.15))
    p.shape(smooth([(165, 700), (350, 690), (535, 700), (530, 1000), (350, 1010), (168, 1000)]),
            ["#efe6cf", "#fffaf0"], flow=0, size=110)
    p.line([(230, 940), (330, 860), (450, 750)], 8, "#7a6440")
    for i, (x, y) in enumerate(((270, 905), (310, 875), (350, 842), (390, 806), (425, 775))):
        p.leaf(x, y, -100 if i % 2 else 10, 85, 27, ["#3f6d4a", "#6b9a5c"], vein=None)
    p.shape(ellipse(385, 885, 24, 31), ["#2b1c45", "#6a4a80"], size=24)
    p.stroke(205, 600, 170, 26, 100, "#fbf9d0", .85)
    return p


def eggplant():
    p = Painting(800, 1200, 13)
    p.shape(smooth([(400, 230), (520, 290), (600, 520), (690, 800), (620, 1060), (410, 1150), (200, 1060), (130, 800), (220, 520), (290, 290)]),
            ["#1f1240", "#42246e", "#6d3f98", "#a67cc4"], flow=lambda x, y: 90 + (400 - x) * -.08, size=140, light=(-.9, -.3))
    p.line([(285, 480), (228, 700), (215, 880)], 34, "#e3cdf0", alpha=.75)
    for a in (150, 118, 88, 60, 28):
        p.leaf(400, 235, a, 180, 82, LEAF, vein=None)
    p.line([(400, 250), (398, 150), (450, 60)], 42, "#3b8a47", taper=False)
    return p


def berry(p, x, y, r):
    p.shape(ellipse(x, y, r, r * .96), ["#1c2766", "#34489e", "#5f7ccb", "#a9bfe8"], size=r * .8, wobble=.6)
    for a in range(0, 360, 60):
        b = math.radians(a + 15)
        p.stroke(x + r * .1 + r * .26 * math.cos(b), y - r * .1 + r * .24 * math.sin(b), r * .3, r * .15, a + 15, "#141c4d", .9)


def banana(p, pts, w, ramp=("#d98b12", "#f6bd22", "#ffdc4a", "#fff09a")):
    c = smooth(pts, False)
    t = np.gradient(c, axis=0)
    nrm = np.stack([-t[:, 1], t[:, 0]], 1) / np.hypot(*t.T)[:, None]
    k = np.sin(np.linspace(.16, math.pi - .16, len(c))) ** .55 * w
    out = np.concatenate([c + nrm * k[:, None], (c - nrm * k[:, None])[::-1]])
    ang = np.degrees(np.arctan2(t[:, 1], t[:, 0]))
    p.shape(out, ramp, flow=lambda x, y: ang[np.argmin(np.hypot(c[:, 0] - x, c[:, 1] - y))], size=100, light=(-.1, -1))
    p.line((c + nrm * k[:, None] * .3)[4:-4:6], 6, "#c97b10", alpha=.65)
    p.stroke(*c[0], w * .9, w * .5, ang[0], "#6b4a22")
    p.stroke(*c[-1], w * .5, w * .4, ang[-1], "#4d3519")


def banana_blueberry_bread():
    p = Painting(1500, 1080, 20)
    banana(p, [(640, 330), (860, 130), (1130, 120), (1360, 260)], 82, ("#c97b10", "#efb11d", "#ffd23c", "#ffe884"))
    banana(p, [(610, 420), (860, 250), (1140, 260), (1400, 440)], 86)
    # board
    p.shape(smooth([(90, 810), (720, 770), (1390, 800), (1430, 900), (1380, 985), (720, 1010), (120, 985), (60, 900)]),
            ["#2c6cb0", "#4c93cf", "#8cc3e4"], flow=0, size=190)
    # loaf
    p.shape(smooth([(310, 480), (520, 360), (820, 350), (1090, 400), (1200, 520), (1190, 760), (1130, 860), (700, 880), (330, 870), (260, 700)]),
            ["#7c3f16", "#a85a20", "#d07f32", "#eda850"], flow="round", size=130)
    p.line([(560, 420), (760, 455), (980, 440), (1120, 480)], 24, "#f9d58a", alpha=.85)
    p.line([(560, 432), (760, 472), (980, 458), (1110, 495)], 7, "#8a4818", alpha=.7)
    for x, y in ((700, 395), (900, 400), (1040, 560), (850, 590), (1110, 690), (940, 760)):
        berry(p, x, y, 34)
        p.line([(x - 22, y + 36), (x + 4, y + 50), (x + 24, y + 38)], 9, "#6b3a7a", alpha=.6)
    # cut face
    face = smooth([(200, 560), (300, 450), (460, 420), (610, 460), (700, 570), (690, 760), (650, 880), (440, 900), (240, 880), (195, 740)])
    p.shape(face, ["#8a4818", "#b8692a"], size=80)
    p.shape((face - [448, 665]) * .91 + [448, 668], ["#eec071", "#f9dc9b", "#fff0c4"], flow=None, size=70)
    for _ in range(60):
        x, y = p.r.uniform(260, 640), p.r.uniform(490, 850)
        p.stroke(x, y, 20, 9, p.r.uniform(0, 180), "#dfa552", .7)
    for x, y in ((330, 570), (480, 530), (590, 620), (400, 700), (540, 770), (300, 790), (445, 835), (270, 670), (620, 730)):
        p.stroke(x + 3, y + 6, 92, 78, p.r.uniform(0, 90), "#8a5a94", .55)
        berry(p, x, y, 31)
    for x, y, r in ((1240, 870, 50), (1330, 905, 46), (1255, 945, 43), (110, 915, 42)):
        berry(p, x, y, r)
    p.leaf(1300, 850, -40, 120, 55, LEAF)
    return p


def potato_gratin():
    p = Painting(1500, 1080, 21)
    # handles + dish
    for x in (90, 1410):
        p.shape(ellipse(x, 560, 82, 92), ["#b3261e", "#df4a30", "#f5794f"], size=70)
        p.shape(ellipse(x, 560, 36, 44), ["#8c1a1a"], size=40)
    p.shape(smooth([(110, 540), (300, 250), (750, 170), (1200, 250), (1390, 540), (1260, 830), (1010, 960), (750, 985), (490, 960), (240, 830)]),
            ["#9c1c1c", "#cf3426", "#ee5a38", "#ff936a"], size=150, light=(-.3, -1))
    p.shape(ellipse(750, 530, 580, 316), ["#a3431a", "#c9681f"], size=110)
    p.shape(ellipse(750, 535, 556, 296), ["#e9a43a", "#f6cb6b", "#fde6a4"], size=100)
    # overlapping slices, back to front in rings
    for rx, ry, n, r in ((468, 232, 21, 104), (315, 150, 15, 100), (160, 70, 8, 95)):
        for i in range(n):
            a = 2 * math.pi * i / n - math.pi / 2
            x, y = 750 + rx * math.cos(a), 535 + ry * math.sin(a)
            tilt = math.degrees(a) + 90
            e = ellipse(x, y, r, r * .66, tilt * .3)
            p.shape(e, ["#a8551a", "#cf8428"], size=50, n=16)
            p.shape((e - [x, y]) * .9 + [x - 3, y - 4], ["#f0b84e", "#fbdc87", "#fff2c2"], size=52, light=(-.3, -1))
            for _ in range(p.r.integers(1, 4)):
                p.stroke(x + p.r.normal() * 40, y + p.r.normal() * 22, p.r.uniform(28, 62), p.r.uniform(12, 24),
                         p.r.uniform(-40, 40), ["#c56a1e", "#dd8d2c", "#9a4b18"][p.r.integers(3)], .75)
    p.shape(ellipse(750, 530, 88, 58, 8), ["#f0b84e", "#fbdc87", "#fff2c2"], size=50)
    for x, y in ((520, 430), (930, 610), (700, 690), (1080, 440), (400, 600), (840, 380)):
        for _ in range(4):
            p.stroke(x + p.r.normal() * 30, y + p.r.normal() * 20, 26, 12, p.r.uniform(0, 180), "#4c8a45", .95)
    # thyme sprig
    for path in ([(560, 640), (720, 560), (860, 470), (960, 400)], [(720, 560), (800, 580), (890, 570)]):
        p.line(path, 7, "#6b5a30")
        c = smooth(path, False)
        for k in range(4, len(c), 4):
            for s in (-55, 60):
                p.leaf(c[k][0], c[k][1], s - 30, 42, 20, ["#2f6a45", "#5c9a58", "#93bf66"], vein=None)
    return p


def sprout_at(p, x, y, r):
    p.shape(ellipse(x, y, r, r * .97), ["#4a8a3c", "#7fb54c", "#b9d96c", "#e0eda0"], size=r * .6)
    for k in (-.65, -.2, .3):
        p.line([(x + r * .05, y + r * .85), (x + r * k * 1.3, y + r * .1), (x + r * k * .7, y - r * .8)], r * .06, "#eef4bf", alpha=.85)
    p.line([(x - r * .9, y - r * .1), (x - r * .2, y - r * .35), (x + r * .55, y - r * .8)], r * .05, "#3b7a3c", alpha=.7)
    p.stroke(x + r * .04, y + r * .93, r * .5, r * .25, 0, "#f3efcf")


def brussels_sprout_pomegranate_salad():
    p = Painting(1500, 1100, 22)
    # bowl
    p.shape(smooth([(170, 470), (750, 520), (1330, 470), (1270, 720), (1090, 920), (900, 1010), (600, 1010), (410, 920), (230, 720)]),
            ["#164a96", "#2a6cc0", "#5b9cdc", "#a9d2ee"], flow=lambda x, y: (750 - x) * .05, size=170, light=(-.9, -.4))
    p.shape(ellipse(750, 470, 592, 245), ["#e9e2cc", "#fffdf2"], size=100)
    p.shape(ellipse(750, 480, 552, 214), ["#1d5a3a", "#2f7a45"], size=90)
    # painted pattern on the bowl
    for u in np.linspace(-.8, .8, 8):
        x, y = 750 + u * 560, 775 - abs(u) ** 2 * 75
        for a in range(0, 360, 60):
            b = math.radians(a)
            p.stroke(x + 23 * math.cos(b) * (1 - abs(u) * .3), y + 23 * math.sin(b), 32, 17, a, "#fff8dc", .95)
        p.stroke(x, y, 20, 18, 0, "#ffd02e")
    p.line([(262, 640), (480, 712), (750, 735), (1020, 712), (1238, 640)], 11, "#fff8dc", alpha=.9)
    # mound of shavings
    greens = ["#2f7a45", "#4f9a45", "#7fb54c", "#a8cf5a", "#cfe58c", "#ecf3c0"]
    spots = []
    for _ in range(1100):
        u, v = p.r.uniform(-1, 1, 2)
        if u * u + v * v > 1:
            continue
        spots.append((750 + 500 * u, 425 + 215 * v - 45 * (1 - u * u)))
    spots.sort(key=lambda q: q[1] + p.r.normal() * 25)
    for x, y in spots:
        a, L = p.r.uniform(0, 360), p.r.uniform(42, 92)
        b = math.radians(a)
        k = p.r.normal() * 28
        g = greens[p.r.integers(6)]
        path = [(x - L * math.cos(b), y - L * .6 * math.sin(b)), (x - k * math.sin(b), y + k * math.cos(b)), (x + L * math.cos(b), y + L * .6 * math.sin(b))]
        p.line([(q[0] + 3, q[1] + 6) for q in path], 14, "#1d5a3a", alpha=.35)
        p.line(path, p.r.uniform(9, 20), g)
    for _ in range(9):  # curls of cheese
        x, y = 750 + p.r.uniform(-330, 330), 400 + p.r.uniform(-120, 150)
        p.shape(ellipse(x, y, 54, 27, p.r.uniform(-50, 50)), ["#f3dfa0", "#fff6d6"], size=34)
    done = []
    for _ in range(400):
        u, v = p.r.uniform(-1, 1, 2)
        q = (750 + 450 * u, 415 + 185 * v - 45 * (1 - u * u))
        if u * u + v * v < 1 and all(math.dist(q, z) > 82 for z in done):
            done.append(q)
            pom_seed(p, *q, 23, p.r.uniform(0, 180))
    for x, y, r in ((190, 985, 88), (1340, 960, 98)):
        sprout_at(p, x, y, r)
    for x, y in ((335, 1035), (1190, 1040), (1130, 1070)):
        pom_seed(p, x, y, 28, 20)
    return p


def cranberry(p, x, y, r):
    p.shape(ellipse(x, y, r, r * .9, p.r.uniform(-30, 30)), ["#6d0a26", "#b3142f", "#e0333f", "#f56a5e"], size=r, n=12, wobble=.5)
    p.stroke(x - r * .3, y - r * .36, r * .62, r * .26, -30, "#ffd9d2", .92)


def cranberry_upside_down_cake():
    p = Painting(1500, 1100, 23)
    # cake stand
    p.shape(smooth([(640, 800), (860, 800), (835, 910), (960, 1010), (900, 1050), (600, 1050), (540, 1010), (665, 910)]),
            ["#1f6f6a", "#3fa196", "#86cfc0"], flow=90, size=90, light=(-1, -.2))
    p.shape(ellipse(750, 775, 640, 120), ["#1f6f6a", "#3fa196"], size=120, flow=0)
    p.shape(ellipse(750, 750, 640, 118), ["#4fb0a3", "#86cfc0", "#c4ebdd"], size=120, flow=0)
    for a in np.linspace(12, 168, 15):
        b = math.radians(a)
        p.stroke(750 + 606 * math.cos(b), 762 + 112 * math.sin(b), 38, 24, 0, "#fff8dc", .95)
    # cake: side, then the caramel and berries that were the bottom of the pan
    p.shape(smooth([(262, 420), (500, 470), (750, 485), (1000, 470), (1238, 420), (1225, 690), (1130, 770), (940, 815),
                    (750, 825), (560, 815), (370, 770), (275, 690)]),
            ["#c27a26", "#e5a640", "#f8cd74", "#fde6a8"], flow=lambda x, y: (750 - x) * .05, size=110, light=(-1, .1))
    for _ in range(90):
        x = p.r.uniform(300, 1200)
        p.stroke(x, p.r.uniform(590, 770) - abs(x - 750) * .1, 22, 10, p.r.uniform(-30, 30), "#c98a35", .55)
    for x, l in ((300, 120), (385, 190), (480, 130), (590, 215), (700, 150), (810, 195), (915, 125), (1020, 205), (1120, 140), (1200, 165)):
        y = 440 + 100 * math.sqrt(max(0, 1 - ((x - 750) / 495) ** 2))
        p.shape(smooth([(x - 52, y - 45), (x + 52, y - 45), (x + 25, y + l * .4), (x + 19, y + l * .85), (x, y + l),
                        (x - 19, y + l * .85), (x - 25, y + l * .4)]), ["#7d0f22", "#b0202c", "#d84a35"], flow=90, size=46)
        p.stroke(x - 8, y + l * .62, 46, 11, 90, "#ffb79a", .8)
    p.shape(ellipse(750, 405, 495, 172), ["#7d0f22", "#a81a2b", "#cf3d31"], size=100)
    spots = []
    for _ in range(6000):
        u, v = p.r.uniform(-1, 1, 2)
        q = (750 + 462 * u, 392 + 150 * v)
        if u * u + v * v < 1 and all(math.hypot(q[0] - z[0], (q[1] - z[1]) * 1.45) > 57 for z in spots):
            spots.append(q)
    for x, y in sorted(spots, key=lambda q: q[1]):
        cranberry(p, x, y, p.r.uniform(32, 38))
    # half an orange and a few berries on the table
    p.shape(ellipse(1255, 935, 138, 132), ["#d9650c", "#f58a1c", "#ffb03a"], size=60)
    p.shape(ellipse(1247, 930, 118, 113), ["#fff0c4", "#fffaf0"], size=50)
    for k in range(9):
        a = math.radians(k * 40 + 8)
        t = lambda r, d: (1247 + r * math.cos(a + d), 930 + r * .96 * math.sin(a + d))
        p.shape(smooth([t(18, 0), t(76, -.27), t(102, -.2), t(105, 0), t(102, .2), t(76, .27)]),
                ["#f07a14", "#ffa22e", "#ffc562"], flow="radial", size=34, wobble=.4)
    p.leaf(255, 985, -150, 150, 62, LEAF)
    p.leaf(290, 975, -65, 135, 56, LEAF)
    for x, y in ((235, 1000), (315, 1015), (400, 990), (1080, 1030)):
        cranberry(p, x, y, 40)
    return p


def recipe_box():
    p = Painting(1000, 1000, 24)
    # lid, standing open behind the cards
    p.shape([(165, 330), (835, 330), (862, 600), (138, 600)], ["#a93a63", "#cf5f86", "#e88aa8"], flow=0, size=110)
    # cards, back to front: left x, top y, tilt, tab x, tab colour
    for x, y, tilt, tab, c in ((215, 120, -4, .08, "#7fb54c"), (240, 165, 3, .68, "#5b9cdc"),
                               (195, 225, -2, .38, "#ee5a38"), (212, 300, 1, .06, "#b48acb")):
        r = math.radians(tilt)
        t = lambda u, v: (x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r))
        p.shape([t(-7, -7), t(577, -7), t(577, 400), t(-7, 400)], ["#8f9cc4"], flow=0, size=80, wobble=.6)
        a = 570 * tab
        p.shape([t(a, 6), t(a + 14, -48), t(a + 132, -48), t(a + 146, 6)], [c], flow=0, size=46, wobble=.6)
        p.shape([t(0, 0), t(570, 0), t(570, 400), t(0, 400)], ["#f3ead2", "#fffaf0", "#ffffff"], flow=0, size=100, wobble=.6)
        p.line([t(24, 56), t(546, 56)], 6, "#ee5a38", curve=False, taper=False)
        for k in range(1, 5):
            p.line([t(24, 56 + 44 * k), t(546, 56 + 44 * k)], 4, "#9dbce6", curve=False, taper=False)
        # a title in ink, and a line or two of handwriting
        for x0, x1, base, h in ((40, 280, 42, 15), (40, 360, 92, 9), (40, 300, 136, 9)):
            n = int((x1 - x0) / 9)
            p.line([t(x0 + 9 * i, base - (h if i % 2 else 0) * p.r.uniform(.5, 1.5)) for i in range(n)], 5, "#22307a")
    tomato_at(p, 690, 420, 62)
    # box front, with a worn top edge and a paper label
    p.shape([(118, 520), (882, 520), (862, 930), (138, 930)], ["#c2456f", "#ea7f9f", "#f7a5bb", "#ffd0db"], flow=0, size=170)
    p.line([(122, 530), (500, 524), (880, 530)], 22, "#ffdbe4", taper=False)
    p.line([(142, 915), (500, 921), (858, 915)], 16, "#a93a63", taper=False)
    p.shape(smooth([(315, 640), (500, 622), (685, 640), (704, 735), (685, 828), (500, 846), (315, 828), (296, 735)]),
            ["#efe0b8", "#fffaf0"], flow=0, size=90)
    lemon_at(p, 500, 742, 66, -12)
    p.leaf(440, 730, 200, 105, 46, LEAF)
    p.leaf(560, 725, -22, 105, 46, LEAF)
    for x, y in ((212, 640), (212, 820), (788, 640), (788, 820)):
        for a in range(0, 360, 60):
            b = math.radians(a)
            p.stroke(x + 24 * math.cos(b), y + 24 * math.sin(b), 35, 19, a, "#fffaf0", .95)
        p.stroke(x, y, 22, 20, 0, "#ffd02e")
    return p


def swatch(color, seed, w=520, h=300, n=5):
    """A few loose brush pulls, used behind letters and buttons."""
    p = Painting(w, h, seed)
    c = np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)], float)
    for i in range(n * 2):
        y = h * .2 + (h * .6) * (i % n) / (n - 1)
        p.stroke(w / 2 + p.r.normal() * w * .02, y, w * p.r.uniform(.8, .92), h * .3, p.r.normal() * 2 - 2,
                 np.clip(c + p.r.normal() * 7, 0, 255), .97)
    return p
