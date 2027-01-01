---
id: c-2000-a1-december-1999-sightings
name: Comet C/2000 A1 was seen a month before its first listed sighting
short_description: Nine unclaimed Spacewatch sightings from December 1999 belong to the comet C/2000 A1 (Montani).
claim: Nine Spacewatch sightings from 5, 14 and 17 December 1999, never tied to a known object, lie within 1.2 arcsec of the
  path of comet C/2000 A1 (Montani). They extend its record back by 30 days, from 4 January 2000 to 5 December 1999.
claim_type: precovery
status: candidate
kind: comet
uat:
- Long period comets
- Comets
moving: true
discoverer: Spacewatch (sightings); KammaKamma (@KammaKamma) (identification)
discovered_date: '2027-01-01'
viewer: data-plot
coords:
  ra_deg: 122.46392
  dec_deg: 22.01025
  epoch_mjd: 51517.47593
identifiers:
- C/2000 A1 (Montani)
- /02U20O
- 9CE51Z
- 9CH92C
summary_rows:
- label: new sightings
  value: 9, on 3 nights
  dim: 5, 14 and 17 December 1999, Spacewatch, Kitt Peak
- label: distance from the predicted path
  value: 0.1 to 1.2 arcsec
  dim: JPL orbit, which does not use them
- label: record starts
  value: 30 days earlier
  dim: 5 December 1999 instead of 4 January 2000
reproduce:
  command: python3 findings/code/c-2000-a1-december-1999-sightings/residuals.py
  files:
  - path: findings/code/c-2000-a1-december-1999-sightings/residuals.py
    label: Compares each sighting with JPL's orbit
  - path: findings/code/c-2000-a1-december-1999-sightings/residuals.csv
    label: The distances, as charted
  - path: findings/code/c-2000-a1-december-1999-sightings/sightings.txt
    label: The sightings from the MPC isolated tracklet file
  data_inputs: MPC isolated tracklet file, 1 January 2027; JPL Horizons
credit:
  observed_by: Spacewatch, Steward Observatory, Kitt Peak (station 691)
  measured_by: Spacewatch (positions); KammaKamma, with the AI system Claude (Anthropic) (comparison)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Spacewatch
  release: MPC isolated tracklet file, 1 January 2027
  usage_rules: Public data from the Minor Planet Center
known_check:
  date: '2027-01-01'
  sources:
  - MPC observations service, all 135 sightings of C/2000 A1
  - JPL Small-Body Database
  - All Skydex data tables
  result: The MPC and JPL records of the comet both start on 4 January 2000. The December sightings are not among them.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/c-2000-a1-december-1999-sightings/residuals.csv", "x": "days_from_2000_jan_1", "y": ["ra_miss_arcsec", "dec_miss_arcsec"]}
    mode: "scatter"
    x_label: "Days from 1 January 2000"
    y_label: "East-west miss (arcsec)"
    series:
      - label: "East-west miss (arcsec)"
        style: points
        points:
          [[-26.52, 0.06], [-26.5, 0.27], [-26.48, -0.08], [-17.62, -0.68], [-17.59, -0.62], [-17.56, -0.42], [-14.52, -0.21], [-14.5, -0.35],
           [-14.48, -0.27], [4.37, 0.3], [4.39, 0.14], [4.41, 0.13]]
      - label: "North-south miss (arcsec)"
        style: points
        points:
          [[-26.52, -0.38], [-26.5, -0.08], [-26.48, 0.03], [-17.62, -0.56], [-17.59, -0.97], [-17.56, -0.58], [-14.52, -0.27], [-14.5, -0.46],
           [-14.48, -0.41], [4.37, 0.39], [4.39, 0.23], [4.41, 0.26]]
---

## Plain-language summary

The comet C/2000 A1 was found in January 2000. The same telescope had already recorded it a month earlier, but nobody made the connection. The sightings have been waiting in a public file ever since.

## Introduction

C/2000 A1 (Montani) is a distant comet that never came closer to the Sun than 9.7 au, about as far out as Saturn. Older sightings help to pin down such slow orbits.

## Methods

We searched the Minor Planet Center's file of unclaimed sightings for objects on nearly open orbits. Four Spacewatch nights joined into one such orbit, which turned out to be this comet. We then compared every sighting with the orbit from JPL.

## Results

The nine sightings from December lie 0.1 to 1.2 arcsec from the predicted places. That is about the size of the usual measuring error for this telescope and comet at the time. The fourth night, 5 January 2000, is a second measurement of positions that are already on record. It is charted for comparison and not counted as new.

## Discussion

- **Not accepted yet:** the MPC decides whether the sightings are added to the comet's record. They have not been sent there.
- **14 December** lies slightly off, by 0.7 to 1.2 arcsec. This could be a small error in the star catalogue used then, or in the orbit before January 2000.
- **Method:** the search and this text were made with the help of an AI system.

## Corrections
