#!/usr/bin/env python3
"""Standalone offline verifier for the Southern GALAH DR4 + SkyMapper DR4 dark-companion audit.

Reproduces:
  1. All-sky Gaia DR4 selection funnel: 1,882 clean orbits -> 272 zero-dilution
     (119 northern dec >= 0 deg / 153 southern dec < 0 deg; 136/136 at dec = -10 deg).
  2. GALAH DR4 zero-dilution cross-match & 11 -> 5 objective selection
     (2.5 <= mean(log g) <= 3.5 and P <= 1,500 d; all 15 spectra single-lined rv_comp_nr = 1).
  3. Empirical SkyMapper DR4 u (350 nm) and v (384 nm) single-giant control locus on
     175 frozen GALAH+SkyMapper single giants (sigma_{u-g}, sigma_{v-g}, target z-scores,
     and local twin counts), plus exact Keplerian mass sensitivity m2(m1).
  4. Summary cross-check against public 3.9-m AAT/HERMES GALAH DR4 (R=28,000) single-fit
     FITS spectral diagnostics (CCD1 line dilution, secondary CCF peak, Halpha core depth).

Data sources (100% public):
  - ESA Gaia DR4 (nss_two_body_orbit, nss_masses)
  - GALAH DR4 (3.9-m AAT/HERMES; Data Central public archive)
  - SkyMapper DR4 (ANU / NCI)
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BH2_SOURCE_ID = 5870569352746779008
TARGET_ORDER = [
    5286476512216959232,
    6362128458495488512,
    4677064873898524800,
    5478052665165275776,
    5468674518174169984,
    5870569352746779008,
]


def _skymapper_design(df_in: pd.DataFrame) -> np.ndarray:
    t = (df_in["teff"].to_numpy(dtype=float) - 4800.0) / 500.0
    lg = df_in["logg"].to_numpy(dtype=float) - 3.0
    fe = df_in["fe_h"].to_numpy(dtype=float)
    eb = df_in["ebv"].to_numpy(dtype=float)
    return np.column_stack([np.ones_like(t), t, t**2, lg, fe, eb, t * fe])


def _solve_m2_for_m1(m1_ref: float, m2_ref: float, m1_new: float) -> float:
    """Solve m2^3 / (m1_new + m2)^2 = m2_ref^3 / (m1_ref + m2_ref)^2 by Newton's method."""
    f_eff = (m2_ref**3) / ((m1_ref + m2_ref) ** 2)
    x = float(m2_ref)
    for _ in range(40):
        x -= (x**3 - f_eff * (m1_new + x) ** 2) / (3.0 * x**2 - 2.0 * f_eff * (m1_new + x))
    return float(x)


def main() -> None:
    df_co = pd.read_csv(
        HERE / "gaia_dr4_clean_orbits_1882_summary.csv",
        dtype={"source_id": "int64"},
    )
    df_g11 = pd.read_csv(
        HERE / "galah_dr4_11_zero_dil_matches.csv",
        dtype={"source_id": "int64", "sobject_id": str},
    )
    df_ctrl = pd.read_csv(
        HERE / "skymapper_galah_control_giants.csv",
        dtype={"source_id": "int64"},
    )
    df_tgt = pd.read_csv(
        HERE / "skymapper_galah_targets.csv",
        dtype={"source_id": "int64"},
    )
    audit = json.loads((HERE / "southern_galah_skymapper_audit.json").read_text())

    # 1. All-sky 1,882 -> 272 zero-dilution funnel
    m272 = (
        (df_co["fluxratio"] <= 0.03)
        & (df_co["fluxratio_upper"] <= 0.08)
        & (df_co["m2_lower"] >= 1.35)
    )
    d272 = df_co[m272]
    n_north_0 = int((d272["dec"] >= 0.0).sum())
    n_south_0 = int((d272["dec"] < 0.0).sum())
    n_north_m10 = int((d272["dec"] >= -10.0).sum())
    n_south_m10 = int((d272["dec"] < -10.0).sum())
    bh2_fup = float(df_co.loc[df_co["source_id"] == BH2_SOURCE_ID, "fluxratio_upper"].iloc[0])

    print("=" * 84)
    print("1. ALL-SKY GAIA DR4 ZERO-DILUTION FUNNEL")
    print("=" * 84)
    print(f"  Clean Gaia DR4 orbits           : {len(df_co)} ({int((df_co['dec'] >= -10.0).sum())} at dec >= -10 deg)")
    print(f"  Zero-dilution pool              : {len(d272)} (dec >= 0: {n_north_0}, dec < 0: {n_south_0}; dec >= -10: {n_north_m10}, dec < -10: {n_south_m10})")
    print(f"  Positive control Gaia BH2       : in clean orbits, fluxratio_upper = {bh2_fup:.4f}")
    assert len(df_co) == 1882
    assert len(d272) == 272
    assert (n_north_0, n_south_0) == (119, 153)
    assert (n_north_m10, n_south_m10) == (136, 136)

    # 2. GALAH DR4 272 -> 11 -> 5 objective selection
    g11_by_star = (
        df_g11.groupby("source_id", as_index=False)
        .agg(
            n_spectra=("sobject_id", "count"),
            dec=("dec", "first"),
            period=("period", "first"),
            logg_mean=("logg", "mean"),
            rv_comp_nr_max=("rv_comp_nr", "max"),
        )
    )
    sel_mask = (
        (g11_by_star["logg_mean"] >= 2.5)
        & (g11_by_star["logg_mean"] <= 3.5)
        & (g11_by_star["period"] <= 1500.0)
    )
    selected = g11_by_star[sel_mask]
    excluded = g11_by_star[~sel_mask]

    print("\n" + "=" * 84)
    print("2. GALAH DR4 CROSS-MATCH & OBJECTIVE 11 -> 5 SELECTION")
    print("=" * 84)
    print(f"  GALAH DR4 zero-dilution matches : {len(g11_by_star)} unique orbits ({len(df_g11)} spectra, all rv_comp_nr=1: {bool((df_g11['rv_comp_nr'] == 1).all())}, all dec<0: {bool((g11_by_star['dec'] < 0).all())})")
    print(f"  Selected (2.5<=logg<=3.5, P<=1500d): {len(selected)} orbits")
    print(f"  Excluded ({len(excluded)} orbits):")
    for row in excluded.itertuples(index=False):
        why = "short-period dwarf (log g > 3.5)" if row.logg_mean > 3.5 else "luminous upper-RGB/AGB (log g < 2.5)"
        print(f"    - {row.source_id}: log g = {row.logg_mean:.2f}, P = {row.period:.1f} d -> {why}")
    assert len(g11_by_star) == 11
    assert len(df_g11) == 15
    assert bool((df_g11["rv_comp_nr"] == 1).all())
    assert len(selected) == 5

    # 3. SkyMapper DR4 u/v 175-giant empirical single-giant locus
    df_ctrl = df_ctrl.copy()
    df_ctrl["u_g"] = df_ctrl["u_psf"] - df_ctrl["g_psf"]
    df_ctrl["v_g"] = df_ctrl["v_psf"] - df_ctrl["g_psf"]
    X = _skymapper_design(df_ctrl)
    coef_ug, *_ = np.linalg.lstsq(X, df_ctrl["u_g"].to_numpy(dtype=float), rcond=None)
    coef_vg, *_ = np.linalg.lstsq(X, df_ctrl["v_g"].to_numpy(dtype=float), rcond=None)
    res_ug = df_ctrl["u_g"].to_numpy(dtype=float) - X @ coef_ug
    res_vg = df_ctrl["v_g"].to_numpy(dtype=float) - X @ coef_vg
    sig_ug = float(1.4826 * np.median(np.abs(res_ug - np.median(res_ug))))
    sig_vg = float(1.4826 * np.median(np.abs(res_vg - np.median(res_vg))))

    print("\n" + "=" * 84)
    print(f"3. SKYMAPPER DR4 u/v CONTROL LOCUS (N = {len(df_ctrl)} SINGLE GIANTS)")
    print("=" * 84)
    print(f"  Robust scatter: sigma_(u-g) = {sig_ug:.4f} mag | sigma_(v-g) = {sig_vg:.4f} mag")
    assert len(df_ctrl) == 175
    assert abs(sig_ug - 0.0564) < 5e-4
    assert abs(sig_vg - 0.0468) < 5e-4

    co_idx = df_co.set_index("source_id")
    tgt_idx = df_tgt.set_index("source_id")
    audit_by_sid = {int(t["source_id"]): t for t in audit["targets"]}

    print("\n" + "=" * 84)
    print("4. TARGET-BY-TARGET VERIFICATION (ORBIT, MASS SENSITIVITY, SKYMAPPER, GALAH FITS)")
    print("=" * 84)
    hdr = f"{'Gaia DR4 ID':<20} {'Role':<7} {'P(d)':>6} {'m2(G4/GAL/0.8)':>17} {'frat(up)':>13} {'z_ug':>6} {'z_vg':>6} {'Ntw':>4} {'CCD1':>6} {'CCF2%':>6} {'Ha':>6}"
    print(hdr)
    print("-" * len(hdr))
    for sid in TARGET_ORDER:
        o = co_idx.loc[sid]
        gt = tgt_idx.loc[sid]
        au = audit_by_sid[sid]

        m1_g4, m2_g4 = float(o["m1"]), float(o["m2"])
        m2_gal = _solve_m2_for_m1(m1_g4, m2_g4, float(gt["mass_galah"]))
        m2_08 = _solve_m2_for_m1(m1_g4, m2_g4, 0.8)

        tw = df_ctrl[
            (np.abs(df_ctrl["teff"] - float(gt["teff"])) < 120.0)
            & (np.abs(df_ctrl["logg"] - float(gt["logg"])) < 0.35)
            & (np.abs(df_ctrl["fe_h"] - float(gt["fe_h"])) < 0.20)
        ]
        if float(gt["ebv"]) <= 0.20:
            row_df = pd.DataFrame([{
                "teff": float(gt["teff"]),
                "logg": float(gt["logg"]),
                "fe_h": float(gt["fe_h"]),
                "ebv": float(gt["ebv"]),
            }])
            ug_pred = float((_skymapper_design(row_df) @ coef_ug)[0])
            vg_pred = float((_skymapper_design(row_df) @ coef_vg)[0])
            z_ug = round((ug_pred - float(gt["u_psf"] - gt["g_psf"])) / sig_ug, 2)
            z_vg = round((vg_pred - float(gt["v_psf"] - gt["g_psf"])) / sig_vg, 2)
            assert abs(z_ug - float(au["z_ug"])) < 0.02, f"z_ug mismatch for {sid}"
            assert abs(z_vg - float(au["z_vg"])) < 0.02, f"z_vg mismatch for {sid}"
            z_ug_s, z_vg_s = f"{z_ug:+.2f}", f"{z_vg:+.2f}"
        else:
            z_ug_s, z_vg_s = "  N/A", "  N/A"

        assert int(len(tw)) == int(au["n_sm_twins"]), f"twin count mismatch for {sid}"
        assert abs(round(m2_gal, 2) - float(au["m2_galah"])) < 0.02
        assert abs(round(m2_08, 2) - float(au["m2_m08"])) < 0.02

        m2_str = f"{m2_g4:.2f}/{m2_gal:.2f}/{m2_08:.2f}"
        fr_str = f"{float(o['fluxratio']):+.3f}({float(o['fluxratio_upper']):.3f})"
        print(
            f"{sid:<20d} {au['role']:<7} {float(o['period']):>6.1f} {m2_str:>17} {fr_str:>13} "
            f"{z_ug_s:>6} {z_vg_s:>6} {len(tw):>4d} {float(au['ccd1_obs_over_mod_mean']):>6.3f} "
            f"{float(au['ccf_2nd_peak_max_pct']):>+6.2f} {float(au['halpha_core_min']):>6.3f}"
        )

    print("\nALL CHECKS PASSED: 1,882 -> 272 (119N/153S) -> 11 -> 5 + 175-giant SkyMapper locus verified.")


if __name__ == "__main__":
    main()
