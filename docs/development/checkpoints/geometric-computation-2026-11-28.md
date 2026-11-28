# Geometric computation and dynamic encoding: development checkpoint

Snapshot: 28 November 2026. This freezes a development record, not a formal release or a demonstrated device. GEA (Geometric Encoding Axies) and IQA (Integrated Quantum Assurance) remain the two primary pillars. Established physics comes first; PhaseKeep names describe investigations within it.

## In simple terms

Information can live in a chosen subspace of a larger quantum system. Changing that subspace carefully can move the information and can also transform it. Whether combining those jobs helps depends on control costs, errors and the actual hardware. A geometric description alone is not an advantage claim.

## Established foundations

Bibliographic metadata and accessible abstracts were checked on 28 November 2026. This is not full-paper reproduction or an exhaustive literature review.

| Foundation | Established connection | Source |
|---|---|---|
| M. V. Berry, 1984, Quantal Phase Factors Accompanying Adiabatic Changes, Proc. R. Soc. Lond. A 392, 45–57 | Cyclic adiabatic transport can add geometric phase to dynamical phase | [Publisher DOI](https://doi.org/10.1098/rspa.1984.0023) |
| F. Wilczek and A. Zee, 1984, Appearance of Gauge Structure in Simple Dynamical Systems, Phys. Rev. Lett. 52, 2111 | Degenerate eigenspace transport admits matrix-valued geometric transformations | [APS](https://doi.org/10.1103/PhysRevLett.52.2111) |
| P. Zanardi and M. Rasetti, 1999, Holonomic Quantum Computation, Phys. Lett. A 264, 94–99 | Holonomies can implement computation under suitable controllability assumptions | [Author preprint](https://arxiv.org/abs/quant-ph/9904011) |
| L.-M. Duan, J. I. Cirac and P. Zoller, 2001, Geometric Manipulation of Trapped Ions for Quantum Computation, Science 292, 1695–1697 | A physically motivated trapped-ion geometric gate proposal | [Author preprint](https://arxiv.org/abs/quant-ph/0111086), [DOI](https://doi.org/10.1126/science.1061603) |
| K. Bergmann, H. Theuer and B. W. Shore, 1998, Coherent population transfer among quantum states of atoms and molecules, Rev. Mod. Phys. 70, 1003 | STIRAP and coherent dark-state population transfer | [APS](https://doi.org/10.1103/RevModPhys.70.1003) |

These mechanisms predate PhaseKeep. Novelty, universal control, robustness and physical feasibility are not established by adopting their vocabulary.

## Geometry at three levels

Physical geometry includes positions, fields, polarization and electromagnetic modes. Encoding geometry specifies which states or subspaces represent information. Evolution geometry describes their trajectories. Physical structure constrains accessible interactions; those constrain encodings and controlled logical evolution. This is an explanatory framework under GEA and PAC, not a new law. Spatial coordinates are not Hilbert-space dimensions.

A trajectory of k-dimensional encoded images in an n-dimensional space is written S(t) in Gr(k,n), the Grassmannian of k-dimensional subspaces. For a coherent rank-one coupling from N degenerate lower states to one excited state, the ideal dark dimension is N−1. A nonzero coupling, appropriate degeneracy and absence of additional couplings are assumptions.

| Configuration | Lower states | Excited states | Dark dimensions |
|---|---|---|---|
| Lambda | 2 | 1 | 1 |
| Tripod | 3 | 1 | 2 |
| Tetrapod | 4 | 1 | 3 |
| Five-leg | 5 | 1 | 4 |

A tetrapod has three dark dimensions in this model, not four. A five-leg model offers a theoretical four-dimensional dark encoding; it is not a realized PhaseKeep ququart. Historical terminology and its corrections remain visible in the [previous checkpoint](hybrid-atomic-2026-11-28.md).

## DDQT distinctions and terminology continuity

DDQT means Demand-Driven Quantum Threading. This checkpoint explores it as a demand-driven computational process, not a register, particle or instruction. Earlier operational definitions involving scheduling remain historical and are not overwritten.

- **DDQT-NEO — Navigation Enables Operation (PROPOSED):** coherent reconfiguration prepares an encoding or interaction before an operation. Relatives include shelving, coherent transfer and interaction preparation.
- **DDQT-NIO — Navigation Is Operation (PROPOSED):** the encoded-subspace trajectory performs a logical transformation. Holonomic computation is an established relative.

Neither name establishes a new physical mechanism. The research question is whether computational context identifies trajectories with measurable practical benefits. CT retains its established registry expansion, **Controlled Transformation**. The supplied brief's “Coherent Transformation” is recorded as a naming conflict, not adopted as a replacement. HDOC, PAC, CQR, QDE, QIJ, PMOT, PK-M, PK-E, PK-LMI, PKC and AIS retain their existing meanings. No HIVE branch is renamed or newly defined here; missing source definitions remain unresolved.

### QDE and holonomic computation: related, not equivalent

Owner clarification during consolidation: QDE (Quantum Dimensional Environment) describes the broader environment of encoded states, relationships, interactions and evolution. Holonomic computation supplies an established mathematical mechanism relevant to navigating and transforming encoded subspaces within such a description. QDE is not mathematically equivalent to holonomic computation, and not every evolution described by QDE is holonomic. This connects the research direction without asserting a new mechanism or an established implementation.

Registry decision: **QDE is a Historical descriptive framework.** Its original identifier and definition are retained. Future development prioritizes established mathematical terminology: holonomic computation is an active foundation for DDQT-NIO, and Grassmannians describe evolving encoded subspaces. This is conceptual convergence, not a retroactive renaming of historical research.

## Two physical investigations, separate evidence

Driven-dark transport uses coherent Hamiltonians and dark eigenspaces, with relative amplitude and phase control. Finite-time leakage, spontaneous emission and valid adiabatic or nonadiabatic protocols must be checked. Dissipative navigation uses collective decay and changing protected subspaces, including dissipative Zeno confinement competing with independent loss. Evidence from either mechanism cannot automatically validate the other. Existing reported and reproduced results, including negative findings, remain in the [hybrid checkpoint](hybrid-atomic-2026-11-28.md).

## Council hand derivation: open-path transport

Provenance: owner-supplied council summary attributed to Claude; **REPORTED hand derivation, not independently numerically verified**. The following algebraic consistency check does not promote it to a simulated or experimental result.

```
b(s) = cos(s)|a> + exp(i phi(s)) sin(s)|1>
d(s) = -sin(s)|a> + exp(i phi(s)) cos(s)|1>
0 <= s <= pi/2; spectator |0>; phi(0) = 0
<b|d> = 0; <d|d> = 1
<d|d'> = i cos²(s) phi'(s)
beta = integral cos²(s) dphi
|0> -> |0>; |1> -> -exp(-i beta)|a>
phi(s) = k s gives beta = k pi/4
```

The initial-phase condition fixes d(0)=|1>. If phi(0) is not zero, the initial frame coefficient must also be included. For a Hamiltonian with matrix elements H_ej=Omega_j, the coupled lower bright ket has components proportional to conjugate(Omega_j), not Omega_j. Coupling definitions must match this convention before simulation.

The connection integral on an open path is frame dependent. Endpoint physical encodings and the frame transformations are part of the logical map. This example is Abelian and assumes ideal adiabatic transport with a suitable gap; it proves no general non-Abelian gate, finite-time performance or hardware robustness.

### Structural appendix and missing council source

For transport T and a feasible reference transfer R with the same initial and final encoded images, R-dagger T is a unitary on the initial logical space. Thus T=R(R-dagger T). A loop-plus-reference-transfer description does not by itself enlarge reachability; costs and implementation restrictions may differ.

For an orthonormal moving frame D, A=D-dagger dD is anti-Hermitian and parallel-transport coefficients obey dU=−AU. The determinant relation is det U=exp(−integral tr A) for U initially identity. In a continuous real orthonormal frame A is real antisymmetric, so this coefficient transport lies in SO(k). Physical endpoint-frame changes and global topology must be handled separately; this is not a blanket ban on all phases or all real-control gates.

These are limited algebraic checks made during consolidation. The brief requests preservation of Claude's exact structural decomposition, real-coupling restriction and determinant relation, but does not supply that original appendix. Its exact wording and assumptions remain **BLOCKED pending source recovery**. The statements above must not be misattributed as an independently reproduced council appendix.

## Proposed comparison, not executed

Compare the same logical phase operation from E0=span{|0>,|1>} to E1=span{|0>,|a>}:

| Strategy | Definition | Feasibility caveat |
|---|---|---|
| SEP | Separate execution and reconfiguration | Include the full transfer cost |
| COMB | Combined geometric execution and reconfiguration | No established advantage |
| B0-u | Unrestricted robust optimal control | Its feasible set contains the other admissible strategies |
| B0-r | Restricted fixed-encoding control | Infeasible for mandatory relocation unless augmented |

Match duration, control resources, bandwidth, uncertainty and optimization budgets. Report unconditional entanglement fidelity, final support, leakage before projection, integrated excited-state population, energy, slew, robustness and repeated cycles with explicit return or continuation maps. There are no executed benchmark results or adopted numerical thresholds in this checkpoint.

The null hypothesis is that B0-u matches or outperforms the geometric strategy. A true global optimum cannot be beaten by a contained feasible strategy. Finite optimizer performance is not a proof of physical superiority. Calibration burden, optimization complexity, transferability and device-native constraints are legitimate practical comparisons.

## Physical feasibility and IQA

The council physical discussion attributed to GPT Classic is **PROPOSED / UNVERIFIED for a PhaseKeep implementation**. Couplings obey platform-dependent dipole selection rules and hyperfine/Zeeman structure; schematically Omega_j(r,t) is proportional to d_ej dot E(r,t), with conventions and rotating-wave approximations specified. Polarization, structured optical or microwave fields, standing waves, cavities, waveguides, OAM and vector beams can shape accessible controls. They can also introduce spectator coupling, inhomogeneity, dephasing and calibration costs. No concrete platform is validated here.

Equivalent effective models must reproduce equivalent dynamics when relevant degrees of freedom and noise are retained. Spatial implementations should be compared through constraints and resources, not by claiming inequivalence between identical effective models.

For an encoding isometry V and unresolved Kraus operators within a flagged branch, exact recoverability requires the full condition V-dagger K_i-dagger K_j V = lambda_ij I for all i,j in that branch. Input-independent probabilities alone are insufficient. Include untouched entangled references and full leakage before projection. Conditional fidelity, unconditional fidelity, heralded success, recoverability, logical-state-dependent failure and environment distinguishability are distinct quantities.

## Evidence ledger and stop conditions

| Item | Status | Remaining check |
|---|---|---|
| Geometric phase, holonomic control and STIRAP foundations | ESTABLISHED literature | Platform-specific applicability |
| N−1 ideal dark dimension | DERIVED under rank-one assumptions | Extra couplings and degeneracies |
| Open-path phase example | REPORTED hand derivation; algebra inspected | Independent source and numerical dynamics |
| NEO/NIO contextual control benefit | PROPOSED | Matched feasible benchmark |
| Council appendix exact claims | BLOCKED | Recover original document |
| Physical implementation | UNVERIFIED | Platform, selection rules, realistic control/noise |
| SEP/COMB/B0 comparison | PROPOSED / NOT EXECUTED | No new simulation in this update |
| PhaseKeep hardware measurements | None | No MEASURED claim |

Negative criteria include no improvement against feasible matched controls, a benefit vanishing under full leakage or reference-entangled tests, and control requirements incompatible with a candidate device. The reader redesign stops at consolidation; it does not launch these experiments.

Original brief: [archived owner-supplied council summary](../../../research/geometric-computation-2026-11-28/council-update-brief.txt). Existing [negative results](../negative-results.md), [errata](../errata.md), [terms](../register-of-terms.md) and [reproduction resources](../reproducibility.md) remain authoritative in their stated scopes.
