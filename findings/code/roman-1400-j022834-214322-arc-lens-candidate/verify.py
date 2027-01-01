#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables in this folder."""
import csv, json, math, os
H = os.path.dirname(os.path.abspath(__file__))
res = json.load(open(os.path.join(H, "results.json")))
ok = True
def check(name, got, want, tol):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    print("%-52s %10.3f  quoted %10.3f  %s" % (name, got, want, "ok" if good else "DIFFERENT"))
rows = list(csv.DictReader(open(os.path.join(H, "arc_per_exposure.csv"))))
for i, r in enumerate(rows):
    sn = float(r["arc_flux_in_mask_sigma_units"]) / float(r["scatter_of_same_mask_on_blank_sky"])
    check("signal-to-noise, exposure %d" % (i + 1), sn, res["per_exposure_signal_to_noise"][i], 0.06)
cat = {r["role"]: r for r in csv.DictReader(open(os.path.join(H, "dr10_catalogue.csv")))}
for role, key in (("galaxy", "g_minus_z_galaxy"), ("arc", "g_minus_z_arc")):
    check("g-z of the " + role, float(cat[role]["mag_g"]) - float(cat[role]["mag_z"]), res[key], 0.006)
d = 3600 * math.hypot((float(cat["arc"]["ra_deg"]) - float(cat["galaxy"]["ra_deg"])) * math.cos(math.radians(float(cat["galaxy"]["dec_deg"]))),
                      float(cat["arc"]["dec_deg"]) - float(cat["galaxy"]["dec_deg"]))
print("DECam source at the arc is %.2f arcsec from the galaxy (Roman arc: %.2f to %.2f)" % (d, res["arc_radius_min_arcsec"], res["arc_radius_max_arcsec"]))
ok &= res["arc_radius_min_arcsec"] <= d <= res["arc_radius_max_arcsec"]
pa = res["arc_position_angle_deg_east_of_north"]
check("arc length (arcsec)", math.radians(pa[2] - pa[0]) * res["arc_radius_mean_arcsec"], res["arc_length_arcsec"], 0.02)
# curvature of the arc: weighted parabola through the ridge
rd = [r for r in csv.DictReader(open(os.path.join(H, "arc_ridge.csv")))]
xs = [float(r["along_arc_arcsec"]) for r in rd]; ys = [float(r["across_arc_arcsec"]) for r in rd]; ws = [float(r["flux"]) for r in rd]
S = [[sum(w * x ** (i + j) for x, w in zip(xs, ws)) for j in range(3)] for i in range(3)]
T = [sum(w * y * x ** i for x, y, w in zip(xs, ys, ws)) for i in range(3)]
for i in range(3):                       # Gauss elimination
    for k in range(i + 1, 3):
        f = S[k][i] / S[i][i]
        S[k] = [a - f * b for a, b in zip(S[k], S[i])]; T[k] -= f * T[i]
c2 = T[2] / S[2][2]
rc = 1 / (2 * abs(c2))
check("radius of curvature (arcsec)", rc, res["curvature_radius_arcsec"], 0.06)
ok &= c2 < 0                             # bends towards the galaxy
te = res["ridge_distance_on_axis_arcsec"] ** 2 / rc
check("Einstein radius from the bend (arcsec)", te, res["einstein_radius_from_curvature_arcsec"], 0.02)
check("stretch of a single image", res["ridge_distance_on_axis_arcsec"] / (res["ridge_distance_on_axis_arcsec"] - te), 1.8, 0.05)
# counter-image test
ct = [r for r in csv.DictReader(open(os.path.join(H, "counter_image_test.csv"))) if float(r["einstein_radius_arcsec"]) >= 1.395]
worst = max(float(r["measured_over_predicted"]) + 3 * float(r["error"]) for r in ct)
print("counter-image, Einstein radius 1.40 to 2.00: measured/predicted plus 3 sigma is at most %.2f" % worst)
ok &= worst < 0.6 and max(float(r["measured_over_predicted"]) for r in ct) < 1 / 3
# colours
cm = list(csv.DictReader(open(os.path.join(H, "colour_matched_redshifts.csv"))))
tot = sum(int(r["galaxies_with_arc_like_colours"]) for r in cm)
near = sum(int(r["galaxies_with_arc_like_colours"]) for r in cm if float(r["z_to"]) <= 0.6)
far = sum(int(r["galaxies_with_arc_like_colours"]) for r in cm if float(r["z_from"]) >= 2.0)
same = sum(int(r["galaxies_with_arc_like_colours"]) for r in cm if r["z_from"] == "0.7")
print("colour-matched galaxies: %d, below 0.6: %d, 0.70 to 0.85: %d, above 2: %d" % (tot, near, same, far))
ok &= (tot, near, same, far) == (res["colour_matched_n"], res["colour_matched_n_z_below_0p6"], res["colour_matched_n_z_0p70_0p85"], res["colour_matched_n_z_above_2"])
# neighbours
nb = {int(r["radius_arcsec"]): r for r in csv.DictReader(open(os.path.join(H, "neighbour_counts.csv")))}
print("neighbours within 60 arcsec: %s, mean at random places %s" % (nb[60]["neighbours_at_target"], nb[60]["mean_at_random_places"]))
ok &= int(nb[60]["neighbours_at_target"]) == res["neighbours_within_60_arcsec"] and all(float(r["fraction_of_random_places_with_as_many"]) > 0.5 for r in nb.values())
def dc(z1, z2, om=0.31, n=4000):
    s = 0.0
    for i in range(n):
        z = z1 + (z2 - z1) * (i + 0.5) / n
        s += 1.0 / math.sqrt(om * (1 + z) ** 3 + 1 - om)
    return s * (z2 - z1) / n
zl = res["lens_z_phot"]
print("speed of stars needed for a ring of 2.2 arcsec (singular isothermal sphere):")
out = []
for zs in (1.5, 2.0, 3.0):
    ratio = dc(zl, zs) / dc(0, zs)   # D_ls / D_s in a flat universe
    sig = 299792.458 * math.sqrt(2.2 / 206265.0 / (4 * math.pi * ratio))
    out.append(sig)
    print("  source redshift %.1f: D_ls/D_s = %.3f, %.0f km/s" % (zs, ratio, sig))
ok &= 350 < out[2] < 370 and 440 < out[0] < 455
print("ALL OK" if ok else "SOMETHING DIFFERS")
raise SystemExit(0 if ok else 1)
