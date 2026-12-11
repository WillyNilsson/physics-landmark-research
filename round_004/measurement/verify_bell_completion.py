#!/usr/bin/env python3
"""Finite Bell-ontology completion and an autonomous programmed apparatus.

The jump law and equivariance are established Bell-type theory, not a new
collapse proposal.  This file tests their application without selecting a
measurement-specific noise operator.  hbar=1 throughout the numerical work.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import lil_matrix

ROOT=Path(__file__).resolve().parent
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
HAD=(X+Z)/np.sqrt(2)


def embed(op, site, count):
    result=np.array([[1.+0j]])
    for j in range(count):
        result=np.kron(result,op if j==site else I)
    return result


def bit(index, site, count):
    return (index>>(count-1-site))&1


def controlled_gate(op, control, target, count):
    pc0=(I+Z)/2
    pc1=(I-Z)/2
    return embed(pc0,control,count)+embed(pc1,control,count)@embed(op,target,count)


def current(h, psi):
    return 2*np.imag(psi.conj()[:,None]*h*psi[None,:])


def generic_family_checks():
    rng=np.random.default_rng(20261212)
    records=[]
    for count in [2,3,4,5]:
        xs=[embed(X,j,count) for j in range(count)]
        ys=[embed(Y,j,count) for j in range(count)]
        zs=[embed(Z,j,count) for j in range(count)]
        h=sum((.4+.11*j)*xs[j]+(.17-.03*j)*ys[j]+(.2+.09*j)*zs[j]
              for j in range(count))
        h+=sum((.31+.02*j)*zs[j]@zs[j+1]+.13*xs[j]@ys[j+1]
               for j in range(count-1))
        dim=2**count
        initial=rng.normal(size=dim)+1j*rng.normal(size=dim)
        initial/=np.linalg.norm(initial)
        ev,uv=np.linalg.eigh(h)
        spectral_initial=abs(uv.conj().T@initial)**2
        max_flow=0.;max_antisym=0.;max_spectrum=0.;max_energy=0.
        max_jump_flux=0.
        energy=float(np.vdot(initial,h@initial).real)
        bound=float(np.linalg.norm(h-np.diag(np.diag(h))))
        for t in np.linspace(0,3.7,101):
            psi=uv@(np.exp(-1j*ev*t)*(uv.conj().T@initial))
            j=current(h,psi)
            derivative=2*np.real(psi.conj()*(-1j*h@psi))
            max_flow=max(max_flow,float(np.max(abs(j.sum(axis=1)-derivative))))
            max_antisym=max(max_antisym,float(np.max(abs(j+j.T))))
            max_spectrum=max(max_spectrum,float(np.max(abs(abs(uv.conj().T@psi)**2-spectral_initial))))
            max_energy=max(max_energy,abs(float(np.vdot(psi,h@psi).real)-energy))
            flux=float(np.maximum(j,0).sum())
            assert flux<=bound+1e-12
            max_jump_flux=max(max_jump_flux,flux)
        assert max(max_flow,max_antisym,max_spectrum,max_energy)<2e-12
        # Local Hamiltonian matrix elements only connect one site or adjacent pairs.
        for row,col in zip(*np.where(abs(h)>1e-12)):
            changed=[k for k in range(count) if bit(row,k,count)!=bit(col,k,count)]
            assert len(changed)<=2
            if len(changed)==2:
                assert changed[1]-changed[0]==1
        records.append({'sites':count,'dimension':dim,'continuity_error':max_flow,
                        'current_antisymmetry_error':max_antisym,
                        'energy_distribution_error':max_spectrum,
                        'mean_energy_error':max_energy,
                        'maximum_equilibrium_jump_flux':max_jump_flux,
                        'frobenius_jump_flux_bound':bound})
    # A real stationary eigenstate has zero currents: equivariance is no attractor.
    h=X+.7*Z
    _,vec=np.linalg.eigh(h)
    assert np.max(abs(current(h,vec[:,0])))<1e-15
    # True zero-amplitude components carry no instantaneous probability flux.
    nodal=np.array([1.,0.],dtype=complex)
    assert np.max(abs(current(X,nodal)))==0.
    return {'interacting_chains':records,
            'real_stationary_state_has_zero_rates':True,
            'zero_amplitude_instantaneous_flux_is_zero':True}


class ProgrammedApparatus:
    """One fixed Hamiltonian; the initial program bit selects Z or X readout.

    Register order: program, system, pointer, redundant memory bits.
    Clock occupies one of K+1 cells. All ontic coordinates are fixed occupation
    coordinates (a register bit can be represented by two cells with one particle).
    """
    def __init__(self, memories=2, frequency=1.):
        self.count=3+memories
        self.dim=2**self.count
        self.frequency=frequency
        rotation=controlled_gate(HAD,0,1,self.count)
        self.gates=[rotation,controlled_gate(X,1,2,self.count),rotation]
        self.gates += [controlled_gate(X,2,j,self.count) for j in range(3,self.count)]
        self.k=len(self.gates)
        self.cumulative=[np.eye(self.dim,dtype=complex)]
        for u in self.gates:
            self.cumulative.append(u@self.cumulative[-1])
        n=(self.k+1)*self.dim
        h=lil_matrix((n,n),dtype=complex)
        for c,u in enumerate(self.gates):
            coupling=frequency*.5*np.sqrt((c+1)*(self.k-c))
            h[(c+1)*self.dim:(c+2)*self.dim,c*self.dim:(c+1)*self.dim]=coupling*u
            h[c*self.dim:(c+1)*self.dim,(c+1)*self.dim:(c+2)*self.dim]=coupling*u.conj().T
        self.h=h.tocsr()
        hc=np.zeros((self.k+1,self.k+1))
        for c in range(self.k):
            hc[c,c+1]=hc[c+1,c]=frequency*.5*np.sqrt((c+1)*(self.k-c))
        self.clock_eigenvalues,self.clock_eigenvectors=np.linalg.eigh(hc)
        self.final_time=np.pi/frequency

    def register_input(self, setting, qubit):
        ket=np.zeros(self.dim,dtype=complex)
        for s in [0,1]:
            index=(setting<<(self.count-1))+(s<<(self.count-2))
            ket[index]=qubit[s]
        return ket

    def history(self, initial):
        return np.array([v@initial for v in self.cumulative])

    def state(self,t,history):
        theta=self.frequency*t/2
        amplitude=np.array([np.sqrt(math.comb(self.k,c))
                            *np.cos(theta)**(self.k-c)*(-1j*np.sin(theta))**c
                            for c in range(self.k+1)])
        return (amplitude[:,None]*history).reshape(-1)

    def jump_coefficients(self,history):
        """Rates from (c,r) are forward* tan(t/2)+backward*cot(t/2).

        Analytically integrated hazards avoid an Euler approximation near nodes.
        """
        forward={};backward={}
        for c,u in enumerate(self.gates):
            weight=np.real(history[c+1].conj()[:,None]*u*history[c][None,:])
            for r in range(self.dim):
                den=abs(history[c,r])**2
                if den>1e-26:
                    vals=self.frequency*(self.k-c)*np.maximum(weight[:,r],0)/den
                    idx=np.where(vals>1e-13)[0]
                    forward[(c,r)]=[(c+1,int(j),float(vals[j])) for j in idx]
                den_next=abs(history[c+1,r])**2
                if den_next>1e-26:
                    vals=self.frequency*(c+1)*np.maximum(-weight[r,:],0)/den_next
                    idx=np.where(vals>1e-13)[0]
                    backward[(c+1,r)]=[(c,int(j),float(vals[j])) for j in idx]
        return forward,backward

    def simulate(self,initial,history,rng,shots=1200):
        forward,backward=self.jump_coefficients(history)
        initial_probability=abs(initial)**2
        positive=np.flatnonzero(initial_probability>1e-26)
        initial_weights=initial_probability[positive]
        initial_weights/=initial_weights.sum()
        outcomes=[];events=[];backward_events=0;examples=[]
        for shot in range(shots):
            c=0;r=int(rng.choice(positive,p=initial_weights));t=0.;path=[(t,c,r)]
            number=0
            while c<self.k:
                f=forward.get((c,r),[]);b=backward.get((c,r),[])
                a=sum(x[2] for x in f);d=sum(x[2] for x in b)
                assert a>0,('unreachable nonfinal trap',c,r)
                threshold=rng.exponential()
                theta0=self.frequency*t/2
                logcos0=np.log(np.cos(theta0))
                logsin0=np.log(np.sin(theta0)) if d>0 else 0.
                def hazard(end):
                    theta=self.frequency*end/2
                    value=-2*a/self.frequency*(np.log(np.cos(theta))-logcos0)
                    if d>0:
                        value+=2*d/self.frequency*(np.log(np.sin(theta))-logsin0)
                    return value-threshold
                end=self.final_time-1e-13
                assert hazard(end)>0
                t=brentq(hazard,t,end,xtol=2e-14)
                tan=np.tan(self.frequency*t/2)
                destinations=f+b
                weights=np.array([x[2]*tan for x in f]+[x[2]/tan for x in b])
                pick=int(rng.choice(len(weights),p=weights/weights.sum()))
                nc,nr,_=destinations[pick]
                backward_events+=int(nc<c)
                c,r=nc,nr;number+=1;path.append((t,c,r))
                assert number<1000
            record=bit(r,2,self.count)
            assert all(bit(r,j,self.count)==record for j in range(3,self.count))
            outcomes.append(record);events.append(number)
            if shot<2:
                examples.append([{'t':round(tt,9),'clock':cc,
                                  'register_bits':format(rr,f'0{self.count}b')}
                                 for tt,cc,rr in path])
        return {'shots':shots,'record_zero_frequency':float(1-np.mean(outcomes)),
                'mean_jump_count':float(np.mean(events)),'max_jump_count':int(max(events)),
                'backward_clock_jumps':backward_events,
                'record_disagreements':0,'example_paths':examples}


def apparatus_checks():
    apparatus=ProgrammedApparatus(memories=2)
    rng=np.random.default_rng(9412026)
    states={'zero':np.array([1.,0.]),'one':np.array([0.,1.]),
            'plus':np.array([1.,1.])/np.sqrt(2),
            'minus':np.array([1.,-1.])/np.sqrt(2),
            'real_generic':np.sqrt([.8,.2]),
            'complex_generic':np.array([np.cos(.61),np.exp(1.13j)*np.sin(.61)])}
    results=[]
    for setting in [0,1]:
        for name,state in states.items():
            initial=apparatus.register_input(setting,state)
            history=apparatus.history(initial)
            final=history[-1]
            expected=float(abs(state[0])**2 if setting==0 else abs(state.sum())**2/2)
            pzero=sum(abs(final[r])**2 for r in range(apparatus.dim)
                      if bit(r,2,apparatus.count)==0)
            assert abs(pzero-expected)<2e-14
            max_continuity=0.;max_energy=0.;max_norm=0.;max_h2=0.;max_spectrum=0.;max_schrodinger=0.
            initial_full=apparatus.state(0,history)
            initial_energy=np.vdot(initial_full,apparatus.h@initial_full).real
            initial_h2=np.linalg.norm(apparatus.h@initial_full)**2
            coo=apparatus.h.tocoo()
            for t in np.linspace(.001,apparatus.final_time-.001,61):
                psi=apparatus.state(t,history);hpsi=apparatus.h@psi
                edge_current=2*np.imag(psi[coo.row].conj()*coo.data*psi[coo.col])
                influx=np.bincount(coo.row,weights=edge_current,minlength=len(psi))
                derivative=2*np.real(psi.conj()*(-1j*hpsi))
                max_continuity=max(max_continuity,float(np.max(abs(influx-derivative))))
                max_energy=max(max_energy,abs(np.vdot(psi,hpsi).real-initial_energy))
                max_h2=max(max_h2,abs(np.linalg.norm(hpsi)**2-initial_h2))
                max_norm=max(max_norm,abs(np.vdot(psi,psi).real-1))
                blocks=psi.reshape(apparatus.k+1,apparatus.dim)
                unframed=np.array([v.conj().T@block for v,block in zip(apparatus.cumulative,blocks)])
                spectral_weights=np.sum(abs(apparatus.clock_eigenvectors.conj().T@unframed)**2,axis=1)
                spectral_initial=abs(apparatus.clock_eigenvectors[0,:])**2
                max_spectrum=max(max_spectrum,float(np.max(abs(spectral_weights-spectral_initial))))
                angle=apparatus.frequency*t/2
                logderivative=np.array([apparatus.frequency/2*(-(apparatus.k-c)*np.tan(angle)+c/np.tan(angle)) for c in range(apparatus.k+1)])
                dpsi=(logderivative[:,None]*blocks).reshape(-1)
                max_schrodinger=max(max_schrodinger,float(np.max(abs(1j*dpsi-hpsi))))
            assert max(max_continuity,max_energy,max_h2,max_norm,max_spectrum,max_schrodinger)<2e-12
            simulation=apparatus.simulate(initial,history,rng)
            sigma=np.sqrt(expected*(1-expected)/simulation['shots'])
            error=abs(simulation['record_zero_frequency']-expected)
            assert error<=6*sigma+1e-12
            results.append({'program':('Z' if setting==0 else 'X'),'input':name,
                            'exact_record_zero_probability':expected,
                            'absolute_sampling_error':error,'sampling_standard_error':sigma,
                            'current_continuity_error':max_continuity,
                            'energy_mean_error':max_energy,'energy_second_moment_error':max_h2,
                            'full_energy_distribution_error':max_spectrum,
                            'schrodinger_equation_error':max_schrodinger,
                            'state_normalization_error':max_norm,**simulation})
    return {'dimension':(apparatus.k+1)*apparatus.dim,
            'clock_cells':apparatus.k+1,'register_bits':apparatus.count,
            'fixed_hamiltonian_programs':2,'results':results,
            'scope':'exact final-time apparatus; finite clock later recurs'}


def energy_interpretation_check():
    h=X+.7*Z
    initial=np.array([1.,0.],dtype=complex)
    ev,uv=np.linalg.eigh(h)
    t=.83
    psi=uv@(np.exp(-1j*ev*t)*(uv.conj().T@initial))
    diagonal=float(np.vdot(psi,np.diag(np.diag(h))@psi).real)
    off_diagonal=float(np.vdot(psi,(h-np.diag(np.diag(h)))@psi).real)
    total=float(np.vdot(psi,h@psi).real)
    assert abs(total-.7)<1e-14
    assert abs(diagonal-.7)>.1
    return {'time':t,'conserved_quantum_mean':total,
            'mean_diagonal_configuration_energy':diagonal,
            'off_diagonal_energy_contribution':off_diagonal,
            'configuration_diagonal_energies':[.7,-.7],
            'warning':'configuration-diagonal energy is not the conserved total Hamiltonian'}


def main():
    result={'status':'all checks passed',
            'novelty':'Bell jump ontology and quantum equilibrium are established theory',
            'generic_family':generic_family_checks(),
            'programmed_apparatus':apparatus_checks(),
            'energy_interpretation':energy_interpretation_check()}
    (ROOT/'BELL_RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
    rows=result['programmed_apparatus']['results']
    print(json.dumps({'status':result['status'],'independent_interacting_chain_sizes':4,
                      'same_H_programmed_cases':len(rows),'sampled_trajectories':sum(v['shots'] for v in rows),
                      'backward_clock_jumps':sum(v['backward_clock_jumps'] for v in rows),
                      'maximum_sampling_standard_deviations':max(v['absolute_sampling_error']/v['sampling_standard_error'] if v['sampling_standard_error']>0 else 0 for v in rows)},indent=2))


if __name__=='__main__':
    main()
