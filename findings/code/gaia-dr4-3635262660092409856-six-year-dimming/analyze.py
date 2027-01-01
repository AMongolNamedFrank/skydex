"""Gaia DR4 3635262660092409856: was the 2014-2016 dimming seen outside Gaia, and how long did it last?
Reads only the four CSV files next to this script. Python 3 with numpy and pandas."""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
C = 3635262660092409856
T_END = 57424.0  # MJD (2016 Feb 6): first Gaia transit at the later, constant level

# 1. Gaia DR4 epoch photometry: target against four neighbours of similar brightness
g = pd.read_csv(os.path.join(HERE, "gaia_dr4_epochs.csv"))
print("1. Gaia DR4 G band, early (before MJD %.0f) minus late median" % T_END)
for sid, s in g.groupby("source_id", sort=False):
    late = s[s.mjd > T_END]
    early = s[s.mjd <= T_END]
    d = early.g_mag - late.g_mag.median()
    print("  %d sep %4.1f' n_early %2d n_late %2d  median %+.3f  min %+.3f  max %+.3f  late scatter %.3f"
          % (sid, s.sep_arcmin.iloc[0], len(early), len(late), d.median(), d.min(), d.max(), late.g_mag.std()))
t = g[g.source_id == C]
late = t[t.mjd > T_END]
early = t[t.mjd <= T_END].copy()
early["dg"] = early.g_mag - late.g_mag.median()
early["night"] = early.mjd.round().astype(int)
print("  target, per date:")
for n, s in early.groupby("night"):
    print("    MJD %d  n %d  G fainter by %.2f to %.2f mag" % (n, len(s), s.dg.min(), s.dg.max()))
print("  target transits before MJD %.0f fainter than late median by > 0.05 mag: %d of %d"
      % (T_END, (early.dg > 0.05).sum(), len(early)))
for b in ("bp_mag", "rp_mag"):
    e = early[early.mjd > 56900][b].dropna()
    l = late[b].dropna()
    print("  %s early (after first date) minus late median: %+.3f (n %d)" % (b, e.median() - l.median(), len(e)))

# 2. NEOWISE single-exposure photometry, half-year visit medians: target against 12 neighbours
w = pd.read_csv(os.path.join(HERE, "neowise_visits.csv"))
rel = {}
for name, s in w.groupby("allwise"):
    late = s[s.mjd > 57500]
    rel[name] = s.assign(d1=s.w1 - late.w1.mean(), d2=s.w2 - late.w2.mean(),
                         a1=s.allwise_w1 - late.w1.mean(), a2=s.allwise_w2 - late.w2.mean())
r = pd.concat(rel.values())
tgt = r[r.target == 1].set_index("visit")
nb = r[r.target == 0]
ref = nb.groupby("visit")[["d1", "d2"]].mean()
sd = nb.groupby("visit")[["d1", "d2"]].std()
print("\n2. WISE, target minus mean of 12 neighbours, each star relative to its own mean after MJD 57500")
out = pd.DataFrame({"mjd": tgt.mjd, "W1": tgt.d1 - ref.d1, "W2": tgt.d2 - ref.d2, "nb_sd_W1": sd.d1})
print(out.round(3).to_string())
e = out[out.mjd < 57450]
l = out[out.mjd > 57500]
print("  W1 2014.0-2016.0: mean %+.3f (range %+.3f to %+.3f); after: mean %+.3f, scatter %.3f"
      % (e.W1.mean(), e.W1.min(), e.W1.max(), l.W1.mean(), l.W1.std()))
print("  W2 2014.0-2016.0: mean %+.3f; after: scatter %.3f" % (e.W2.mean(), l.W2.std()))
nbe = nb[nb.mjd < 57450].groupby("allwise").d1.mean()
print("  neighbours, own early minus late W1: mean %+.3f, sd %.3f, extremes %+.3f / %+.3f"
      % (nbe.mean(), nbe.std(), nbe.min(), nbe.max()))
a = r.groupby("allwise")[["a1", "a2", "target"]].first()
an = a[a.target == 0]
at = a[a.target == 1].iloc[0]
print("  AllWISE (2010) minus NEOWISE after MJD 57500: target W1 %+.3f W2 %+.3f; neighbours W1 %+.3f +- %.3f, W2 %+.3f +- %.3f"
      % (at.a1, at.a2, an.a1.mean(), an.a1.std(), an.a2.mean(), an.a2.std()))
print("  -> target fainter in 2010 by W1 %.3f (%.1f sd of neighbours)"
      % (at.a1 - an.a1.mean(), (at.a1 - an.a1.mean()) / an.a1.std()))

# 3. Pan-STARRS1 mean PSF magnitudes (2010-2014) against ZTF medians (2018-2025), same-colour controls
p = pd.read_csv(os.path.join(HERE, "ps1_ztf_controls.csv"))
print("\n3. Pan-STARRS1 minus ZTF (different filter systems: only the difference to the controls counts)")
for b in "gri":
    d = p["ps1_" + b] - pd.to_numeric(p["ztf_%s_median" % b], errors="coerce")
    ok = (p["ztf_%s_n" % b] > 15) & (p.target == 0)
    c = d[ok]
    tg = d[p.target == 1].iloc[0]
    print("  %s: controls n %d median %+.3f sd %.3f | target %+.3f | target fainter in PS1 era by %.3f mag (%.0f sd)"
          % (b, len(c), c.median(), c.std(), tg, tg - c.median(), (tg - c.median()) / c.std()))
print("  PS1 mean epoch of target: MJD %.0f, %d detections" % (p[p.target == 1].ps1_epoch_mean_mjd.iloc[0], p[p.target == 1].ps1_n_det.iloc[0]))

# 4. ZTF 2018-2025, target
z = pd.read_csv(os.path.join(HERE, "ztf_target.csv"))
print("\n4. ZTF target light curve")
for f, s in z.groupby("filtercode"):
    m = s.mag.median()
    print("  %s n %d  MJD %.0f-%.0f  robust scatter %.3f  points fainter than median by > 0.10 mag: %d"
          % (f, len(s), s.mjd.min(), s.mjd.max(), 1.4826 * (s.mag - m).abs().median(), ((s.mag - m) > 0.10).sum()))
