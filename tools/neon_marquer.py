#!/usr/bin/env python3
"""Marque les yeux (alpha 254) et les lumières néon (alpha 253) d'un sprite déjà pixelisé
(sortie de tools/pixeliser.py, alpha 0/255), pour les espèces « Futuriste » (métal + néon).

Pixel néon = couleur très saturée et claire dans une des teintes d'accent (--accents).
Yeux : imposés (--yeux x,y,r;…), aucun, ou auto = composante néon la plus en avant
(la plus à droite de côté ; --vue face : les --nb-yeux composantes les plus hautes et centrées).
Lumières, avec parcimonie : le jeu pose UNE lueur pâle au barycentre des pixels 253
(Sprite.lueur). Marquer tous les néons met donc une tache au milieu du corps. Par défaut
(--lumieres noyau) on ne marque que le « cœur » lumineux le plus compact et le plus clair
(réacteur, hublot, lampe), plafonné à --max px ; --lumieres x,y,r;… impose des disques
(seuls les pixels néon du disque sont marqués), --lumieres aucun n'en marque pas.

  python3 tools/neon_marquer.py in.png out.png [--accents cyan,magenta] [--yeux auto|aucun|x,y,r;…]
          [--vue cote|face] [--nb-yeux N] [--lumieres noyau|aucun|x,y,r;…] [--max 24]
          [--apercu masque.png]
"""
import argparse
import colorsys

from PIL import Image

TEINTES = {  # degrés (min, max)
    "cyan": (165, 205),
    "bleu": (205, 235),
    "magenta": (275, 335),
    "rose": (320, 350),
    "lime": (70, 130),
    "ambre": (22, 50),
    "rouge": (350, 370),
}


def disques(s):
    return [tuple(int(v) for v in d.split(",")) for d in s.split(";") if d.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--accents", default="cyan,magenta")
    ap.add_argument("--smin", type=float, default=0.5)
    ap.add_argument("--vmin", type=float, default=0.6)
    ap.add_argument("--yeux", default="auto")
    ap.add_argument("--vue", choices=["cote", "face"], default="cote")
    ap.add_argument("--nb-yeux", type=int, default=0)
    ap.add_argument("--lumieres", default="noyau")
    ap.add_argument("--max", type=int, default=24, help="pixels de lumière au plus (noyau)")
    ap.add_argument("--apercu")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGBA")
    w, h = im.size
    px = im.load()
    teintes = [TEINTES[t] for t in a.accents.split(",")]

    def hsv(p):
        r, g, b, _ = px[p]
        return colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)

    def est_neon(p):
        if px[p][3] == 0:
            return False
        hh, s, v = hsv(p)
        d = hh * 360
        return s >= a.smin and v >= a.vmin and any(
            lo <= d <= hi or lo <= d + 360 <= hi for lo, hi in teintes
        )

    neon = {(x, y) for y in range(h) for x in range(w) if est_neon((x, y))}

    def composantes(ens):
        vus, res = set(), []
        for p in ens:
            if p in vus:
                continue
            pile, comp = [p], []
            vus.add(p)
            while pile:
                q = pile.pop()
                comp.append(q)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = (q[0] + dx, q[1] + dy)
                    if n in ens and n not in vus:
                        vus.add(n)
                        pile.append(n)
            res.append(comp)
        return res

    def centre(c):
        return (sum(x for x, _ in c) / len(c), sum(y for _, y in c) / len(c))

    def dans(p, ds):
        return any((p[0] - x) ** 2 + (p[1] - y) ** 2 <= r * r for x, y, r in ds)

    # --- Yeux
    yeux = set()
    if a.yeux == "auto":
        nb = a.nb_yeux or (2 if a.vue == "face" else 1)
        cands = [c for c in composantes(neon) if 2 <= len(c) <= max(12, w * h // 120)]
        if a.vue == "cote":
            cands.sort(key=lambda c: -centre(c)[0])
        else:
            cands.sort(key=lambda c: centre(c)[1] + abs(centre(c)[0] - w / 2) * 0.3)
        for c in cands[:nb]:
            yeux |= set(c)
        # reflet blanc collé à l'œil
        for x, y in list(yeux):
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    q = (x + dx, y + dy)
                    if 0 <= q[0] < w and 0 <= q[1] < h and px[q][3] and min(px[q][:3]) > 200:
                        yeux.add(q)
    elif a.yeux != "aucun":
        ds = disques(a.yeux)
        disque = {(x, y) for y in range(h) for x in range(w) if px[x, y][3] and dans((x, y), ds)}
        # Seulement la lentille (néon) et son reflet blanc ; tout le disque s'il n'y en a pas.
        yeux = {p for p in disque if p in neon or min(px[p][:3]) > 200} or disque

    # --- Lumières
    reste = neon - yeux
    lum = set()
    if a.lumieres == "noyau":
        best, score_best = None, 0.0
        for c in composantes(reste):
            if len(c) < 3:
                continue
            xs, ys = [x for x, _ in c], [y for _, y in c]
            bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
            compact = len(c) / (bw * bh)  # un hublot plein vaut ~0,8, une ligne fine ~0,1
            if max(bw, bh) > 0.3 * max(w, h):
                compact *= 0.3  # longues lignes de jointure : pas un cœur
            clair = sum(hsv(p)[2] for p in c) / len(c)
            sc = compact * clair * min(len(c), a.max) ** 0.5
            if sc > score_best:
                best, score_best = c, sc
        if best:
            best.sort(key=lambda p: -hsv(p)[2])
            lum = set(best[: a.max])
    elif a.lumieres != "aucun":
        ds = disques(a.lumieres)
        lum = {p for p in reste if dans(p, ds)}

    for y in range(h):
        for x in range(w):
            r, g, b, al = px[x, y]
            if al == 0:
                continue
            px[x, y] = (r, g, b, 254 if (x, y) in yeux else 253 if (x, y) in lum else 255)
    im.save(a.dst)
    cy = centre(list(yeux)) if yeux else None
    cl = centre(list(lum)) if lum else None
    print(
        f"{a.dst} : {w}x{h}, yeux {len(yeux)} px"
        + (f" vers {cy[0]:.0f},{cy[1]:.0f}" if cy else "")
        + f", lumières {len(lum)} px"
        + (f" (lueur du jeu en {cl[0]:.0f},{cl[1]:.0f})" if cl else "")
        + f", néon total {len(neon)} px"
    )
    if a.apercu:
        k = 4
        fond = (14, 22, 36)
        m = Image.new("RGB", (w * 2 + 6, h), fond)
        mp = m.load()
        for y in range(h):
            for x in range(w):
                r, g, b, al = px[x, y]
                if al:
                    mp[x, y] = (r, g, b)
                    mp[w + 6 + x, y] = (
                        (0, 255, 0) if al == 254 else (255, 230, 0) if al == 253 else (r // 3, g // 3, b // 3)
                    )
        m.resize((m.width * k, m.height * k), Image.NEAREST).save(a.apercu)


if __name__ == "__main__":
    main()
