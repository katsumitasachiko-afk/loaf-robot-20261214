#!/usr/bin/env python3
"""Paint an original, deterministic flour-dusted baker using only the stdlib.

The board stays nearly level while one bread end folds past it: that separates
the robot's proud, successful lifting pose from the loaf's comic failure. A
quiet kitchen and dark face inset keep the upward gaze readable at small sizes.
Twofold sampling softens the silhouette while leaving ample runtime headroom.
"""

import math
import os
from pathlib import Path
import random
import struct
import zlib

S = 2
W = H = 1024
N = W * S
pixels = bytearray(N * N * 3)
rng = random.Random(117)


def blend(x, y, c, a=1.0):
    i = (y * N + x) * 3
    if a >= 1:
        pixels[i:i+3] = bytes(c)
    else:
        for k in range(3):
            pixels[i+k] = int(pixels[i+k] * (1-a) + c[k] * a)


def polygon(points, top, bottom=None, alpha=1.0):
    """Scanline fill with a warm upper-left material light."""
    bottom = bottom or top
    pts = [(x*S, y*S) for x, y in points]
    ymin = max(0, int(min(y for x, y in pts)))
    ymax = min(N-1, int(max(y for x, y in pts)))
    lo = min(x for x, y in pts)
    hi = max(x for x, y in pts)
    for y in range(ymin, ymax+1):
        yy = y + .5
        hits = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]+pts[:1]):
            if min(y1, y2) <= yy < max(y1, y2):
                hits.append(x1 + (yy-y1)*(x2-x1)/(y2-y1))
        hits.sort()
        t = (y-ymin)/max(1, ymax-ymin)
        base = [top[k]*(1-t)+bottom[k]*t for k in range(3)]
        for left, right in zip(hits[::2], hits[1::2]):
            for x in range(max(0, math.ceil(left-.5)), min(N, math.ceil(right-.5))):
                light = 5 * math.sin(math.pi*(x-lo)/max(1, hi-lo))
                c = tuple(max(0, min(255, int(v+light))) for v in base)
                blend(x, y, c, alpha)


def path(commands, top, bottom=None, alpha=1):
    pts = []
    for cmd in commands:
        if len(cmd) == 2:
            pts.append(cmd)
        else:
            x0, y0 = pts[-1]
            x1, y1, x2, y2, x3, y3 = cmd
            for j in range(1, 25):
                t = j/24
                q = 1-t
                pts.append((q**3*x0+3*q*q*t*x1+3*q*t*t*x2+t**3*x3,
                            q**3*y0+3*q*q*t*y1+3*q*t*t*y2+t**3*y3))
    polygon(pts, top, bottom, alpha)


def ellipse(cx, cy, rx, ry, color, bottom=None, alpha=1):
    polygon([(cx+rx*math.cos(i*math.tau/100), cy+ry*math.sin(i*math.tau/100))
             for i in range(100)], color, bottom, alpha)


def roundrect(x, y, w, h, r, top, bottom=None):
    pts = []
    for cx, cy, start in [(x+w-r, y+r, -90), (x+w-r, y+h-r, 0),
                           (x+r, y+h-r, 90), (x+r, y+r, 180)]:
        pts += [(cx+r*math.cos(math.radians(start+j*90/16)),
                 cy+r*math.sin(math.radians(start+j*90/16))) for j in range(17)]
    polygon(pts, top, bottom)


def stroke(points, width, color, bottom=None):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        dx, dy = x2-x1, y2-y1
        d = math.hypot(dx, dy)
        nx, ny = -dy/d*width/2, dx/d*width/2
        polygon([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)], color, bottom)
    for x,y in points:
        ellipse(x,y,width/2,width/2,color,bottom)


def dust(cx, cy, rx, ry, count):
    for _ in range(count):
        a = rng.random()*math.tau
        d = math.sqrt(rng.random())
        x, y = cx+math.cos(a)*rx*d, cy+math.sin(a)*ry*d
        r = rng.uniform(.8, 3.4)
        ellipse(x,y,r,r*.55,(255,247,221),alpha=rng.uniform(.35,.9))


def render():
    # Quiet honey-coloured kitchen; low contrast keeps attention on the face.
    for y in range(N):
        row = bytearray()
        for x in range(N):
            glow = max(0, 1-math.hypot(x/N-.26, y/N-.24)/1.05)
            row.extend((int(173+64*glow), int(126+75*glow), int(89+66*glow)))
        pixels[y*N*3:(y+1)*N*3] = row
    roundrect(65,73,211,424,32,(158,113,79),(166,125,90))
    roundrect(80,85,181,389,24,(240,212,158),(219,183,124))
    roundrect(91,98,158,360,18,(250,227,180),(237,204,148))
    polygon([(158,98),(167,98),(167,458),(158,458)],(214,174,115))
    polygon([(91,265),(249,265),(249,274),(91,274)],(214,174,115))
    roundrect(755,177,225,17,7,(144,93,59),(120,77,53))
    roundrect(823,103,67,73,13,(204,173,127),(183,145,101))
    ellipse(856,105,32,7,(233,208,163))
    roundrect(902,126,44,49,10,(166,164,124),(130,132,100))
    polygon([(0,863),(1024,833),(1024,1024),(0,1024)],(179,111,64),(111,65,43))
    polygon([(0,863),(1024,833),(1024,846),(0,879)],(226,168,100),(180,111,66))
    for y in [914,990]:
        polygon([(0,y),(1024,y-23),(1024,y-20),(0,y+3)],(117,72,45),alpha=.35)
    for rx, ry, a in [(218,33,.10),(181,25,.15),(143,17,.20)]:
        ellipse(520,920,rx,ry,(62,40,32),alpha=a)

    # A soft flour puff behind the lifting arms, not across the eyes.
    for cx,cy,rx,ry in [(296,424,81,63),(249,378,53,47),(307,355,58,48),
                        (350,395,62,47),(245,455,39,36)]:
        ellipse(cx,cy,rx,ry,(255,242,207),alpha=.15)
    dust(278,401,105,104,40)

    # Planted little feet and copper joints.
    stroke([(444,835),(430,890)],37,(76,83,76),(45,57,55))
    stroke([(573,835),(594,889)],37,(76,83,76),(45,57,55))
    roundrect(376,876,107,51,23,(116,153,143),(50,86,83))
    roundrect(551,876,108,51,23,(116,153,143),(50,86,83))
    roundrect(384,879,79,10,5,(188,208,176))
    roundrect(562,879,76,10,5,(188,208,176))
    roundrect(392,661,235,193,60,(146,188,172),(64,113,105))
    # The arms taper toward small hands under the board.
    for pts in [[(407,719),(329,661),(300,493)],[(613,717),(705,640),(741,478)]]:
        stroke(pts,54,(52,77,73),(42,62,62))
        stroke(pts,40,(179,198,169),(92,138,124))
        ellipse(pts[1][0],pts[1][1],29,29,(163,108,62),(101,64,43))
        ellipse(pts[1][0]-4,pts[1][1]-5,16,16,(235,181,104),(153,101,57))
    # Cream apron with a flour-covered belly and one restrained pocket.
    path([(443,683),(466,699,554,699,578,680),(572,736,611,786,609,838),
          (559,865,458,869,412,837),(416,786,442,732,443,683)],(255,227,174),(208,166,113))
    stroke([(444,693),(428,733)],11,(241,207,153))
    stroke([(578,692),(592,732)],11,(241,207,153))
    path([(465,777),(500,788,542,788,568,775),(573,822,462,829,465,777)],(217,179,124),(235,206,159))
    dust(508,760,79,66,120)

    # Head: broad toy-like enamel housing, dark inset, warm edge light.
    ellipse(365,574,31,48,(126,84,50),(90,61,43))
    ellipse(669,574,31,48,(126,84,50),(90,61,43))
    ellipse(365,568,20,29,(215,163,94),(144,95,54))
    ellipse(669,568,20,29,(215,163,94),(144,95,54))
    roundrect(365,456,304,247,77,(220,225,186),(108,155,137))
    roundrect(376,463,279,223,68,(239,239,203),(139,179,156))
    roundrect(391,494,250,174,51,(49,78,76),(22,47,49))
    roundrect(401,503,230,152,44,(35,66,69),(42,73,72))
    # Huge gaze turned upward toward the overhang, one proud squint.
    ellipse(459,557,40,43,(91,160,151),(56,111,111))
    ellipse(462,549,31,34,(194,255,220),(91,220,207))
    ellipse(474,536,15,21,(35,74,76),(26,55,60))
    ellipse(479,530,6,7,(255,255,238))
    path([(548,552),(559,516,602,516,613,548),(595,566,566,567,548,552)],
         (192,255,220),(81,208,194))
    ellipse(589,540,11,12,(30,68,72))
    ellipse(592,534,4,4,(255,255,232))
    stroke([(427,510),(454,500),(478,504)],6,(186,213,179))
    stroke([(552,506),(576,498),(604,508)],6,(186,213,179))
    ellipse(430,603,20,10,(196,125,95),alpha=.65)
    ellipse(602,599,17,9,(196,125,95),alpha=.6)
    path([(492,603),(505,610,532,608,544,598),(548,643,502,650,492,603)],(12,33,36))
    path([(507,631),(519,620,532,623,535,632),(528,640,516,641,507,631)],(228,151,121))
    path([(496,605),(509,610,527,608,539,603),(536,613,504,617,496,605)],(255,247,213))
    # Flour rests in irregular patches rather than looking like a white hat.
    path([(392,485),(410,458,437,461,454,469),(471,450,497,457,510,465),
          (532,454,553,464,565,476),(539,486,523,478,506,485),
          (478,475,458,491,441,480),(420,490,405,478,392,485)],(255,249,222),(230,228,194))
    dust(484,485,91,22,95)
    dust(402,571,9,48,24)
    dust(620,606,12,25,20)
    dust(397,709,26,18,30)
    dust(622,704,21,19,25)
    dust(303,543,20,43,35)

    # The board remains level enough to show pride; the loaf does the sagging.
    path([(228,421),(336,393,683,390,790,415),(808,423,805,442,786,449),
          (647,474,348,467,236,448),(218,442,214,428,228,421)],(188,118,61),(109,61,34))
    path([(228,420),(356,392,672,388,790,414),(692,442,360,448,228,420)],(243,190,117),(187,119,64))
    path([(252,427),(388,444,624,443,762,425),(635,452,383,456,252,427)],(239,175,99))
    # Hands wrap around the near board edge: both supports remain visible.
    for x,y in [(297,447),(742,449)]:
        roundrect(x-25,y-7,49,37,16,(199,216,180),(112,160,141))
        for dx in [-11,3,16]:
            roundrect(x+dx-5,y-16,11,29,5,(227,231,194),(144,184,158))
        dust(x,y,20,11,15)

    # An oversized asymmetric sourdough: high left shoulder, right end folds down.
    path([(264,397),(238,356,259,294,313,270),(338,209,424,201,485,225),
          (538,209,600,240,630,269),(681,279,707,320,734,345),
          (759,360,800,350,823,382),(850,415,853,466,829,490),
          (814,509,788,496,781,473),(774,451,771,434,748,430),
          (648,443,573,426,517,434),(432,448,307,444,264,397)],
         (129,66,30),(100,44,23))
    path([(271,378),(249,341,282,293,321,282),(348,229,424,219,484,243),
          (536,222,595,256,622,283),(676,296,695,332,727,359),
          (757,378,800,363,818,392),(835,417,839,457,822,476),
          (808,488,799,463,797,444),(791,421,775,414,750,412),
          (659,423,574,404,517,414),(426,430,313,420,271,378)],
         (239,174,78),(169,83,30))
    # Broad toasted shoulder highlights are kept inside the crust silhouette.
    path([(280,337),(304,274,390,239,454,250),(485,259,503,279,502,300),
          (410,276,325,305,280,337)],(255,207,119),(231,156,62),.75)
    path([(540,270),(592,264,646,304,663,333),(617,313,590,306,553,309),
          (536,299,529,282,540,270)],(253,196,100),(225,139,49),.65)
    # Scoring: pale torn interiors bordered by deep caramel crust.
    for cmds in [
        [(322,346),(317,307,347,269,375,257),(349,292,348,325,350,355),
         (340,364,328,361,322,346)],
        [(417,365),(396,325,421,279,450,260),(432,302,439,333,451,367),
         (444,382,425,380,417,365)],
        [(520,374),(492,343,508,302,530,284),(523,319,535,341,551,369),
         (548,385,530,389,520,374)],
        [(626,385),(594,364,590,331,602,315),(606,344,626,356,647,372),
         (651,386,636,394,626,385)]]:
        path(cmds,(104,49,24),(130,58,25))
    path([(332,345),(328,314,346,284,361,274),(346,308,347,333,343,350)],(255,228,156),(227,160,76))
    path([(429,365),(412,332,429,293,440,281),(429,316,443,344,441,367)],(255,229,161),(226,154,68))
    path([(532,374),(511,348,518,320,524,308),(523,335,539,351,541,372)],(255,223,148),(227,151,61))
    path([(636,380),(614,367,604,343,607,336),(614,354,632,366,640,373)],(255,222,143),(219,141,56))
    # Deterministic crust pores and flour grains, constrained to bread patches.
    for _ in range(210):
        x, y = rng.uniform(286,697), rng.uniform(322,399)
        if 316 < x < 356 or 412 < x < 454 or 515 < x < 553 or 621 < x < 650:
            continue
        r = rng.uniform(.6,2.1)
        ellipse(x,y,r,r*.7,(104,54,27),alpha=.32)
    dust(378,292,48,22,44)
    dust(570,296,32,15,24)
    dust(727,394,38,10,27)
    # A few suspended grains complete the single heave, without visual clutter.
    for x,y,r in [(232,293,3),(243,322,2),(219,367,4),(195,419,2),
                  (871,448,2),(858,488,3),(849,522,2),(277,241,2)]:
        ellipse(x,y,r,r,(255,244,211),alpha=.8)
    dust(350,902,36,9,22)


def write_png(destination):
    # Box-filter 2× sampling for smooth edges without external image libraries.
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        a = y*2*N*3
        b = a+N*3
        for x in range(W):
            i = x*6
            for k in range(3):
                raw.append((pixels[a+i+k]+pixels[a+i+3+k]+
                            pixels[b+i+k]+pixels[b+i+3+k]+2)//4)
    def chunk(tag,data):
        return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
    png += chunk(b'IDAT',zlib.compress(bytes(raw),9))
    png += chunk(b'IEND',b'')
    if len(png)>1048576:
        raise RuntimeError('Image exceeds the competition byte limit')
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_bytes(png)
    print(f'{destination}: {W}x{H} RGB PNG, {len(png)} bytes')


if __name__ == '__main__':
    render()
    write_png(Path(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'))/'entry.png')
