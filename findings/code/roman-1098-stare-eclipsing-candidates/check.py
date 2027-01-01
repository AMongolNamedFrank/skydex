"""Recompute every dip from the light curves and print a summary of the catalogue."""
import csv,os,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
L=collections.defaultdict(list)
for r in R('light_curves.csv'):L[r['id']].append((float(r['mjd_utc_mid']),float(r['flux_psf']),float(r['flux_aper04'] or 'nan'),float(r['error'])))
C=R('catalog.csv');print(len(C),'stars;',dict(collections.Counter(r['evidence'] for r in C)),';',sum(1 for r in C if r['period_h']),'with a period;',sum(1 for r in C if r['gaia_dr4']),'in Gaia DR4')
print('F129 AB',min(float(r['f129_ab']) for r in C),'to',max(float(r['f129_ab']) for r in C),'; deepest dips',min(float(r['deepest']) for r in C),'to',max(float(r['deepest']) for r in C))
print('id, mid MJD, depth in table, lowest point PSF, lowest point aperture, points below 3 sigma')
for d in R('dips.csv'):
    m=float(d['mid_mjd_utc']);h=float(d['length_h'])/48+.004;w=[q for q in L[d['id']] if abs(q[0]-m)<h];lo=min(w,key=lambda q:q[1]);print(d['id'],d['mid_mjd_utc'],d['depth'],round(1-lo[1],3),round(1-lo[2],3),sum(q[1]<1-3*q[3] for q in w))
