"""Check the combinatorial ingredient of the exact cycle tradeoff envelope.

All ternary difference patterns on cycles of size 3 through 9 are enumerated.
Only integer arithmetic is used for the combinatorial certificate. The
closed-form spectral/optimization proof is in CYCLE_TRADEOFF.md.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parent


def main():
    checks=[]
    for n in range(3,10):
        minima={}
        count=0
        for s in itertools.product([-1,0,1],repeat=n):
            support=sum(v!=0 for v in s)
            if support==0:continue
            edge_sum=sum(s[i]*s[(i+1)%n] for i in range(n))
            minima[support]=min(minima.get(support,n+1),edge_sum)
            count+=1
        expected={r:-(r-1) for r in range(1,n)}
        expected[n]=-(n-2) if n%2 else -n
        assert minima==expected
        assert count==3**n-1
        gmax=2*(1+1/math.cos(math.pi/n)) if n%2 else 4.0
        at_max=((4*n-6-(n-2)*gmax)/n if n%2 else 0.0)
        checks.append({"n":n,"difference_patterns":count,"min_edge_sum_by_support":minima,
                       "maximum_cat_coefficient":gmax,"best_worst_pair_rate_at_cat_max":at_max})
    result={"status":"Exact combinatorial checks of finite rings; no physical outcome-selection claim.",
            "assumptions":"Equal nonzero transverse field magnitude, covariance trace 1, covariance allowed on cycle edges only, g=opposite-cat dissipative coefficient >=2.",
            "odd_cycle_envelope":"max_C Gamma_min(C) at fixed g = min(2/n, (4*n-6-(n-2)*g)/n); 2<=g<=2*(1+sec(pi/n)).",
            "even_cycle_envelope":"max_C Gamma_min(C) at fixed g = min(2/n,4-g); 2<=g<=4.",
            "checks":checks}
    (ROOT/"cycle_tradeoff_results.json").write_text(json.dumps(result,indent=2)+"\n")

    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
    fig,axes=plt.subplots(1,2,figsize=(11.5,4.7),constrained_layout=True)
    names=["Independent\nsite noise","Independent\nedge sources","Cat-optimized\ncycle covariance"]
    colors=["#486581","#2a9d8f","#d17a22"]
    values=[[1,2,math.sqrt(5)],[1,1,7-3*math.sqrt(5)]]
    for ax,vals,title in zip(axes,values,["Specified opposite-record coherence","Slowest pair among all 32 records"]):
        bars=ax.bar(range(3),vals,color=colors,width=.65)
        ax.set_xticks(range(3),names,fontsize=9)
        ax.set_title(title,fontsize=12,pad=12)
        ax.axhline(1,color="0.5",ls="--",lw=1)
        ax.set_ylabel("Noise-only dephasing rate / independent baseline")
        ax.set_ylim(0,max(vals)*1.25)
        for bar,value in zip(bars,vals):
            ax.text(bar.get_x()+bar.get_width()/2,value+.03,f"{value:.3f}×",ha="center",va="bottom")
        ax.grid(axis="y",alpha=.15)
        ax.set_axisbelow(True)
    fig.suptitle("Five-qubit model: optimizing one coherence can slow other records",fontsize=15)
    fig.savefig(ROOT/"measurement_tradeoff.png",dpi=180)
    print(json.dumps({"cycles_checked":[r['n'] for r in checks],
                      "total_ternary_patterns":sum(r['difference_patterns'] for r in checks),
                      "five_cycle_cat_gain_vs_edge_sources":math.sqrt(5)/2,
                      "five_cycle_worst_pair_vs_independent":7-3*math.sqrt(5)},indent=2))


if __name__=="__main__":
    main()
