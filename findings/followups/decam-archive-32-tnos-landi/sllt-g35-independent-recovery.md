---
parent: decam-archive-32-tnos-landi
id: sllt-g35-independent-recovery
title: "Independent recovery of SLLTNG35"
kind: audit
author: Frank Liao (@AMongolNamedFrank)
date: '2027-01-01'
summary: "A separate search of the same June 2018 images found Landi's object SLLTNG35 too. Eleven single-exposure positions from two nights agree with Landi's five."
evidence:
  - label: Our positions
    value: 11 single 300 s DECam exposures (VR filter), 2018 June 16 and 17
  - label: Agreement
    value: Landi's five positions lie 0.1 to 0.25 arcsec from the path fitted to ours, June 18 included
  - label: Distance from the Sun
    value: 39 to 61 au; the orbit is still open
  - label: Brightness
    value: 23.7 in VR on the Pan-STARRS r scale (Landi gives 24.2)
  - label: At the MPC
    value: Landi 2026-12-31T08:40:01.024_0000CTTk (first); ours as DSO0251, 2027-01-01T03:20:27.980_0000CTup
images:
  figure: findings/followups/decam-archive-32-tnos-landi/assets/sllt-g35-independent-recovery/figure.webp
  figure_caption: "DECam images of each night, with the stars subtracted and the exposures added along the object's motion. The object is the dark spot in the orange circle. The other black and white marks are left over from stars. North is up, east is left."
reproduce:
  files:
    - path: findings/followups/decam-archive-32-tnos-landi/code/sllt-g35-independent-recovery/dso0251_submit.psv
      label: Our 11 positions as sent to the MPC (ADES)
---

We found this object in our own search of the same images and reported it as DSO0251. Landi reported it first, so the find is Landi's.

This is not new data. The times of Landi's five positions show which exposures were added for each one, and all 11 of ours are among them. What we add is a separate search and a position from each single exposure.

- **The third night holds up.** Our two nights alone predict Landi's two positions of June 18 within 0.25 arcsec.
- **One position to treat with care.** In three of the four exposures behind Landi's first June 18 position (04:57 UTC), the object lies on top of a star about 30 times brighter. We see the object itself in four other single exposures of that night, near the edge of a bright star, at 4 to 8 times the noise.
- **The orbit stays open.** Three nights in a row cannot fix it. Adding June 18 does not narrow the distance.
