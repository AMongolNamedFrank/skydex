import json,os,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1]; p=json.load(open("products.json")); want=[]
for k,v in p.items():
    for q in v:
        f=q["productFilename"]
        if f.endswith("_cal.fits") and ("o006" not in k or "nrs2" in f):
            want.append((("nrs1" in f)*3+(0 if "o001" in k else 1 if "o005" in k else 2),f,q["dataURI"],q["size"]))
def get(w):
    _,f,u,s=w; o=f"{C}/cal/{f}"
    for t in range(4):
        if os.path.exists(o) and os.path.getsize(o)==s: return
        try:
            urllib.request.urlretrieve("https://mast.stsci.edu/api/v0.1/Download/file?uri="+u,o+".part"); os.rename(o+".part",o); print(f,os.path.getsize(o)==s,flush=True)
        except Exception as e: print(f,e,flush=True)
os.makedirs(C+"/cal",exist_ok=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(get,sorted(want)))
print("DONE",flush=True)
