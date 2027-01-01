"""Measure the arcs in the public Euclid DR1 mosaics and draw the figure.

Needs numpy, scipy, astropy, matplotlib; downloads about 200 MB from the public AWS copy at IRSA; about 1 minute.
Usage: python3 arcs.py [figure.webp]   -> writes arcs.csv next to this file
"""
import csv, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
S3 = "https://nasa-irsa-euclid-dr1.s3.amazonaws.com/"
HALF = 100                                   # cutout half size in 0.1 arcsec pixels
LIST = list(csv.DictReader(open(os.path.join(HERE, "candidates.csv"))))
# starting points in arcsec (right, up) from the galaxy center; "knot" = compact spot, fixed 0.4 arcsec aperture
SEED = {
    "J012020.5-562815": [("upper arc", .5, 3.3), ("lower arc", .5, -2.)], "J043227.2-264803": [("arc", -1.6, -1.5)],
    "J233054.4-330600": [("NE knot", -1.2, 1.1), ("W knot", 1.3, .2), ("lower arc", .5, -2.)],
    "J032222.2-491829": [("arc", .5, -3.)], "J020301.1-572647": [("arc", -2.5, 0)], "J044605.8-402134": [("arc", 1.2, -1.3)],
    "J045206.7-352818": [("arc", -2.2, 1.6)], "J040556.8-300040": [("arc", -2.7, -1.3)],
    "J044519.6-290226": [("arc", 1.8, -2)], "J022503.3-590309": [("arc", 1, -2.3)]}


def get(url, first=None, last=None):
    q = urllib.request.Request(url, headers={"Range": f"bytes={first}-{last}"} if last else {})
    for k in range(3):
        try: return urllib.request.urlopen(q, timeout=90).read()
        except OSError:
            if k == 2: raise


def cutout(key, ra, dec):
    head = get(S3 + key, 0, 23039); h = fits.Header.fromstring(head.decode("latin1"))
    off = (head.find(b"END" + b" " * 77) // 2880 + 1) * 2880; n = h["NAXIS1"]
    x, y = (int(round(float(v))) for v in WCS(h).all_world2pix(ra, dec, 0))
    d = get(S3 + key, off + 4 * (y - HALF) * n, off + 4 * (y + HALF + 1) * n - 1)
    return np.frombuffer(d, ">f4").reshape(2 * HALF + 1, n)[:, x - HALF:x + HALF + 1].astype(float), h["MAGZERO"] if "MAGZERO" in h else None


def load(c):
    keys = re.findall(r"<Key>([^<]+)</Key>", get(S3 + f"?list-type=2&prefix=dr1/MER/{c['tile']}/&max-keys=1000").decode()); out = {}
    for b in ("VIS", "NIR-H"):
        for tag, pat in ((b, f"BGSUB-MOSAIC-{b}_TILE"), (b + "-RMS", f"EUC_MER_MOSAIC-{b}-RMS_TILE")):
            out[tag] = cutout(next(k for k in keys if pat in k), float(c["ra_deg"]), float(c["dec_deg"]))
    return out


def center(im):
    c=im.shape[0]//2;s=ndi.gaussian_filter(im,1.5);w=s[c-10:c+11,c-10:c+11];j,i=np.unravel_index(w.argmax(),w.shape);cy,cx=c-10+j,c-10+i
    for _ in range(5):
        y,x=np.mgrid[:im.shape[0],:im.shape[1]];m=np.hypot(y-cy,x-cx)<4;v=(im-np.percentile(im[m],5)).clip(0)*m;cy,cx=(v*y).sum()/v.sum(),(v*x).sum()/v.sum()
    return cy,cx
def ellipse_model(im,bad=None):
    """Galaxy light: isophotes from iterated moments, clipped median per elliptical annulus (no harmonics)"""
    n=im.shape[0];cy,cx=center(im);y,x=np.mgrid[:n,:n];dy,dx=y-cy,x-cx;edges=np.r_[0,1.5,2.5,3.5,np.exp(np.arange(np.log(4.5),np.log(120),.09))]
    sm=ndi.median_filter(im,5);Q=[];
    for a in edges[1:]:
        q,pa=.9,0.
        for _ in range(12):
            u=dx*np.cos(pa)+dy*np.sin(pa);v=-dx*np.sin(pa)+dy*np.cos(pa);R=np.hypot(u*np.sqrt(q),v/np.sqrt(q));m=(R>a*.85)&(R<a*1.15)
            if m.sum()<20:break
            t=np.arctan2(v/np.sqrt(q),u*np.sqrt(q));f=sm[m];k=np.abs(f-np.median(f))<3*1.5*np.median(abs(f-np.median(f)))+1e-9
            A=np.c_[np.ones(k.sum()),np.cos(2*t[m][k]),np.sin(2*t[m][k]),np.log(R[m][k]/a)];c=np.linalg.lstsq(A,f[k],rcond=None)[0]
            g=-c[3]
            if g<=0:break
            e1,e2=c[1]/g,c[2]/g;tot=.5*np.log(q);ex=-tot+0;qq=np.clip(q*np.exp(-2*np.clip(e1,-.2,.2)*.7),.3,1/.3);pa+=np.clip(e2/max(1/q-q,.15)*1.,-.3,.3)*.7;q=qq
            if q>1:q=1/q;pa+=np.pi/2
        Q.append((q,pa))
    Q=np.array(Q);q=ndi.median_filter(Q[:,0],5);p=ndi.median_filter(np.unwrap(2*Q[:,1]),5)/2
    lr=np.log(np.hypot(dx,dy).clip(.7));le=np.log(edges[1:]);qm=np.interp(lr,le,q);pm=np.interp(lr,le,p)
    u=dx*np.cos(pm)+dy*np.sin(pm);v=-dx*np.sin(pm)+dy*np.cos(pm);R=np.hypot(u*np.sqrt(qm),v/np.sqrt(qm));rc=[];mc=[];sc=[]
    for a,b in zip(edges,edges[1:]):
        m=(R>=a)&(R<b)
        if bad is not None:m&=~bad
        if m.sum()<6:continue
        f=im[m]
        for _ in range(5):
            s=1.48*np.median(abs(f-np.median(f)))+1e-9;f=f[abs(f-np.median(f))<2.5*s]
        rc.append(R[m].mean());mc.append(np.median(f));sc.append(s)
    lR=np.log(R.clip(.5));return np.interp(lR,np.log(rc),mc),np.interp(lR,np.log(rc),sc),cy,cx


def measure(c, im):
    (v, zv), (vr, _), (h, zh), (hr, _) = (im[k] for k in ("VIS", "VIS-RMS", "NIR-H", "NIR-H-RMS"))
    m, s, cy, cx = ellipse_model(v, v == 0); res = v - m; bad = (h == 0) | (hr > 5 * np.median(hr)); hm = ellipse_model(h, bad)[0]
    y, x = np.mgrid[:v.shape[0], :v.shape[1]]; X, Y = (x - cx) * .1, (y - cy) * .1; R = np.hypot(X, Y)
    sm = ndi.gaussian_filter(res, 1) / (s * .282); rows = []
    for label, sx, sy in SEED[c["name"]]:
        if "knot" in label:
            near = np.hypot(X - sx, Y - sy) < .5; j, i = np.unravel_index(np.where(near, sm, -99).argmax(), sm.shape)
            M = D = D2 = np.hypot(x - i, y - j) <= 4; arc = False
        else:
            lab, _ = ndi.label((sm > 2.5) & (R > 1) & (R < 4.6), np.ones((3, 3)))
            k = lab[np.unravel_index(np.where(lab > 0, np.hypot(X - sx, Y - sy), 99).argmin(), lab.shape)]
            M = lab == k; D = ndi.binary_dilation(M, iterations=3); D2 = ndi.binary_dilation(M, iterations=5); arc = True
        w = (res * M).clip(0); pa = np.arctan2(-X, Y); p0 = np.angle((w * np.exp(1j * pa)).sum())
        fv = res[D].sum(); ev = 1.5 * np.sqrt((np.maximum(vr, s)[D] ** 2).sum())      # 1.5: correlated pixels
        D2 = D2 & ~bad; fh = (h - hm)[D2].sum(); eh = 2 * np.sqrt((hr[D2] ** 2).sum()); fb = ndi.gaussian_filter(res, 1.8)[D2].sum()
        mag = lambda f, z: z - 2.5 * np.log10(f)
        rows.append(dict(name=c["name"], feature=label, radius_arcsec=f"{(w * R).sum() / w.sum():.1f}",
            position_angle_deg=f"{np.degrees(p0) % 360:.0f}",
            angle_covered_deg=f"{np.ptp(np.degrees(np.angle(np.exp(1j * (pa[M] - p0))))):.0f}" if arc else "",
            vis_mag_ab=f"{mag(fv, zv):.1f}", vis_snr=f"{fv / ev:.0f}", h_snr=f"{fh / eh:.1f}",
            vis_minus_h_feature=f"{mag(fb, zv) - mag(fh, zh):.1f}" if fh > 4 * eh and fv > 4 * ev else "",
            vis_minus_h_galaxy_there=f"{mag(m[D2].sum(), zv) - mag(hm[D2].sum(), zh):.1f}"))
    return rows, (v, res / s, int(round(cy)), int(round(cx)))


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex: data = list(ex.map(load, LIST))
    done = [measure(c, d) for c, d in zip(LIST, data)]; rows = [r for a, _ in done for r in a]
    with open(os.path.join(HERE, "arcs.csv"), "w") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    for r in rows: print(*r.values(), sep="  ")
    if len(sys.argv) > 1:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(4, 5, figsize=(12.5, 10.6)); H = 50; e = [-5.05, 5.05] * 2
        for k, (c, (_, (v, sn, cy, cx))) in enumerate(zip(LIST, done)):
            a, b = ax[2 * (k // 5), k % 5], ax[2 * (k // 5) + 1, k % 5]; sl = np.s_[cy - H:cy + H + 1, cx - H:cx + H + 1]
            a.imshow(np.arcsinh(v[sl] / np.median(v[sl])), origin="lower", cmap="gray", extent=e); a.set_title(c["name"], fontsize=11)
            b.imshow(ndi.gaussian_filter(sn, .8)[sl], origin="lower", cmap="gray", extent=e, vmin=-1.2, vmax=3.5)
            for q in (a, b): q.set_xticks([]); q.set_yticks([])
            b.plot([-4.5, -2.5], [-4.5, -4.5], color="w", lw=2); b.text(-3.5, -4.2, '2"', color="w", ha="center", fontsize=9)
        for r, t in enumerate(("as observed", "galaxy light removed") * 2): ax[r, 0].set_ylabel(t, fontsize=11)
        plt.tight_layout(pad=.5); fig.savefig(sys.argv[1], dpi=100, pil_kwargs=dict(quality=70))
