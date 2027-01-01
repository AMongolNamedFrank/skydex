---
id: hydrogen-cloud-like-the-blue-ring-nebula
name: "A hydrogen cloud that looks like the Blue Ring Nebula"
short_description: "An uncatalogued ultraviolet cloud round a puzzling old star glows in hot hydrogen, like a star merger's leftovers"
claim: "A patch of far-ultraviolet light about 8 arcminutes across, centred within half an arcminute of the dusty K giant IRAS F18187+6304 in Draco, glows in lines of hot molecular hydrogen in public SPHEREx images, at least 16 times above the noise set by 98 empty fields. Its size and total far-ultraviolet light are close to those of the Blue Ring Nebula. A stellar merger is one possible origin and is not shown."
claim_type: new discovery
kind: nebula
uat: ["Circumstellar matter", "Stellar mergers", "Ultraviolet astronomy", "Molecular gas"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/hydrogen-cloud-like-the-blue-ring-nebula/cutout.webp"
  cutout_label: "GALEX far ultraviolet, smoothed (N up, E left)"
  fov_arcsec: 1080
  survey: auto
coords:
  ra_deg: 274.78223
  dec_deg: 63.09136
identifiers: ["IRAS F18187+6304", "Gaia DR4 2160754585845391744"]
summary_rows:
  - label: "Size on the sky"
    value: "About 8 arcminutes"
    dim: "Roughly 12 by 9 light-years at the star's distance"
  - label: "Hot hydrogen molecules"
    value: "At least 16 times above the noise"
    dim: "SPHEREx, 15,013 images; 98 empty fields stay below 2.5"
  - label: "Far ultraviolet light"
    value: "Almost the same as the Blue Ring Nebula"
    dim: "GALEX, two visits"
  - label: "Distance of the star"
    value: "About 4,400 light-years"
    dim: "Gaia DR4; uncertain, as the fit is poor"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hydrogen-cloud-like-the-blue-ring-nebula/spectrum.csv", "x": "wavelength_micron", "y": ["cloud_minus_smooth_light"], "line": ["hydrogen_model"], "err": "error"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Extra light from the cloud (0.001 MJy/sr)"
    series:
      - label: "Measured by SPHEREx"
        style: points
        points:
          [[0.753, 0.093, 0.145], [0.771, 0.015, 0.143], [0.79, -0.041, 0.141], [0.809, 0.012, 0.142], [0.828, 0.045, 0.142], [0.848, 0.238, 0.145], [0.868, 0.201, 0.144], [0.889, 0.124, 0.124],
           [0.91, 0.306, 0.145], [0.932, 0.218, 0.143], [0.955, 0.319, 0.145], [0.978, 0.458, 0.147], [1.001, 0.495, 0.148], [1.139, 0.514, 0.147], [1.167, 0.495, 0.147], [1.195, 0.454, 0.112],
           [1.224, 0.592, 0.116], [1.254, 0.758, 0.145], [1.284, 0.554, 0.115], [1.315, 0.971, 0.136], [1.346, 0.679, 0.119], [1.378, 0.628, 0.11], [1.412, 0.951, 0.122], [1.446, 0.617, 0.117],
           [1.481, 0.657, 0.142], [1.517, 0.84, 0.147], [1.554, 0.477, 0.128], [1.592, 0.768, 0.144], [1.631, 0.901, 0.155], [1.656, 0.507, 0.145], [1.695, 0.463, 0.143], [1.735, 0.78, 0.15],
           [1.775, 0.509, 0.143], [1.818, 0.569, 0.144], [1.861, 0.619, 0.126], [1.905, 0.509, 0.106], [1.949, 1.076, 0.115], [1.995, 0.561, 0.097], [2.041, 0.812, 0.112], [2.089, 0.93, 0.108],
           [2.139, 1.335, 0.128], [2.189, 0.576, 0.113], [2.24, 1.073, 0.151], [2.292, 0.367, 0.137], [2.345, 0.508, 0.139], [2.399, 2.446, 0.435], [2.445, 2.672, 0.439], [2.506, 1.154, 0.154],
           [2.575, 1.793, 0.166], [2.646, 1.08, 0.128], [2.719, 0.975, 0.125], [2.794, 1.759, 0.152], [2.871, 0.503, 0.113], [2.951, 0.836, 0.122], [3.033, 0.658, 0.11], [3.118, 0.25, 0.1],
           [3.204, 1.042, 0.154], [3.293, 0.273, 0.138], [3.383, 0.456, 0.142], [3.476, 0.478, 0.142], [3.57, 0.242, 0.138], [3.667, 0.376, 0.141], [3.768, 0.301, 0.14], [3.833, 1.182, 0.162],
           [3.867, 0.618, 0.129], [3.901, 0.523, 0.136], [3.935, 0.479, 0.117], [3.97, 0.434, 0.116], [4.005, 0.28, 0.113], [4.04, 0.176, 0.11], [4.076, 0.612, 0.13], [4.112, 0.088, 0.118],
           [4.148, 0.194, 0.12], [4.184, 2.01, 0.178], [4.22, 0.587, 0.138], [4.257, -0.047, 0.116], [4.294, 0.119, 0.119], [4.331, 0.176, 0.111], [4.368, 0.162, 0.139], [4.405, 1.109, 0.161],
           [4.435, 0.426, 0.144], [4.467, -0.227, 0.133], [4.5, -0.15, 0.134], [4.533, -0.003, 0.136], [4.566, 0.154, 0.139], [4.6, 0.052, 0.137], [4.635, -0.101, 0.135], [4.669, 1.396, 0.171],
           [4.704, 3.223, 0.241], [4.739, 0.04, 0.137], [4.773, -0.012, 0.136], [4.808, -0.135, 0.135], [4.843, -0.118, 0.135], [4.879, 0.379, 0.144], [4.915, -0.054, 0.136], [4.951, 0.814, 0.154],
           [4.988, -0.049, 0.136]]
      - label: "Hot hydrogen molecules"
        style: line
        points:
          [[0.753, 0.046], [0.771, 0.118], [0.79, 0.084], [0.809, 0.075], [0.828, 0.132], [0.848, 0.142], [0.868, 0.143], [0.889, 0.175],
           [0.91, 0.264], [0.932, 0.148], [0.955, 0.199], [0.978, 0.246], [1.001, 0.234], [1.139, 0.568], [1.167, 0.555], [1.195, 0.425],
           [1.224, 0.772], [1.254, 0.94], [1.284, 0.523], [1.315, 0.958], [1.346, 0.772], [1.378, 0.71], [1.412, 1.018], [1.446, 0.592],
           [1.481, 0.667], [1.517, 0.845], [1.554, 0.503], [1.592, 0.68], [1.631, 0.712], [1.656, 0.458], [1.695, 0.366], [1.735, 0.654],
           [1.775, 0.424], [1.818, 0.348], [1.861, 0.58], [1.905, 0.585], [1.949, 0.967], [1.995, 0.601], [2.041, 0.812], [2.089, 1.154],
           [2.139, 1.337], [2.189, 0.667], [2.24, 1.068], [2.292, 0.41], [2.345, 0.653], [2.399, 2.916], [2.445, 2.434], [2.506, 1.132],
           [2.575, 1.588], [2.646, 0.789], [2.719, 0.802], [2.794, 1.471], [2.871, 0.674], [2.951, 0.936], [3.033, 0.657], [3.118, 0.425],
           [3.204, 0.904], [3.293, 0.467], [3.383, 0.491], [3.476, 0.492], [3.57, 0.304], [3.667, 0.418], [3.768, 0.387], [3.833, 0.916],
           [3.867, 0.558], [3.901, 0.353], [3.935, 0.228], [3.97, 0.31], [4.005, 0.495], [4.04, 0.236], [4.076, 0.157], [4.112, 0.013],
           [4.148, 0.499], [4.184, 2.032], [4.22, 0.483], [4.257, 0.092], [4.294, 0.03], [4.331, 0.102], [4.368, 0.127], [4.405, 0.898],
           [4.435, 0.441], [4.467, 0.02], [4.5, 0.011], [4.566, 0.177], [4.6, 0.056], [4.635, 0.112], [4.669, 1.52], [4.704, 3.04],
           [4.739, 0.258], [4.773, 0.01], [4.808, 0.003], [4.843, 0.007], [4.879, 0.034], [4.915, 0.023], [4.951, 0.072], [4.988, 0.069]]
reproduce:
  command: "python3 findings/code/hydrogen-cloud-like-the-blue-ring-nebula/analyze.py"
  files:
    - path: findings/code/hydrogen-cloud-like-the-blue-ring-nebula/spectrum.csv
      label: "Infrared spectrum of the cloud and the fitted hydrogen pattern"
    - path: findings/code/hydrogen-cloud-like-the-blue-ring-nebula/analyze.py
      label: "How well the spectrum follows hydrogen molecules"
  repo: null
  data_inputs: "GALEX far and near ultraviolet tiles, SPHEREx public images, Gaia DR4, DASCH DR7"
credit:
  observed_by: "GALEX, SPHEREx (NASA/Caltech/IPAC), ESA Gaia DR4, WISE, 2MASS, ZTF, Harvard College Observatory plates (DASCH), Northern Sky Narrowband Survey"
  measured_by: "Analysis largely by Claude (Anthropic), directed by Naelis; not checked by a professional astronomer"
  found_by: "Cloud: Claude (Anthropic), directed by Naelis. Blue Ring Nebula: Hoadley et al. 2020. The star as a puzzling emission-line star: Rossi et al. 2010. Hydrogen line list: Roueff et al. 2019"
data:
  survey: "GALEX and SPHEREx"
  release: "GALEX public tiles, SPHEREx public images"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: ["Skydex", "SIMBAD", "VizieR", "OpenAlex", "arXiv", "DataCite", "web search"]
  result: "No earlier report of the cloud found. The star itself was known (Rossi et al. 2010) and is a row in a Skydex table of Gaia alerts (Gaia24aan). Not searched: ADS full text, the HASH nebula database, amateur nebula lists."
reported_to: "not yet"
---

## Plain-language summary

The Blue Ring Nebula is a cloud seen almost only in far ultraviolet light, thought to be what is left after two stars merged. We found a second cloud that looks very much like it, round an old star called IRAS F18187+6304 in the constellation Draco. NASA's SPHEREx telescope shows that it glows with hot hydrogen molecules. We cannot yet say whether a merger made it.

## Introduction

In 2020, [Hoadley and colleagues](https://arxiv.org/abs/2011.09589) explained the Blue Ring Nebula as debris from a star that swallowed a smaller companion a few thousand years ago. Star mergers should be common, so there ought to be more clouds like it. They are hard to find because they barely show in visible light.

## Methods

We searched 28,690 far ultraviolet pictures from the GALEX spacecraft for round patches that do not show in near ultraviolet and do not match known dust clouds. One patch stood out.

We then measured the same place in all 15,013 public SPHEREx images that cover it, in infrared light from 0.75 to 5 microns. We compared it with 98 empty fields and with 40 equally bright stars.

## Results

**The cloud:**

- **Size:** About 8 arcminutes across, or roughly 12 by 9 light-years if it is at the star's distance of about 4,400 light-years.
- **Ultraviolet:** Both GALEX visits show it in the same place, although the camera had turned by 79 degrees in between. Its total far ultraviolet light is almost the same as the Blue Ring's.
- **Hydrogen:** The pattern of hot hydrogen molecules stands at least 16 times above the noise, and no empty field came above 2.5. It has the same size and fades out at the same distance as the ultraviolet cloud.
- **Not seen in:** Near ultraviolet, ordinary red hydrogen light, radio, or the far infrared light of dust.

The Blue Ring Nebula itself also seems to show the same hydrogen light in SPHEREx, from far fewer images.

![Top: the Blue Ring Nebula and the new cloud in far ultraviolet, at the same scale. Bottom: the infrared light of the new cloud against the pattern of hot hydrogen molecules.](findings/assets/hydrogen-cloud-like-the-blue-ring-nebula/figure.webp)

**The star:**

- **Place:** Within half an arcminute of the cloud's centre. The chance of such a dusty star being there by luck is well below 1 in 1,000.
- **Type:** An old, swollen orange star, mostly hidden in its own warm dust. [Rossi and colleagues](https://ui.adsabs.harvard.edu/abs/2010MSAIS..14..127R) called it "a puzzling emission line star" in 2010.
- **History:** Harvard photographic plates show it about 1.5 magnitudes brighter in spring 1935 than at any time since 2018.

## Discussion

The likeness to the Blue Ring Nebula makes a stellar merger one possible origin. A wind or jets from a pair of stars wrapped in dust would also fit. The new cloud is filled in rather than a ring, and the pictures are short, so its finer shape is not known.

Some of the hydrogen is at about 2,600 kelvin, which suggests gas running into gas. Another part seems to be lit by ultraviolet light or fast electrons. Hydrogen molecules would also explain the far ultraviolet glow, but no ultraviolet spectrum exists to prove it.

Nobody has measured how fast the gas is moving. A large telescope could do that in the hydrogen line at 2.12 microns. Gas moving outwards on both sides of the star would show that the star threw it out, and when.
