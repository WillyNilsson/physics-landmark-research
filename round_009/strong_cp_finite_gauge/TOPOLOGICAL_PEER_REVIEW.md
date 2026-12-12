# Independent review of the first-radiative-order topological audit

Reviewer: ChatGPT worker assigned finite-gauge matching, separate from the root worker deriving the direct topological result. This is internal computational review, not external expert acceptance.

Reviewed `../strong_cp_topological/verify_first_radiative_order.py` on 2026-12-12 and reran the program successfully. The numerical and exact assertions passed. The earlier `../../round_005/strong_cp_uv_loops/ONE_LOOP_CLOSURE.md` already establishes a first-radiative-order direct-theta zero, including real kinetic mixing. The present root work is a transfer and explicit finite-mode audit under the changed neutral-SM gauging, not a newly closed perturbative order.

## Checked

- The neutral scalar factors Im(C_ij C_ji) vanish for real or purely imaginary CP-prime vertices. The scalar extraction from the previously audited Weyl matrices uses the correct conjugation.
- The two charged real fields give the negative real product -|V_ia|² m_i m_a/v². An arbitrary real rotation of those two components preserves the real product. The generic charged one-exchange coupling audit is therefore not a unitary-CKM assumption.
- `ZeroMixingModel` already scales lambdaD and lambdaE by delta. The root's scalar derivatives correctly use those scaled values, and explicitly scale the originally unit F/eta Yukawas. This differs in implementation from the finite-gauge worker's bare `Model` constructor but agrees in normalization.
- The actual neutral scalar Hessian is block diagonal under the declared CP-prime parity, including a real hypercharge/new kinetic-mixing stress case. It retains all finite-gauge Goldstones.
- Neutral gauge vertices use real left/right singular vectors and the actual canonical gauge mixing. Charged gauge vertices use the g2/2 normalization for two real W fields and their Hermitian reversed endpoints. The checked LL, LR, RL and RR pair products are real.
- The full down-plus-exotic colored determinant is proportional to |X|². The E block must be retained for that tadpole/phase statement; the verifier retains it.
- Literal rounded up-sector input is diagonalized again rather than relabeled as an exactly orthogonal nominal rotation.

No code defect was identified in the pair-factor or physical-mode audit. The proof should explicitly cover the disconnected colored-loop placement: a scalar joining two colored loops leaves a tadpole when no gluons attach to one loop. CP-prime odd tadpoles vanish, even vertices have a real diagonal product, and the complete colored determinant gives the scheme-independent tree phase cancellation for equivalent vacuum shifts. A vector one-point loop vanishes by Lorentz invariance. This observation was sent to root for the analytical note.

The audit establishes the stated one-extra-boson-exchange CP structure. It is not a computed two-extra-boson direct gluonic kernel, a mass-phase/topological equivalence, or a full strong-angle bound.
