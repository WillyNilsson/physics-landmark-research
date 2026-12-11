"""Descriptive reanalysis of public mean curves, not a significance test.

No trajectory-level errors are supplied with these figure files, so we do not
bootstrap the time points or assign p-values. The baseline and each perturbed
curve use the same observable-specific inverse. We compare three inferred
clocks at exactly the same reported simulation time.
"""
from __future__ import annotations

import json
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parent
PROBES = {"a":0.15,"b":0.2,"c":0.3}


def decreasing_pava(y):
    # Equal weight pool-adjacent-violators. This is a declared monotonic
    # regularization, NOT an estimate of statistical error.
    levels, weights, starts, ends = [], [], [], []
    for i,value in enumerate(y):
        levels.append(float(value));weights.append(1);starts.append(i);ends.append(i+1)
        while len(levels)>1 and levels[-2]<levels[-1]:
            v=(levels[-2]*weights[-2]+levels[-1]*weights[-1])/(weights[-2]+weights[-1])
            w=weights[-2]+weights[-1]
            end=ends[-1]
            levels[-2:]=[v];weights[-2:]=[w];ends[-2:]=[end];starts.pop()
    result=np.empty(len(y))
    for v,s,e in zip(levels,starts,ends):result[s:e]=v
    return result


def interpolators(t, y, method):
    take=t>0
    z=np.log10(t[take]);raw=y[take];smooth=decreasing_pava(raw)
    # A PAVA plateau is represented by its mean log time for the inverse.
    vals, inv = np.unique(smooth,return_inverse=True)
    zs=np.array([z[inv==i].mean() for i in range(len(vals))])
    if method=="pchip":
        forward=PchipInterpolator(z,smooth,extrapolate=False)
        reverse=PchipInterpolator(vals,zs,extrapolate=False)
    else:
        forward=lambda zz:np.interp(zz,z,smooth,left=np.nan,right=np.nan)
        reverse=lambda yy:np.interp(yy,vals,zs,left=np.nan,right=np.nan)
    return forward,reverse,{"largest_pava_correction":float(np.max(np.abs(smooth-raw))),
                           "min_overlap":float(min(vals)),"max_overlap":float(max(vals))}


def run(method):
    curves={}
    for path in sorted((ROOT/"published_data"/"fig3").glob("*.txt")):
        match=re.fullmatch(r"fig3([abc])_ps(.+)\.txt",path.name)
        if match:
            curves[(match[1],float(match[2]))]=np.loadtxt(path)
    rates=sorted({p for _,p in curves})
    fits={k:interpolators(v[:,0],v[:,1],method) for k,v in curves.items()}
    records=[]
    plot_data=[]
    # The same late-relaxation interval is fixed in advance for every rate.
    overlap_grid=np.linspace(0.20,0.60,81)
    for rate in rates:
        if rate==0:continue
        physical_logtime=fits[("c",rate)][1](overlap_grid)
        clocks=[]
        observations=[]
        for probe in PROBES:
            y=fits[(probe,rate)][0](physical_logtime)
            observations.append(y)
            clocks.append(fits[(probe,0.0)][1](y))
        clocks=np.array(clocks);observations=np.array(observations)
        keep=np.all(np.isfinite(clocks),axis=0)&np.isfinite(physical_logtime)
        z=clocks[:,keep];obs=observations[:,keep]
        spread=np.ptp(z,axis=0)
        residual=np.array([fits[(probe,0.0)][0](z[2])-obs[j]
                           for j,probe in enumerate(PROBES)])
        row={"swap_probability":rate,"grid_points":int(keep.sum()),
             "reference_probe_overlap_window":[0.20,0.60],
             "median_max_to_min_clock_ratio":float(np.median(10**spread)),
             "p95_max_to_min_clock_ratio":float(np.percentile(10**spread,95)),
             "max_to_min_clock_ratio":float(np.max(10**spread)),
             "rms_overlap_residual_using_probe_03_clock":float(np.sqrt(np.mean(residual[:2]**2))),
             "max_abs_overlap_residual_using_probe_03_clock":float(np.max(np.abs(residual[:2]))),
             "median_acceleration_probe_03":float(np.median(10**(z[2]-physical_logtime[keep])))}
        records.append(row)
        plot_data.append((rate,overlap_grid[keep],z-z[2],residual))
    return records,plot_data,{f"{probe}:{rate}":v[2] for (probe,rate),v in fits.items()}


def main():
    pchip,plot_data,diagnostics=run("pchip")
    linear,_,_=run("linear")
    output={"status":"Descriptive replication / diagnostic only; not a new physical resolution.",
            "source":"Ghimenti et al. public Figure 3 means; DOI 10.1073/pnas.2520818123",
            "probes_in_mean_diameter_units":PROBES,
            "procedure":"Equal-weight decreasing PAVA, interpolation in log10(time), observable-specific baseline inversions at the same reported simulation time.",
            "limitations":["No independent trajectories or standard errors: no significance level is assigned.",
                           "An exact common clock for all times is stronger than the authors' asymptotic slow-sector conjecture.",
                           "Finite rate, density, probe and time coverage cannot decide an asymptotic glass theory.",
                           "Top-hat collective overlaps are not automatically positive-weight autocorrelations; the resolvent theorem is not applied to these data."],
            "pchip":pchip,"linear_sensitivity":linear,"regularization":diagnostics}
    (ROOT/"published_clock_results.json").write_text(json.dumps(output,indent=2)+"\n")
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
    fig,axes=plt.subplots(1,2,figsize=(11.8,4.7),constrained_layout=True)
    for rate,q,clockdiff,residual in plot_data:
        if rate not in [1e-4,1e-3,0.1]:continue
        axes[0].plot(q,clockdiff[0],label=f"swap p = {rate:g}")
        axes[1].plot(q,residual[0],label=f"swap p = {rate:g}")
    axes[0].axhline(0,color="0.5",lw=0.8)
    axes[1].axhline(0,color="0.5",lw=0.8)
    axes[0].set_ylabel("log₁₀ clock difference: probe 0.15 versus 0.30")
    axes[1].set_ylabel("Overlap residual at probe 0.15")
    for ax in axes:
        ax.set_xlabel("Overlap at probe 0.30")
        ax.grid(alpha=0.2)
        ax.legend(frameon=False,fontsize=9)
    fig.suptitle("Published glass simulation means: a common clock is approximate",fontsize=15)
    fig.savefig(ROOT/"published_clock_diagnostic.png",dpi=180)
    print(json.dumps({"pchip":pchip,"linear_sensitivity":linear},indent=2))


if __name__=="__main__":
    main()
