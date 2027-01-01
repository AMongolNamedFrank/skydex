"""Recompute the peak and shape of every flare from the light curves."""
import csv,os,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
L=collections.defaultdict(list)
for r in R('light_curves.csv'):L[r['id']].append((float(r['mjd_utc_mid']),float(r['flux_psf']),float(r['flux_aper04'] or 'nan')))
C=R('catalog.csv');print(len(C),'stars;',sum(r['cut_by_gap']=='True' for r in C),'flares cut by a gap;',sum(1 for r in C if r['gaia_dr4']),'in Gaia DR4; F129 AB',min(float(r['f129_ab']) for r in C),'to',max(float(r['f129_ab']) for r in C))
print('id, peak MJD, rise in table (%), rise PSF (%), rise aperture (%), minutes at more than half of the peak')
for r in C:
    p=float(r['peak_mjd_utc']);q=L[r['id']];near=[x for x in q if abs(x[0]-p)<4/24];b=st.median(x[1] for x in near);b2=st.median(x[2] for x in near if x[2]==x[2]);k=min(q,key=lambda x:abs(x[0]-p));half=[x[0] for x in q if abs(x[0]-p)<.06 and x[1]/b-1>(k[1]/b-1)/2]
    print(r['id'],r['peak_mjd_utc'],r['peak_rise_percent'],round(100*(k[1]/b-1),1),round(100*(k[2]/b2-1),1),round((max(half)-min(half))*1440+4.7))
