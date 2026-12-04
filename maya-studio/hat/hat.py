"""Hat monotile tiling by metatile substitution.
Python port of Craig S. Kaplan's hatviz (github.com/isohedral/hatviz, BSD-3,
geometry.js + hat.js constructPatch/constructMetatiles), main branch, fetched 2026-12-04.
Returns a list of (label, affine T) for every hat; label H1 = the reflected hat.
"""
import math

r3 = math.sqrt(3); hr3 = r3 / 2
ident = (1, 0, 0, 0, 1, 0)

def pt(x, y): return (x, y)
def hexPt(x, y): return (x + 0.5 * y, hr3 * y)
def inv(T):
    det = T[0]*T[4] - T[1]*T[3]
    return (T[4]/det, -T[1]/det, (T[1]*T[5]-T[2]*T[4])/det,
            -T[3]/det, T[0]/det, (T[2]*T[3]-T[0]*T[5])/det)
def mul(A, B):
    return (A[0]*B[0]+A[1]*B[3], A[0]*B[1]+A[1]*B[4], A[0]*B[2]+A[1]*B[5]+A[2],
            A[3]*B[0]+A[4]*B[3], A[3]*B[1]+A[4]*B[4], A[3]*B[2]+A[4]*B[5]+A[5])
def padd(p, q): return (p[0]+q[0], p[1]+q[1])
def psub(p, q): return (p[0]-q[0], p[1]-q[1])
def trot(a):
    c, s = math.cos(a), math.sin(a); return (c, -s, 0, s, c, 0)
def ttrans(x, y): return (1, 0, x, 0, 1, y)
def rotAbout(p, a): return mul(ttrans(*p), mul(trot(a), ttrans(-p[0], -p[1])))
def transPt(M, P): return (M[0]*P[0]+M[1]*P[1]+M[2], M[3]*P[0]+M[4]*P[1]+M[5])
def matchSeg(p, q): return (q[0]-p[0], p[1]-q[1], p[0], q[1]-p[1], q[0]-p[0], p[1])
def matchTwo(p1, q1, p2, q2): return mul(matchSeg(p2, q2), inv(matchSeg(p1, q1)))
def intersect(p1, q1, p2, q2):
    d = (q2[1]-p2[1])*(q1[0]-p1[0]) - (q2[0]-p2[0])*(q1[1]-p1[1])
    uA = ((q2[0]-p2[0])*(p1[1]-p2[1]) - (q2[1]-p2[1])*(p1[0]-p2[0])) / d
    return (p1[0]+uA*(q1[0]-p1[0]), p1[1]+uA*(q1[1]-p1[1]))

hat_outline = [hexPt(0,0), hexPt(-1,-1), hexPt(0,-2), hexPt(2,-2), hexPt(2,-1), hexPt(4,-2),
    hexPt(5,-1), hexPt(4,0), hexPt(3,0), hexPt(2,2), hexPt(0,3), hexPt(0,2), hexPt(-1,2)]

class Hat:
    def __init__(self, label): self.label = label
    def hats(self, T, out): out.append((self.label, T))

class Meta:
    def __init__(self, shape):
        self.shape = list(shape); self.children = []
    def add(self, T, g): self.children.append([T, g])
    def evalChild(self, n, i):
        T, g = self.children[n]; return transPt(T, g.shape[i])
    def recentre(self):
        cx = sum(p[0] for p in self.shape)/len(self.shape)
        cy = sum(p[1] for p in self.shape)/len(self.shape)
        self.shape = [padd(p, (-cx, -cy)) for p in self.shape]
        M = ttrans(-cx, -cy)
        for ch in self.children: ch[0] = mul(M, ch[0])
    def hats(self, T, out):
        for Tc, g in self.children: g.hats(mul(T, Tc), out)

H1h, Hh, Th, Ph, Fh = Hat('H1'), Hat('H'), Hat('T'), Hat('P'), Hat('F')

def initial():
    Ho = [(0,0),(4,0),(4.5,hr3),(2.5,5*hr3),(1.5,5*hr3),(-0.5,hr3)]
    H = Meta(Ho)
    H.add(matchTwo(hat_outline[5], hat_outline[7], Ho[5], Ho[0]), Hh)
    H.add(matchTwo(hat_outline[9], hat_outline[11], Ho[1], Ho[2]), Hh)
    H.add(matchTwo(hat_outline[5], hat_outline[7], Ho[3], Ho[4]), Hh)
    H.add(mul(ttrans(2.5, hr3), mul((-0.5,-hr3,0,hr3,-0.5,0), (0.5,0,0,0,-0.5,0))), H1h)
    T = Meta([(0,0),(3,0),(1.5,3*hr3)]); T.add((0.5,0,0.5,0,0.5,hr3), Th)
    P = Meta([(0,0),(4,0),(3,2*hr3),(-1,2*hr3)])
    P.add((0.5,0,1.5,0,0.5,hr3), Ph)
    P.add(mul(ttrans(0,2*hr3), mul((0.5,hr3,0,-hr3,0.5,0),(0.5,0,0,0,0.5,0))), Ph)
    F = Meta([(0,0),(3,0),(3.5,hr3),(3,2*hr3),(-1,2*hr3)])
    F.add((0.5,0,1.5,0,0.5,hr3), Fh)
    F.add(mul(ttrans(0,2*hr3), mul((0.5,hr3,0,-hr3,0.5,0),(0.5,0,0,0,0.5,0))), Fh)
    return [H, T, P, F]

RULES = [['H'],[0,0,'P',2],[1,0,'H',2],[2,0,'P',2],[3,0,'H',2],[4,4,'P',2],[0,4,'F',3],
    [2,4,'F',3],[4,1,3,2,'F',0],[8,3,'H',0],[9,2,'P',0],[10,2,'H',0],[11,4,'P',2],[12,0,'H',2],
    [13,0,'F',3],[14,2,'F',1],[15,3,'H',4],[8,2,'F',1],[17,3,'H',0],[18,2,'P',0],[19,2,'H',2],
    [20,4,'F',3],[20,0,'P',2],[22,0,'H',2],[23,4,'F',3],[23,0,'F',3],[16,0,'P',2],
    [9,4,0,2,'T',2],[4,0,'F',3]]

def patch(H, T, P, F):
    ret = Meta([]); sh = {'H': H, 'T': T, 'P': P, 'F': F}
    for r in RULES:
        if len(r) == 1: ret.add(ident, sh[r[0]])
        elif len(r) == 4:
            Tc, g = ret.children[r[0]]; poly = g.shape
            Pp = transPt(Tc, poly[(r[1]+1) % len(poly)]); Q = transPt(Tc, poly[r[1]])
            n = sh[r[2]].shape
            ret.add(matchTwo(n[r[3]], n[(r[3]+1) % len(n)], Pp, Q), sh[r[2]])
        else:
            TP, gP = ret.children[r[0]]; TQ, gQ = ret.children[r[2]]
            Pp = transPt(TQ, gQ.shape[r[3]]); Q = transPt(TP, gP.shape[r[1]])
            n = sh[r[4]].shape
            ret.add(matchTwo(n[r[5]], n[(r[5]+1) % len(n)], Pp, Q), sh[r[4]])
    return ret

def metatiles(p):
    bps1 = p.evalChild(8, 2); bps2 = p.evalChild(21, 2)
    rbps = transPt(rotAbout(bps1, -2*math.pi/3), bps2)
    p72 = p.evalChild(7, 2); p252 = p.evalChild(25, 2)
    llc = intersect(bps1, rbps, p.evalChild(6, 2), p72)
    w = psub(p.evalChild(6, 2), llc)
    Ho = [llc, bps1]
    w = transPt(trot(-math.pi/3), w); Ho.append(padd(Ho[1], w))
    Ho.append(p.evalChild(14, 2))
    w = transPt(trot(-math.pi/3), w); Ho.append(psub(Ho[3], w))
    Ho.append(p.evalChild(6, 2))
    nH = Meta(Ho)
    for c in [0,9,16,27,26,6,1,8,10,15]: nH.add(*p.children[c])
    nP = Meta([p72, padd(p72, psub(bps1, llc)), bps1, llc])
    for c in [7,2,3,4,28]: nP.add(*p.children[c])
    nF = Meta([bps2, p.evalChild(24, 2), p.evalChild(25, 0), p252, padd(p252, psub(llc, bps1))])
    for c in [21,20,22,23,24,25]: nF.add(*p.children[c])
    A = Ho[2]; B = padd(Ho[1], psub(Ho[4], Ho[5])); C = transPt(rotAbout(B, -math.pi/3), A)
    nT = Meta([B, C, A]); nT.add(*p.children[11])
    for m in (nH, nP, nF, nT): m.recentre()
    return [nH, nT, nP, nF]

def tiling(levels, which='H'):
    tiles = initial()
    for _ in range(levels - 1): tiles = metatiles(patch(*tiles))
    out = []; dict(zip('HTPF', tiles))[which].hats(ident, out)
    return out

if __name__ == '__main__':
    for L in range(1, 7):
        hs = tiling(L)
        n1 = sum(1 for l, _ in hs if l == 'H1')
        print(L, len(hs), n1, (len(hs)-n1)/n1)
    print('phi^4 =', ((1+5**.5)/2)**4)
