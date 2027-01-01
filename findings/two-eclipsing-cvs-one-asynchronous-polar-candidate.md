---
id: two-eclipsing-cvs-one-asynchronous-polar-candidate
name: Two eclipsing cataclysmic variables and an asynchronous polar candidate
batch_count: 3
short_description: "Two pairs of stars with eclipses, and one that may have a white dwarf spinning out of step with the orbit"
claim: "I find eclipses in two stars that were already known as cataclysmic variables, J154752 with an orbit of 1.725744 hours and J161313 with 3.061762 hours. A third star, J070341, has four evenly spaced periods near 83 minutes in TESS from 2018 to 2026. That is what I'd expect from a polar whose white dwarf doesn't spin in step with the orbit. I found no earlier report of the eclipses or of the four periods."
claim_type: candidate
kind: cataclysmic variable
uat:
  - Eclipsing binary stars
  - Cataclysmic variable stars
  - White dwarf stars
moving: false
discoverer: "Alexandr Andrushevich (aka Alex Andru) (@QuantGeekDev)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
coords:
  ra_deg: 236.97001
  dec_deg: -28.17132
identifiers:
  - "J154752"
  - "Gaia DR3 6233256349870945664"
  - "J161313"
  - "Gaia DR3 5807187661316522240"
  - "J070341"
  - "Gaia DR3 5566267067176503168"
summary_rows:
  - label: star in the picture and the chart
    value: "J154752"
    dim: "orbit 1.725744 h, loses about 99 percent of its light in the eclipse"
  - label: second star with eclipses
    value: "J161313"
    dim: "orbit 3.061762 h, eclipse of 15.5 minutes"
  - label: asynchronous polar candidate
    value: "J070341"
    dim: "periods of 84.5, 83.7, 82.9 and 82.1 minutes"
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/j154752_camera.csv", "x": "minutes_from_mid_eclipse", "y": ["brightness"], "err": "error", "by": "night"}
    mode: "scatter"
    x_label: "Minutes from the middle of the eclipse"
    y_label: "J154752 brightness, Dark Energy Camera (1 = usual level outside the eclipse)"
    series:
      - label: "20 May 2015"
        style: points
        points:
          [[-5.53, 0.5787, 0.0024], [-0.87, 0.0069, 0.0022], [3.8, 0.3687, 0.0022], [8.48, 0.8596, 0.0022], [13.18, 0.9555, 0.0024]]
      - label: "21 May 2015"
        style: points
        points:
          [[40.19, 1, 0.0029], [44.82, 0.8802, 0.0029], [49.47, 0.9983, 0.0031], [-49.41, 1.1579, 0.0029], [-44.74, 1.244, 0.0033]]
      - label: "22 May 2015"
        style: points
        points:
          [[-7.92, 0.6518, 0.0037], [-3.3, 0.3856, 0.0068], [1.36, 0.0019, 0.003], [6.25, 0.76, 0.0027], [10.92, 0.908, 0.003]]
      - label: "23 May 2015"
        style: points
        points:
          [[-43.49, 1.0256, 0.0059], [-38.85, 1.0777, 0.0038], [-34.21, 1.0429, 0.003], [-29.51, 0.8802, 0.0033], [-24.89, 0.8396, 0.0029]]
      - label: "24 May 2015"
        style: points
        points:
          [[49.1, 0.9209, 0.0021], [-49.81, 0.9682, 0.0021], [-45.16, 1.039, 0.0021], [-40.5, 1.1389, 0.0022], [-35.81, 1.1227, 0.0023]]
      - label: "6 March 2016"
        style: points
        points:
          [[-0.25, 0.0011, 0.0011]]
reproduce:
  command: null
  files:
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/j154752_camera.csv
      label: "The Dark Energy Camera measurements of J154752 in the chart"
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/three_stars.csv
      label: "Position, period and clock of the three stars"
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/tess_folded.csv
      label: "TESS brightness of J154752 and J161313 along the orbit, month by month"
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/gaia_points.csv
      label: "Gaia measurements of J154752 and J161313, with the minutes from the middle of the eclipse"
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/j161313_camera.csv
      label: "Dark Energy Camera measurements of J161313"
    - path: findings/code/two-eclipsing-cvs-one-asynchronous-polar-candidate/j070341_lines.csv
      label: "The four periods of J070341 in five groups of TESS months"
  data_inputs: "TESS full frame images from MAST, Dark Energy Camera images from the NOIRLab archive, Gaia DR4 epoch photometry"
credit:
  observed_by: "NASA TESS, Dark Energy Camera (programs 2013B-0536, 2016A-0189, 2018A-0242 and 2019A-0305), ESA Gaia / DPAC"
  measured_by: "Alexandr Andrushevich (aka Alex Andru)"
  found_by: "Alexandr Andrushevich (aka Alex Andru)"
data:
  survey: "TESS, Dark Energy Camera, Gaia"
  release: "Public TESS full frame images, public Dark Energy Camera images, Gaia DR4 epoch photometry"
  usage_rules: "Public data with credit"
known_check:
  date: "2027-01-01"
  sources:
    - "VSX: J154752 and J161313 are listed as cataclysmic variables and J070341 as an unstudied variable, none of them with a period"
    - "Schwope et al. 2026 (A&A 714, A180): has J161313 as a polar candidate, without a period"
    - "Flicker (Odorico 2026, Zenodo 23992463): an automatic table has 0.127607 d for J161313, within 0.03 percent of the orbit I find. It's marked there as a possible artifact, and I see no mention of an eclipse"
    - "DSX catalogue (Mokri 2026, Zenodo 25641187): has J161313 as a star with irregular dips, without a period"
    - "TESS took fast measurements of J161313 in 2026 for program G08088, so that team may already have the period"
    - "Gaia DR4: its automatic table has 0.334 per day for J070341, twice the spacing I find. The automatic frequencies of the other two don't fit the orbits"
    - "Kepler et al. 2026 (arXiv 2607.08727): uses fast TESS measurements, which only J161313 has. I couldn't find the full table, so I couldn't check it"
    - "Dag et al. 2026 (arXiv 2603.03539), Canbay et al. 2023, Downes et al., Ritter and Kolb: none of the three"
    - "SkyDex, NASA ADS, Zenodo"
  result: "I found no earlier report of the two eclipses, the orbit of J154752 or the four periods of J070341. The period of J161313 was already in an automatic table."
reported_to: "not yet"
---

## Plain-language summary

I found two pairs of stars where one star passes in front of the other on every orbit. In one of them about 99 percent of the light is gone for a few minutes. A third star has four periods that are almost the same, which could mean that its white dwarf spins slightly out of step with the orbit.

## Introduction

I call the stars J154752, J161313 and J070341, after their positions. The first two were already known as cataclysmic variables, where a white dwarf pulls gas from a small companion star. Schwope et al. 2026 also have J161313 as a polar candidate, which means that the white dwarf is strongly magnetic. J070341 was only known as a star that changes its brightness.

## Methods

I took faint blue stars that change in the infrared, from the VarWISE list, and searched the TESS images for a signal that repeats every 1 to 12 hours. Then I checked the two eclipses in data I hadn't used to find them - public images from the Dark Energy Camera and the single measurements of Gaia.

For J154752, TESS alone can't say which orbit an image from 2015 belongs to. I tried all periods between 1.7245 and 1.7270 hours, and only one fits the camera, TESS and Gaia together.

## Results

J154752 has an orbit of 1.725744 hours and an eclipse of 8 to 9 minutes. The chart shows 26 images from 2015 and 2016. In the three taken closest to the middle of the eclipse there is almost nothing left, the star is at least about 5 magnitudes fainter than usual. The four Gaia measurements closest to the middle are at 15 to 20 percent of the usual brightness. TESS shows the eclipse clearly in April 2025, weakly in May 2021, and I don't see it in May 2023.

J161313 has an orbit of 3.061762 hours and an eclipse of 15.5 minutes. TESS caught 911 eclipses in six months between 2023 and 2026, and the star gets fainter in every one of them. In June 2021 the images were slower and the eclipse is hard to see. The five Gaia measurements closest to the middle are at 11 to 22 percent of the usual brightness. In July 2019 the Dark Energy Camera had it at magnitude 21.3 in the middle of an eclipse and at 17.6 later the same night.

J070341 has periods of 84.5, 83.7, 82.9 and 82.1 minutes. In cycles per day they are evenly spaced, 0.167 apart, so the pattern repeats every 6 days. The same four are there in all five groups of TESS months, from December 2018 to November 2026. There's also an X-ray source 0.4 arcseconds from the star, 5XMM J070341.2-370013, and polars are often X-ray sources.

## Discussion

J070341 is only a candidate. I can't tell which period is the orbit and which is the spin, and without a spectrum or a polarization measurement it's not proven that the white dwarf is magnetic.

The period of J161313 is not new, it was in an automatic table by Odorico since November 2026. New are the eclipse and a more precise clock. Another faint star is 1.1 arcseconds away, so some of the light that is left during the eclipse can come from there.

J154752 is sometimes faint outside the eclipse too, so the Gaia measurements alone wouldn't be enough.

What's missing is a spectrum of each star. If you can take one, please let me know!

AI was used as part of this project.
