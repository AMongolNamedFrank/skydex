"""
Empirical-PSF 3D forward modeling of Himalia (Jupiter VI) in 2007 New Horizons LORRI frames.

Expects local NASA PDS3 calibrated FITS files (NH-J-LORRI-3-JUPITER-V3.0) and stacked
M7 empirical PSFs (empirical_psfs.npz from NH-X-LORRI-3-LAUNCH-V3.0) inside BUNDLE_DIR:
  BUNDLE_DIR/himalia_fits/*.fit
  BUNDLE_DIR/results/meta_himalia.csv
  BUNDLE_DIR/results/diag_12frames.csv
  BUNDLE_DIR/results/empirical_psfs.npz

Usage:
  BUNDLE_DIR=/path/to/backup_bundle python3 findings/code/himalia-nh-psf-diameter/analyze.py
"""
import os
import warnings
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.stats import sigma_clipped_stats
from scipy.signal import fftconvolve
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")

BUNDLE_DIR = os.environ.get("BUNDLE_DIR", "./backup_bundle")
FITS_DIR = os.path.join(BUNDLE_DIR, "himalia_fits")
RESULTS_DIR = os.path.join(BUNDLE_DIR, "results")
OUT_DIR = os.environ.get("OUT_DIR", "./out_himalia")
os.makedirs(OUT_DIR, exist_ok=True)


def vec_to_radec(v):
    u = v / np.linalg.norm(v)
    dec = np.degrees(np.arcsin(np.clip(u[2], -1.0, 1.0)))
    ra = np.degrees(np.arctan2(u[1], u[0])) % 360.0
    return ra, dec


def sun_dir_pixel(w, v_tgt, v_so, eps=1e-4):
    """Exact detector-plane unit vector pointing FROM target TOWARD the Sun."""
    u_t = v_tgt / np.linalg.norm(v_tgt)
    u_s = v_so / np.linalg.norm(v_so)
    u_perp = u_s - np.dot(u_s, u_t) * u_t
    n = np.linalg.norm(u_perp)
    if n < 1e-9:
        return np.array([1.0, 0.0])
    u_perp /= n
    ra0, dec0 = vec_to_radec(u_t)
    ra1, dec1 = vec_to_radec(u_t + eps * u_perp)
    x0, y0 = w.world_to_pixel_values(ra0, dec0)
    x1, y1 = w.world_to_pixel_values(ra1, dec1)
    d = np.array([float(x1 - x0), float(y1 - y0)])
    return d / np.linalg.norm(d)


def render_ellipsoid_hr(a_px, b_px, pa_deg, phase_deg, sun_xy,
                        law="lommel_seeliger", oversamp=9, grid_half_px=14):
    gh = grid_half_px * oversamp
    ax = np.arange(-gh, gh + 1, dtype=float) / oversamp
    yy, xx = np.meshgrid(ax, ax, indexing="ij")
    th = np.radians(pa_deg)
    ct, st = np.cos(th), np.sin(th)
    u = xx * ct + yy * st
    v = -xx * st + yy * ct
    ra = max(a_px / 2.0, 1e-3)
    rb = max(b_px / 2.0, 1e-3)
    rho2 = (u / ra) ** 2 + (v / rb) ** 2
    on_disk = rho2 <= 1.0
    img_hr = np.zeros_like(xx)
    if not np.any(on_disk):
        return img_hr

    uu, vv = u[on_disk], v[on_disk]
    zz = rb * np.sqrt(np.maximum(1.0 - rho2[on_disk], 0.0))
    gu, gv, gz = uu / (ra ** 2), vv / (rb ** 2), zz / (rb ** 2)
    gn = np.sqrt(gu ** 2 + gv ** 2 + gz ** 2)
    nu, nv, nz = gu / gn, gv / gn, gz / gn
    nx = nu * ct - nv * st
    ny = nu * st + nv * ct

    ph = np.radians(phase_deg)
    ux, uy = sun_xy / np.linalg.norm(sun_xy)
    sx, sy, sz = np.sin(ph) * ux, np.sin(ph) * uy, np.cos(ph)
    mu = nz
    mu0 = nx * sx + ny * sy + nz * sz
    lit = mu0 > 0.0
    if law == "lommel_seeliger":
        val = np.zeros_like(mu)
        val[lit] = mu0[lit] / (mu[lit] + mu0[lit])
    elif law == "lambert":
        val = np.maximum(mu0, 0.0)
    else:
        val = lit.astype(float)
    img_hr[on_disk] = val
    return img_hr


def bin_and_shift(conv_hr, dx, dy, out_half_px=10, oversamp=9, grid_half_px=14):
    ax_out = np.arange(-out_half_px, out_half_px + 1, dtype=float)
    yy_o, xx_o = np.meshgrid(ax_out, ax_out, indexing="ij")
    fx = (xx_o - dx + grid_half_px) * oversamp
    fy = (yy_o - dy + grid_half_px) * oversamp
    x0 = np.clip(np.floor(fx).astype(int), 0, conv_hr.shape[1] - 2)
    y0 = np.clip(np.floor(fy).astype(int), 0, conv_hr.shape[0] - 2)
    wx, wy = fx - x0, fy - y0
    return (
        (1 - wy) * (1 - wx) * conv_hr[y0, x0]
        + (1 - wy) * wx * conv_hr[y0, x0 + 1]
        + wy * (1 - wx) * conv_hr[y0 + 1, x0]
        + wy * wx * conv_hr[y0 + 1, x0 + 1]
    )


def fit_ell(patch, bg_std, gain_e, km_px, phase_deg, sun_xy, ker_hr,
            law="lommel_seeliger", r_mask=8.0, oversamp=9, x0_list=None):
    half = patch.shape[0] // 2
    yy, xx = np.mgrid[0:patch.shape[0], 0:patch.shape[1]] - half
    mask = np.hypot(xx, yy) <= r_mask
    zm = patch[mask]
    w = 1.0 / np.maximum(bg_std ** 2 + np.maximum(zm, 0.0) / gain_e, bg_std ** 2)
    grid_half = half + 4
    dof = max(mask.sum() - 7, 1)

    def eval_res(p):
        a_km, b_km, pa_deg, dx, dy = p
        if b_km > a_km:
            return np.full_like(zm, 1e3)
        disk_hr = render_ellipsoid_hr(
            a_km / km_px, b_km / km_px, pa_deg, phase_deg, sun_xy,
            law=law, oversamp=oversamp, grid_half_px=grid_half,
        )
        conv_hr = fftconvolve(disk_hr, ker_hr, mode="same")
        conv_hr /= max(conv_hr.max(), 1e-12)
        M = bin_and_shift(conv_hr, dx, dy, out_half_px=half, oversamp=oversamp, grid_half_px=grid_half)[mask]
        wM = w * M
        det = (wM * M).sum() * w.sum() - wM.sum() ** 2
        if det <= 1e-18:
            return np.full_like(zm, 1e3)
        A = (w.sum() * (wM * zm).sum() - wM.sum() * (w * zm).sum()) / det
        bg = ((wM * M).sum() * (w * zm).sum() - wM.sum() * (wM * zm).sum()) / det
        return np.sqrt(w) * (zm - (A * M + bg))

    best_coarse = None
    for a in [145, 160, 175, 190]:
        for b in [115, 128, 140]:
            if b > a:
                continue
            for pa in np.arange(0, 180, 15):
                cs = float(np.sum(eval_res([a, b, pa, 0.0, 0.0]) ** 2))
                if best_coarse is None or cs < best_coarse[0]:
                    best_coarse = (cs, [a, b, pa, 0.0, 0.0])

    seeds = [best_coarse[1]] + (list(x0_list) if x0_list else [])
    best_res = None
    for x0 in seeds:
        x0 = list(x0)
        x0[0] = np.clip(x0[0], 96, 234)
        x0[1] = np.clip(x0[1], 81, min(x0[0], 189))
        res = least_squares(
            eval_res, x0,
            bounds=([95, 80, x0[2] - 80, -2.0, -2.0], [235, 190, x0[2] + 80, 2.0, 2.0]),
            diff_step=[2e-2, 2e-2, 2e-2, 1e-2, 1e-2],
            ftol=1e-5, xtol=1e-5, max_nfev=150,
        )
        cost = float(np.sum(res.fun ** 2))
        if best_res is None or cost < best_res[0]:
            best_res = (cost, res)

    res = best_res[1]
    a, b, pa, dx, dy = res.x
    pa = pa % 180.0
    disk_hr = render_ellipsoid_hr(
        a / km_px, b / km_px, pa, phase_deg, sun_xy,
        law=law, oversamp=oversamp, grid_half_px=grid_half,
    )
    conv_hr = fftconvolve(disk_hr, ker_hr, mode="same")
    conv_hr /= max(conv_hr.max(), 1e-12)
    M_full = bin_and_shift(conv_hr, dx, dy, out_half_px=half, oversamp=oversamp, grid_half_px=grid_half)
    M = M_full[mask]
    wM = w * M
    det = (wM * M).sum() * w.sum() - wM.sum() ** 2
    A = (w.sum() * (wM * zm).sum() - wM.sum() * (w * zm).sum()) / det
    bg = ((wM * M).sum() * (w * zm).sum() - wM.sum() * (wM * zm).sum()) / det
    mod = A * M_full + bg
    resid = patch - mod
    rchi = float(np.sum(w * (resid[mask]) ** 2) / dof)
    flux_mod = float((mod - bg)[mask].sum())
    try:
        cov = np.linalg.inv(res.jac.T @ res.jac) * max(rchi, 1.0)
        ea, eb, epa = np.sqrt(np.maximum(np.diag(cov)[:3], 0.0))
    except np.linalg.LinAlgError:
        ea = eb = epa = np.nan
    return {
        "a": a, "b": b, "ea": ea, "eb": eb, "pa_det": pa, "epa": epa,
        "ab_geo": np.sqrt(a * b), "d_vol": (a * b * b) ** (1.0 / 3.0),
        "ratio": a / b, "dx": dx, "dy": dy, "rchi": rchi, "flux_mod": flux_mod,
    }


def circ_stats_180(ang_deg):
    a2 = np.radians(2.0 * np.asarray(ang_deg))
    mean = (0.5 * np.degrees(np.arctan2(np.mean(np.sin(a2)), np.mean(np.cos(a2))))) % 180.0
    diffs = ((np.asarray(ang_deg) - mean + 90.0) % 180.0) - 90.0
    return mean, float(np.std(diffs, ddof=1))


def main():
    meta = pd.read_csv(os.path.join(RESULTS_DIR, "meta_himalia.csv")).iloc[:12].reset_index(drop=True)
    diag = pd.read_csv(os.path.join(RESULTS_DIR, "diag_12frames.csv")).reset_index(drop=True)
    psfs = np.load(os.path.join(RESULTS_DIR, "empirical_psfs.npz"))
    emp_sep_hr = psfs["emp_m7_sep24_hr"]
    emp_aug_hr = psfs["emp_m7_aug31_hr"]

    frames = []
    for i in range(12):
        fp = os.path.join(FITS_DIR, meta.iloc[i]["LOCAL_FILE"])
        with fits.open(fp) as hdul:
            img = hdul[0].data.astype(float)
            h = hdul[0].header
        wc = WCS(h)
        det_cd = float(np.linalg.det(wc.wcs.cd))
        px_scale_rad = np.radians(np.sqrt(abs(det_cd)))
        gain_e = float(h.get("GAIN", 19.80))
        v_sc = np.array([h["SPCTSCX"], h["SPCTSCY"], h["SPCTSCZ"]], dtype=float)
        v_so = np.array([h["SPCTSOX"], h["SPCTSOY"], h["SPCTSOZ"]], dtype=float)
        dist_km = float(np.linalg.norm(v_sc))
        km_px = dist_km * px_scale_rad
        sun_xy = sun_dir_pixel(wc, -v_sc, v_so)
        pa_x = float(h["SPCPAXIN"])
        bg_med, _, bg_std = sigma_clipped_stats(img, sigma=3.0)
        cx_i, cy_i = int(round(diag.iloc[i]["X_OBS"])), int(round(diag.iloc[i]["Y_OBS"]))
        patch = img[cy_i - 10:cy_i + 11, cx_i - 10:cx_i + 11] - bg_med
        frames.append({
            "i": i, "pair": i // 2 + 1, "date_utc": meta.iloc[i]["DATE_UTC"],
            "dist_km": dist_km, "km_px": km_px, "gain_e": gain_e, "det_cd": det_cd,
            "pa_x": pa_x, "phase": float(diag.iloc[i]["PHASE"]),
            "sun_xy": sun_xy, "patch": patch, "bg_std": bg_std,
        })

    # Pass 1 + cross-seeded Pass 2 (prevents circular b~a traps)
    p1 = {fr["i"]: fit_ell(fr["patch"], fr["bg_std"], fr["gain_e"], fr["km_px"],
                           fr["phase"], fr["sun_xy"], emp_sep_hr) for fr in frames}
    final = {}
    for p in range(1, 7):
        ia, ib = 2 * (p - 1), 2 * (p - 1) + 1
        sa = [p1[ia]["a"], p1[ia]["b"], p1[ia]["pa_det"], 0.0, 0.0]
        sb = [p1[ib]["a"], p1[ib]["b"], p1[ib]["pa_det"], 0.0, 0.0]
        for idx, seeds in [(ia, [sb, [160, 128, 35, 0, 0]]), (ib, [sa, [160, 128, 35, 0, 0]])]:
            fr = frames[idx]
            fn = fit_ell(fr["patch"], fr["bg_std"], fr["gain_e"], fr["km_px"],
                         fr["phase"], fr["sun_xy"], emp_sep_hr, x0_list=seeds)
            final[idx] = fn if fn["rchi"] < p1[idx]["rchi"] else p1[idx]

    t0_mjd = Time(meta.iloc[0]["DATE_UTC"]).mjd
    rows = []
    for fr in frames:
        fe = final[fr["i"]]
        sign = +1.0 if fr["det_cd"] < 0 else -1.0
        # Verified on LORRI: det(CD) < 0 -> PA increases CCW from +X toward +Y
        pa_sky = (fr["pa_x"] + sign * fe["pa_det"]) % 180.0
        rows.append({
            "PAIR": fr["pair"], "DATE_UTC": fr["date_utc"],
            "ROT_PH": round(((Time(fr["date_utc"]).mjd - t0_mjd) / (7.7819 / 24.0)) % 1.0, 3),
            "DIST_MKM": round(fr["dist_km"] / 1e6, 2), "PHASE": round(fr["phase"], 1),
            "A_KM": round(fe["a"], 1), "B_KM": round(fe["b"], 1),
            "RATIO": round(fe["ratio"], 2), "SQRT_AB": round(fe["ab_geo"], 1),
            "D_VOL": round(fe["d_vol"], 1), "PA_DET": round(fe["pa_det"], 1),
            "PA_SKY": round(pa_sky, 1), "CHI2": round(fe["rchi"], 2),
            "FLUX_NORM": fe["flux_mod"] * (fr["dist_km"] / 5.5e6) ** 2,
        })
    fdf = pd.DataFrame(rows)
    f0 = fdf[fdf["PAIR"] == 1]["FLUX_NORM"].mean()
    fdf["DMAG"] = -2.5 * np.log10(fdf["FLUX_NORM"] / f0)
    fdf.to_csv(os.path.join(OUT_DIR, "ellipsoid_fits_final.csv"), index=False)

    top = fdf[fdf["PAIR"] >= 4]
    pm, ps = circ_stats_180(top["PA_SKY"].values)
    sub_lin = fdf[fdf["PHASE"] >= 20]
    slope, _ = np.polyfit(sub_lin["PHASE"], sub_lin["DMAG"], 1)
    print(f"TOP 3 PAIRS (P4-P6, N=6): {top['A_KM'].mean():.1f}±{top['A_KM'].std():.1f} x "
          f"{top['B_KM'].mean():.1f}±{top['B_KM'].std():.1f} km | "
          f"D_vol = {top['D_VOL'].mean():.1f}±{top['D_VOL'].std():.1f} km | "
          f"PA_sky = {pm:.1f}±{ps:.1f} deg | phase slope = {slope:.4f} mag/deg")

    for sname, ker, law in [
        ("M7_Sep24 + LS", emp_sep_hr, "lommel_seeliger"),
        ("M7_Aug31 + LS", emp_aug_hr, "lommel_seeliger"),
        ("M7_Sep24 + Flat", emp_sep_hr, "flat"),
        ("M7_Sep24 + Lambert", emp_sep_hr, "lambert"),
    ]:
        dv = []
        for idx in range(6, 12):
            fr = frames[idx]
            seed = [final[idx]["a"], final[idx]["b"], final[idx]["pa_det"], 0.0, 0.0]
            fe = fit_ell(fr["patch"], fr["bg_std"], fr["gain_e"], fr["km_px"],
                         fr["phase"], fr["sun_xy"], ker, law=law, x0_list=[seed])
            dv.append(fe["d_vol"])
        print(f"  {sname:20s}: D_vol = {np.mean(dv):.1f} ± {np.std(dv, ddof=1):.1f} km")


if __name__ == "__main__":
    main()
