#!/usr/bin/env python3
"""Nonseparable three-dimensional Bloch/Rayleigh-Ritz screening; not interval certified."""
from itertools import product
import numpy as np
import json
from pathlib import Path
from scipy.linalg import eigvalsh

def coeff(q,a,b,c):
    z=sum(v!=0 for v in q)
    if max(map(abs,q))>1:return 0.
    return [1.,a/6,b/12,c/8][z]

def screen(G,a,b,c,K,n):
    xyz=np.array(list(product(range(-K,K+1),repeat=3)))
    corners=[1+a*sum(x)/3+b*(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])/3+c*np.prod(x) for x in product((-1,1),repeat=3)]
    assert min(corners)>=-1e-14
    V=np.array([[coeff(p-q,a,b,c) for q in xyz] for p in xyz]); H=-V.copy(); idx=np.diag_indices_from(H)
    nsum=0.; lower=0.; h=G/n
    for k in product((np.arange(n)+.5)*h-G/2,repeat=3):
        H[idx]=np.sum((G*xyz+np.array(k))**2,axis=1)-1.
        ev=eigvalsh(H,subset_by_value=(-max(corners)-1,0),check_finite=False)
        nsum+=-sum(ev); lower+=np.maximum(0,-ev-h*h/4).sum()
    phi=2*np.pi*np.arange(64)/64; x,y,z=np.meshgrid(np.cos(phi),np.cos(phi),np.cos(phi),indexing='ij',sparse=True)
    U=np.maximum(0,1+a*(x+y+z)/3+b*(x*y+y*z+z*x)/3+c*x*y*z)
    denom=np.mean(U**2.5)/(15*np.pi**2); scale=(G/(2*np.pi))**3/n**3/denom
    return {'G':G,'a':a,'b':b,'c':c,'basis_K':K,'grid_n':n,'center_ratio':float(nsum*scale),'integrated_trial_ratio':float(lower*scale)}

def main():
    rows=[]
    profiles=[(0,b,0) for b in (-.7,.3,1.,2.5)]+[(0,0,c) for c in (.25,.6,.95)]+[(.3,.5,.15),(.4,-.2,.25),(.2,1.,.4)]
    for G in (.8,1.2,1.8,2.4,3.2):
        for a,b,c in profiles: rows.append(screen(G,a,b,c,2,6))
    best=sorted(rows,key=lambda x:x['integrated_trial_ratio'],reverse=True)[:3]
    refined=[screen(r['G'],r['a'],r['b'],r['c'],3,9) for r in best]
    Path(__file__).with_name('periodic_results.json').write_text(json.dumps({'screen':rows,'refined':refined},indent=2)+'\n')
    print(f'{len(rows)} profiles screened; {len(refined)} refined.')
    print('Highest midpoint estimate:',max(rows+refined,key=lambda x:x['center_ratio']))
    print('Highest integrated trial estimate:',max(rows+refined,key=lambda x:x['integrated_trial_ratio']))
if __name__=='__main__':main()
