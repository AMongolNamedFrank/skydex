---
id: glass-ib-visible-1905-1952
name: "Glass Ib: a dust-hidden star that spent 46 years in plain view"
short_description: "Harvard photographs show a young star, usually hidden by dust, shining openly from 1905 to 1952"
claim: "On Harvard plates the young double star Glass I (HP Cha) stayed about 2 magnitudes brighter in blue light, at about 12.05 instead of 14.0 to 14.4, from December 1905 to April 1952. The blended image shifts about 1 arcsecond towards Glass Ib, its infrared companion, so that star was in view. Dust in its own disc is the likeliest cause, which is an inference."
claim_type: new archival behaviour of a known variable star
kind: variable star
uat: ["T Tauri stars", "Circumstellar dust", "Photographic photometry", "Binary stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 167.0640
  dec_deg: -77.5648
identifiers: ["Glass Ib", "Glass I", "HP Cha", "T33A", "Gaia DR4 5201153035512932736"]
summary_rows:
  - label: "In plain view"
    value: "December 1905 to April 1952"
    dim: "Also June to July 1896 and July 1899, 2002 to 2004, 2015 to 2017"
  - label: "Brightness in view"
    value: "Blue magnitude 12.05"
    dim: "Both stars together, 2,803 plate measurements"
  - label: "Brightness when hidden"
    value: "14.4 before, 14.0 after"
    dim: "25 and 276 plate measurements"
  - label: "Now"
    value: "Hidden"
    dim: "SPHEREx, up to September 2026"
viewer_data:
  plot:
    made_from: {"file": "findings/code/glass-ib-visible-1905-1952/chart.csv", "x": "year", "y": ["blue_mag"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue magnitude"
    invert_y: true
    series:
      - label: "Both stars together, monthly"
        style: points
        points:
          [[1893.35, 14.987], [1896.45, 12.581], [1896.5, 12.594], [1897.42, 14.668], [1898.41, 14.412], [1899.39, 14.465], [1899.55, 11.928], [1899.92, 12.487],
           [1900.25, 14.515], [1900.3, 14.566], [1900.39, 14.521], [1901.09, 14.538], [1901.31, 14.297], [1902.37, 13.95], [1902.43, 14.757], [1903.34, 14.41],
           [1903.46, 13.999], [1904.47, 14.654], [1905.37, 14.208], [1905.45, 12.754], [1905.93, 11.932], [1906.08, 12.213], [1906.12, 12.077], [1906.24, 12.091],
           [1906.33, 12.324], [1906.36, 12.923], [1906.45, 12.07], [1906.53, 12.069], [1906.91, 12.278], [1906.96, 12.108], [1907.32, 11.98], [1907.37, 12.186],
           [1907.42, 12.126], [1907.53, 12.218], [1907.62, 12.576], [1908.23, 12.272], [1908.28, 12.129], [1908.36, 12.272], [1908.44, 12.262], [1908.59, 12.106],
           [1908.73, 12.163], [1909.16, 11.841], [1909.24, 12.16], [1909.29, 11.954], [1909.37, 12.071], [1909.48, 12.048], [1909.52, 11.778], [1910.06, 12.116],
           [1910.21, 11.739], [1910.29, 12.104], [1910.35, 11.713], [1910.54, 11.901], [1911.28, 11.557], [1911.38, 11.552], [1911.45, 12.121], [1911.53, 11.872],
           [1912.45, 11.948], [1912.56, 12.047], [1913.36, 12.052], [1913.48, 12.055], [1913.52, 12.323], [1914.3, 12.023], [1914.34, 11.887], [1914.48, 12.135],
           [1914.56, 12.157], [1915.31, 12.062], [1915.34, 11.825], [1915.42, 11.978], [1915.55, 12.048], [1916.2, 12.31], [1916.26, 12.002], [1916.38, 12.239],
           [1916.44, 12.093], [1916.6, 12.053], [1916.87, 11.951], [1916.98, 12.114], [1917.23, 12.206], [1917.29, 12.018], [1917.37, 11.984], [1917.46, 11.782],
           [1917.6, 12.342], [1918.27, 11.984], [1918.34, 11.828], [1918.45, 11.837], [1919.31, 12.024], [1919.4, 11.952], [1919.48, 11.899], [1919.59, 12.049],
           [1920.21, 11.735], [1920.3, 11.991], [1920.36, 11.948], [1920.43, 11.657], [1920.95, 11.96], [1922.38, 11.819], [1922.5, 12.036], [1923.19, 11.893],
           [1923.3, 12.058], [1923.37, 11.738], [1924, 11.631], [1924.02, 12.07], [1924.09, 11.794], [1924.32, 11.816], [1924.35, 11.931], [1924.43, 11.808],
           [1924.52, 11.971], [1925.13, 11.684], [1925.31, 11.974], [1925.38, 11.96], [1925.47, 12.038], [1925.55, 12.062], [1925.6, 12.016], [1925.97, 12.097],
           [1926.04, 12.018], [1926.13, 12.085], [1926.33, 12.129], [1926.38, 11.937], [1926.45, 11.986], [1926.52, 11.878], [1926.59, 12.003], [1926.79, 12.367],
           [1926.86, 12.086], [1927.81, 11.799], [1927.9, 11.692], [1928, 11.714], [1928.07, 11.807], [1928.14, 11.866], [1928.22, 11.793], [1928.3, 11.937],
           [1928.38, 11.902], [1928.46, 11.948], [1928.54, 12.076], [1928.62, 12.075], [1928.78, 11.828], [1929.04, 12.6], [1929.11, 11.984], [1929.21, 12.035],
           [1929.27, 11.911], [1929.4, 11.903], [1930.02, 12.307], [1930.11, 12.582], [1930.22, 12.41], [1930.32, 12.598], [1930.39, 12.537], [1930.47, 12.407],
           [1930.55, 12.316], [1930.64, 12.578], [1931.07, 11.903], [1931.16, 12.336], [1931.19, 12.463], [1931.31, 12.236], [1931.38, 12.357], [1931.44, 12.282],
           [1931.55, 12.587], [1932.02, 13.343], [1932.17, 13.159], [1932.32, 13.113], [1932.36, 12.79], [1932.44, 13.252], [1932.58, 13.5], [1932.94, 12.504],
           [1933.15, 12.142], [1933.23, 12.28], [1933.31, 12.207], [1933.38, 12.325], [1933.46, 12.433], [1933.53, 12.43], [1934.11, 12.768], [1934.22, 12.403],
           [1934.3, 12.471], [1934.36, 12.591], [1934.44, 12.454], [1934.54, 12.735], [1934.59, 13.113], [1934.79, 12.281], [1935.02, 11.857], [1935.12, 11.906],
           [1935.19, 11.901], [1935.32, 11.926], [1935.4, 11.922], [1935.45, 11.998], [1935.51, 11.841], [1935.6, 11.902], [1935.83, 11.824], [1935.91, 12.013],
           [1935.99, 12.035], [1936.06, 11.928], [1936.15, 11.917], [1936.23, 11.952], [1936.3, 12.053], [1936.39, 12.007], [1936.47, 11.935], [1936.54, 11.857],
           [1936.62, 12.009], [1936.72, 11.603], [1936.87, 12.018], [1936.98, 11.923], [1937.04, 11.819], [1937.11, 12.165], [1937.21, 11.997], [1937.29, 11.951],
           [1937.37, 12.095], [1937.44, 11.994], [1937.51, 11.953], [1937.6, 12.012], [1937.71, 11.897], [1937.79, 12.034], [1937.89, 11.891], [1937.94, 11.906],
           [1938.02, 12.034], [1938.14, 11.95], [1938.19, 11.957], [1938.28, 11.993], [1938.39, 11.943], [1938.48, 12.012], [1938.55, 12.064], [1938.63, 12.086],
           [1938.71, 11.894], [1938.8, 11.975], [1938.89, 11.911], [1938.96, 11.928], [1939.07, 11.947], [1939.15, 11.913], [1939.21, 12.001], [1939.3, 11.999],
           [1939.39, 11.99], [1939.46, 11.974], [1939.55, 11.946], [1939.61, 12.107], [1939.7, 12.058], [1939.78, 11.952], [1939.86, 11.983], [1939.96, 11.947],
           [1940.02, 12.047], [1940.12, 11.966], [1940.19, 11.994], [1940.28, 12.009], [1940.38, 11.977], [1940.46, 11.963], [1940.53, 11.977], [1940.6, 12.022],
           [1940.68, 11.945], [1940.8, 12.016], [1940.9, 12.013], [1940.93, 12.026], [1941.03, 12.062], [1941.13, 12.101], [1941.19, 11.975], [1941.3, 12.013],
           [1941.37, 11.964], [1941.46, 12.038], [1941.56, 11.993], [1941.62, 12.063], [1941.83, 12.028], [1941.9, 11.893], [1941.96, 11.975], [1942.02, 12.043],
           [1942.16, 12.118], [1942.23, 11.901], [1942.29, 12.025], [1942.38, 11.901], [1942.45, 11.946], [1942.53, 11.931], [1942.62, 11.983], [1942.7, 11.986],
           [1942.88, 11.921], [1942.99, 12.123], [1943.08, 12.034], [1943.11, 12.007], [1943.19, 11.98], [1943.28, 12.113], [1943.36, 12.112], [1943.44, 11.947],
           [1943.52, 12.229], [1943.65, 12.186], [1943.9, 12.134], [1943.98, 12.196], [1944.05, 11.994], [1944.14, 12.119], [1944.21, 12.088], [1944.29, 12.106],
           [1944.37, 12.033], [1944.48, 12.056], [1944.54, 12.078], [1944.64, 12.108], [1944.74, 12.071], [1944.88, 12.016], [1944.97, 11.96], [1945.06, 11.995],
           [1945.1, 11.984], [1945.21, 11.931], [1945.28, 12.149], [1945.37, 12.306], [1945.44, 12.357], [1945.54, 12.479], [1945.62, 12.202], [1945.69, 12.115],
           [1945.79, 12.205], [1945.87, 12.053], [1945.99, 12.194], [1946.04, 12.223], [1946.15, 12.241], [1946.23, 12.155], [1946.31, 12.111], [1946.4, 12.106],
           [1946.47, 12.099], [1946.52, 12.294], [1946.63, 12.175], [1946.67, 12.155], [1946.81, 12.436], [1946.83, 12.202], [1946.98, 12.099], [1947.06, 12.11],
           [1947.12, 12.148], [1947.23, 12.08], [1947.29, 12.154], [1947.38, 12.094], [1947.46, 12.158], [1947.54, 12.171], [1947.62, 12.095], [1947.7, 11.985],
           [1947.78, 11.971], [1947.88, 12.111], [1947.96, 12.221], [1948.01, 12.307], [1948.12, 12.308], [1948.22, 12.24], [1948.27, 12.172], [1948.36, 12.216],
           [1948.45, 12.168], [1948.53, 12.222], [1948.61, 12.446], [1948.7, 12.383], [1948.81, 12.163], [1948.9, 12.221], [1948.99, 12.085], [1949.06, 11.908],
           [1949.14, 12.112], [1949.24, 12.065], [1949.27, 12.081], [1949.34, 12.11], [1949.46, 12.069], [1949.55, 12.117], [1949.63, 12.137], [1949.72, 12.3],
           [1949.81, 11.908], [1949.92, 11.991], [1949.98, 12.04], [1950.06, 12.019], [1950.14, 12.119], [1950.23, 12.021], [1950.3, 11.992], [1950.38, 11.961],
           [1950.44, 12.079], [1950.53, 12.057], [1950.58, 11.981], [1950.69, 12.197], [1950.8, 12.232], [1951.05, 12.005], [1951.16, 12.029], [1951.24, 12.101],
           [1951.53, 12.072], [1951.91, 12.283], [1952.16, 12.41], [1952.21, 12.323], [1952.3, 12.309], [1952.97, 13.516], [1953.06, 14.035], [1953.13, 13.395],
           [1970.4, 13.748], [1970.42, 13.984], [1970.58, 13.921], [1970.59, 13.967], [1970.67, 14.012], [1970.75, 13.858], [1970.88, 14.082], [1971.13, 14.183],
           [1971.23, 13.814], [1971.32, 14.011], [1971.41, 13.788], [1971.46, 14.044], [1971.55, 14.053], [1971.61, 13.864], [1971.97, 14.213], [1972.11, 14.13],
           [1972.61, 13.838], [1972.68, 13.776], [1972.85, 13.971], [1978.29, 14.202], [1978.51, 13.857], [1979.07, 13.903], [1979.4, 14.094], [1981.12, 14.193],
           [1981.19, 13.987], [1981.26, 14.149], [1981.37, 14.075], [1981.98, 13.901], [1982.07, 14.238], [1982.23, 14.256], [1982.3, 14.246], [1982.46, 14.225],
           [1982.56, 14.255], [1982.95, 14.193], [1983.14, 14.037], [1983.19, 14.053], [1983.27, 14.296], [1983.42, 13.922], [1983.85, 14.013], [1983.99, 14.093],
           [1984.05, 14.105], [1984.12, 13.964], [1984.29, 14.344], [1984.45, 14.146], [1984.51, 14.039], [1984.65, 13.512], [1984.82, 13.655], [1985.13, 14.11],
           [1985.23, 14.184], [1985.31, 14.088], [1985.39, 14.164], [1985.45, 13.873], [1985.55, 14.249], [1985.62, 14.113], [1985.7, 14.369], [1986.1, 14.186],
           [1986.21, 14.111], [1986.29, 14.264], [1986.37, 13.807], [1986.45, 14.338], [1986.65, 14.307], [1986.73, 13.565], [1987, 14.334], [1987.16, 13.954],
           [1987.18, 13.952], [1987.33, 13.924], [1987.33, 14.292], [1987.46, 13.854], [1987.57, 14.154], [1987.82, 14.109], [1988.07, 14], [1988.22, 14.388],
           [1988.29, 13.918], [1988.39, 14.364], [1988.46, 13.691], [1988.55, 13.763], [1988.67, 13.92], [1988.93, 13.204], [1989.11, 13.466], [1989.25, 13.991],
           [1989.5, 13.972], [1989.68, 14.238]]
reproduce:
  command: "python3 findings/code/glass-ib-visible-1905-1952/analyze.py"
  files:
    - path: findings/code/glass-ib-visible-1905-1952/chart.csv
      label: The numbers in the chart
    - path: findings/code/glass-ib-visible-1905-1952/analyze.py
      label: "Brightness of each state, and the chart data"
    - path: findings/code/glass-ib-visible-1905-1952/harvard_plates.csv
      label: "All 3,104 Harvard plate measurements"
    - path: findings/code/glass-ib-visible-1905-1952/second_measurement.csv
      label: "Second measurement of 166 plate images with separate code"
    - path: findings/code/glass-ib-visible-1905-1952/comparison_stars.csv
      label: "Sixteen comparison stars in the same three periods"
  repo: null
  data_inputs: "DASCH DR7 light curves and plate cutouts (APASS calibration), Gaia DR4 epoch photometry, ASAS, ASAS-SN, NEOWISE, TESS, SPHEREx"
credit:
  observed_by: "Harvard College Observatory plates, digitised by DASCH. Modern data: ASAS, ASAS-SN, Gaia DR4, NEOWISE, TESS, SPHEREx"
  measured_by: "Analysis largely by Claude (Anthropic), directed by Naelis; not checked by a professional astronomer"
  found_by: "The 1905 to 1952 bright state: Claude (Anthropic), directed by Naelis. Earlier work on this star: Chelli 1988, Feigelson & Kriss 1989, Koresko 1997, Carpenter 2002, Luhman 2004, Kruger 2013, Schmidt 2013, Zhang 2023"
data:
  survey: "DASCH"
  release: "DR7"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: ["Skydex", "arXiv", "GCVS", "VSX", "web search"]
  result: "No earlier report of the 1905 to 1952 state found. SIMBAD and ADS could not be searched. The 2002 to 2004 appearance was published by Kruger et al. 2013."
reported_to: "not yet"
---

## Plain-language summary

Glass Ib is a young star about 600 light-years away that is normally buried in dust. Harvard's old photographs show it was in plain view for about 46 years, from late 1905 to spring 1952. By January 1953 it was hidden again.

## Introduction

Some young double stars have one partner that is faint in visible light but bright in infrared, called an infrared companion. In 1997, [Koresko and colleagues](https://ui.adsabs.harvard.edu/abs/1997ApJ...480..741K) suggested these are ordinary young stars passing through a temporary dusty phase. Glass Ib is one of the classic examples. Its steady neighbour, Glass Ia, sits 2.4 arcseconds away.

## Methods

We found it while looking for young stars that fade or reappear over decades. We used the digitised Harvard plates (DASCH), which show the two stars as one point of light, and measured 166 plate images a second time with separate code. Sixteen comparison stars checked that the change was not caused by the plates. The chart shows the middle value for each month with data, without 18 poor measurements that came out far too bright.

## Results

- **1893 to mid-1905:** mostly faint, at blue magnitude 14.4. It was briefly seen bright in June and July 1896 and in July 1899.
- **December 1905 to April 1952:** bright, at 12.05, from 2,803 measurements. There was a partial fade around 1932.
- **January 1953 to 1989:** faint again, at 14.0. There are no usable plates from 1954 to 1969.

When the pair is bright, its light is centred about 1 arcsecond closer to Glass Ib than when it is faint. That points to Glass Ib as the star that changed.

Glass Ib also came into view in 2002 to 2004, as [Kruger and colleagues](https://arxiv.org/abs/1306.5826) reported in 2013. Gaia and ASAS-SN show it again from 2015 to 2017, and we found no published report of that. It was still faint in September 2026.

## Discussion

Dust in the star's own disc is the likeliest cause, but we have not proved it. Its infrared glow dropped while it was visible in 2015 to 2017, which fits hot dust near the star clearing. The visible spells follow no regular pattern.

We could not search the SIMBAD or ADS databases, so an older report may exist. Plates from other observatories could show what happened between 1954 and 1969.
