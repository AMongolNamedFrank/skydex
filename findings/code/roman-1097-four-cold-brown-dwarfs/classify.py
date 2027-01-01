"""Compare the measured colors with known brown dwarfs and print type, distance and color for each object."""
import csv,os,math,statistics as st
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
T=R('reference_colors.csv');M={}
for r in R('measurements.csv'):M.setdefault(r['name'],{}).setdefault(r['filter'],[]).append((float(r['flux_njy']),float(r['error_njy'])))
out=[]
for n,m in M.items():
    mag={};err={}
    for f,v in m.items():
        x=st.median(a for a,b in v);mag[f]=31.4-2.5*math.log10(x);s=max(st.median(b for a,b in v)/len(v)**.5,(st.stdev([a for a,b in v])/len(v)**.5 if len(v)>1 else 0))/x;err[f]=math.hypot(1.086*s,.04)
    P=[('F106','F129'),('F129','F158'),('F158','F184')] if 'F129' in mag else [('F106','F158'),('F158','F184')];fit=[]
    for t in T:
        ref={'F106':float(t['F106-F129']),'F129':0.,'F158':-float(t['F129-F158'])};ref['F184']=ref['F158']-float(t['F158-F184'])
        # best common brightness offset, then chi-squared over the filters
        k=list(mag);w=[1/err[f]**2 for f in k];o=sum(a*(mag[f]-ref[f]) for a,f in zip(w,k))/sum(w);fit.append((sum(a*(mag[f]-ref[f]-o)**2 for a,f in zip(w,k)),t['spt'],o,t['M_F129']))
    fit.sort(key=lambda a:a[0]);b=fit[0];print(n,{f:'%.2f+-%.2f'%(mag[f],err[f]) for f in sorted(mag)})
    for c,s,o,a in fit[:3]:print('   type',s,'misfit %.1f with %d free colors'%(c,len(mag)-1),'' if a=='nan' else 'distance about %.0f parsecs'%(10**((o-float(a)+5)/5)))
    print('   best type warmer than T0: misfit %.0f'%min(f[0] for f in fit if f[1][0]!='T'))
    out.append((n,b[1]+' (candidate)',round(mag['F158']-mag['F184'],3),round(mag['F106']-mag['F158'],3)))
with open(H+'/chart.csv','w') as g:
    g.write('name,group,f158_minus_f184,f106_minus_f158\n')
    for t in T:g.write('%s,%s,%s,%.3f\n'%(t['spt'],'known red dwarfs (M)' if t['spt'][0]=='M' else 'known brown dwarfs (L)' if t['spt'][0]=='L' else 'known cold brown dwarfs (T)',t['F158-F184'],float(t['F106-F129'])+float(t['F129-F158'])))
    for o in out:g.write('%s,the four candidates,%s,%s\n'%(o[0],o[2],o[3]))
