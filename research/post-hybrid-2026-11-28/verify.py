"""Small independent fixtures from PLAN.md. No council code or external data."""
from pathlib import Path
import hashlib,json,platform
import numpy as np

TOL=1e-10
SEED=20261128
rng=np.random.default_rng(SEED)
checks=[]
def check(name,value,limit=TOL,kind='max'):
    value=float(value);ok=value<=limit if kind=='max' else value>=limit
    checks.append(dict(name=name,value=value,limit=limit,comparison=kind,passed=bool(ok)))
def unitary(h,t):
    w,v=np.linalg.eigh(h);return (v*np.exp(-1j*t*w))@v.conj().T
def expm(a):
    scale=max(0,int(np.ceil(np.log2(max(float(np.linalg.norm(a,1)),1e-30)/.5))))
    b=a/2**scale;out=np.eye(len(a),dtype=complex);term=out.copy()
    for k in range(1,100):
        term=term@b/k;out+=term
        if np.linalg.norm(term,1)<1e-17:break
    else:raise RuntimeError('Taylor series did not converge')
    for _ in range(scale):out=out@out
    return out
def lindblad(h,ops):
    eye=np.eye(len(h));g=-1j*(np.kron(eye,h)-np.kron(h.T,eye))
    for l in ops:
        q=l.conj().T@l
        g+=np.kron(l.conj(),l)-.5*np.kron(eye,q)-.5*np.kron(q.T,eye)
    return g
def evolve(g,rho,t):return (expm(g*t)@rho.reshape(-1,order='F')).reshape(rho.shape,order='F')
def density(v):return np.outer(v,v.conj())
def random_states(n):
    a=rng.normal(size=(2,n))+1j*rng.normal(size=(2,n));return a/np.linalg.norm(a,axis=0)
def fidelity(a,b):return float(abs(np.vdot(a,b))**2)
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
V=np.eye(4)[:,[1,2]];P=V@V.T
xp=V@np.array([1,1])/np.sqrt(2);xm=V@np.array([1,-1])/np.sqrt(2)
Z1=np.kron(Z,I);Z2=np.kron(I,Z)
H=(np.kron(X,X)+np.kron(Y,Y)+np.kron(Z,Z))/4
Hd=(Z1-Z2)/4
U=unitary(H,np.pi/2);D=unitary(Hd,np.pi/2)
check('A differential logical Rz',np.linalg.norm(V.T@D@V-unitary(Z/2,np.pi/2)))
check('A exchange exponential cross-check',np.linalg.norm(U-expm(-1j*H*np.pi/2)))
z=lambda v:float(np.real(np.vdot(v,Z1@v)))
p1=np.array([(1+z(U@v))/2 for v in [xp,xm]])
N=65536;delta=.05;eps=np.sqrt(np.log(4/delta)/(2*N))
sample=rng.binomial(N,np.clip(p1,0,1))/N
c1=abs(sample[0]-sample[1]);bound=c1+2*eps
check('A C1 confidence upper bound',bound,.08)
z2=np.array([z(U@D@v) for v in [xp,xm]])
sample2=2*rng.binomial(N,np.clip((1+z2)/2,0,1))/N-1
check('A C2 positive signed lower bound',sample2[0]-2*eps,.55,'min')
check('A C2 negative signed upper bound',sample2[1]+2*eps,-.55)
# X observable is specified independently in physical coordinates.
Xphysical=np.kron(X,X)
reversal=[U.conj().T@U@v for v in [xp,xm]]
for i,v in enumerate(reversal):check('A independent X reversal '+str(i),abs(np.vdot(v,Xphysical@v)-[1,-1][i]))
gamma=.3;Lc=np.sqrt(gamma)*(Z1+Z2)/2;Ld=np.sqrt(gamma)*(Z1-Z2)/2
Gc=lindblad(np.zeros((4,4)),[Lc]);Gd=lindblad(np.zeros((4,4)),[Ld])
rho=density(xp);delayed=evolve(Gc,rho,10);diff=evolve(Gd,rho,10)
outside=density(np.array([1,0,0,1])/np.sqrt(2));outside_after=evolve(Gc,outside,10)
check('A collective delay preserves code coherence',np.linalg.norm(delayed-rho))
check('A differential coherence analytic decay',abs(diff[1,2]-.5*np.exp(-6)))
check('A differential destroys X contrast',abs(np.trace(diff@Xphysical)),.01)
check('A outside-code collective positive control',abs(outside[0,3]-outside_after[0,3]),.4,'min')
physical_errors=[]
for label,g in [('collective',lindblad(H,[Lc])),('differential',lindblad(H,[Ld]))]:
    for initial in [density(xp),density(xm),outside]:
        final=evolve(g,initial,10)
        check('A trace '+label,abs(np.trace(final)-1))
        check('A positivity '+label,np.linalg.eigvalsh(final).min(),-TOL,'min')
        check('A Hermiticity '+label,np.linalg.norm(final-final.conj().T))
        check('A semigroup convergence '+label,np.linalg.norm(final-evolve(g,evolve(g,initial,5),5)))
        if np.trace(P@initial).real>.99:check('A protected-sector leakage '+label,abs(1-np.trace(P@final)))
A=dict(shots_per_preparation=N,confidence=1-delta,c1_probabilities=p1.tolist(),c1_sample_difference=float(c1),c1_upper_bound=float(bound),c2_signed_means=sample2.tolist(),c2_contrast=float(sample2[0]-sample2[1]),differential_X=float(np.trace(diff@Xphysical).real),historical_values={'C1':.022,'C1_upper':.097065,'C1_status':'FAIL / REPORTED / UNVERIFIED','C2_contrast':1.621,'C2_status':'REPORTED / UNVERIFIED; earlier execution did not complete'})

R=1.;Delta=199/200;Omega=np.sqrt(1-Delta**2);T=400*np.pi
Hr=(-Delta*Z+Omega*X)/2;H0=-Delta*Z/2
Ur=unitary(Hr,T);U0=unitary(H0,T);relative=U0.conj().T@Ur
check('B driven endpoint identity',np.linalg.norm(Ur-I))
check('B reference-relative minus identity',np.linalg.norm(relative+I))
peak=abs(unitary(Hr,np.pi)[1,0])**2
check('B peak transfer',abs(peak-.009975));check('B endpoint transfer',abs(Ur[1,0])**2)
plus=np.array([1,1])/np.sqrt(2)
overlap=fidelity(plus,relative@plus);check('B superposition preserved',abs(overlap-1))
spectator_initial=np.array([1,1/np.sqrt(2),1/np.sqrt(2)])/np.sqrt(2)
spectator_relative=np.eye(3,dtype=complex);spectator_relative[1:,1:]=relative
spectator_overlap=fidelity(spectator_initial,spectator_relative@spectator_initial)
check('B spectator reference orthogonality',spectator_overlap)
grid=[float(abs(unitary(Hr,t)[1,0])**2) for t in np.linspace(0,T,2001)]
B=dict(Delta=Delta,Omega=float(Omega),R=R,T=float(T),analytic_peak_transfer=float(peak),grid_peak=max(grid),endpoint_transfer=float(abs(Ur[1,0])**2),relative_identity_distance=float(np.linalg.norm(relative+I)),relative_Z_trace_overlap=float(abs(np.trace(Z@relative))/2),relative_global_phase=float(np.angle(np.trace(relative)/2)),logical_superposition_overlap=overlap,spectator_superposition_overlap=spectator_overlap,conclusion='Relative operator is -I, not Z: global pi phase within the two-state system; relative pi phase only against a separately specified spectator.')

states=random_states(32);Crows=[]
for phi in [0,np.pi/3,np.pi/2]:
    h=np.array([[0,np.exp(1j*phi)],[np.exp(-1j*phi),0]])
    for theta in [np.pi/4,np.pi/2]:
        u=unitary(h,theta);target=np.cos(theta)*I-1j*np.sin(theta)*h
        check('C independent intermediate target',np.linalg.norm(u-target))
        check('C conversion probability',abs(abs(u[1,0])**2-np.sin(theta)**2))
        inverse=unitary(h,-theta)
        check('C arbitrary-state inverse',np.max(np.linalg.norm(inverse@u@states-states,axis=0)))
        check('C reference-entangled target',abs(abs(np.trace(target.conj().T@u)/2)**2-1))
        Crows.append(dict(phi=float(phi),theta=float(theta),conversion=float(abs(u[1,0])**2)))
full=unitary(X,np.pi/2);mismatch=unitary(-Y,np.pi/2)@full
popreturn=abs(mismatch[0,0])**2
wrong_overlap=fidelity(plus,mismatch@plus)
check('C mismatched population return',abs(popreturn-1));check('C mismatched phase failure',wrong_overlap)
check('C inactive intermediate port rejected',np.linalg.norm(I-full),1.,'min')
C=dict(cases=Crows,mismatched_population_return=float(popreturn),mismatched_superposition_overlap=wrong_overlap,random_states=32)

r=float(np.arccosh(np.sqrt(2)));predicted=float(1/np.cosh(r)**4);history=[];previous=None;streak=0;last_u=None
for cutoff in [8,12,20,32,48,64,96]:
    g=np.zeros((cutoff,cutoff))
    for n in range(cutoff-1):g[n+1,n]=np.sqrt((n+1)*(n+2));g[n,n+1]=-g[n+1,n]
    u=unitary(1j*g,r);v=u[:,0];survival=float(abs(v[0])**2)
    analytic=np.sqrt(np.arange(cutoff)+1)*np.tanh(r)**np.arange(cutoff)/np.cosh(r)**2
    vector_error=float(np.linalg.norm(v-analytic));boundary=float(abs(v[-1])**2)
    change=None if previous is None else abs(survival-previous)
    streak=streak+1 if change is not None and change<TOL else 0
    history.append(dict(cutoff=cutoff,survival=survival,analytic_error=abs(survival-predicted),successive_change=change,vector_error=vector_error,boundary_population=boundary))
    previous=survival;last_u=u
    if streak>=2 and abs(survival-predicted)<TOL and vector_error<TOL:break
check('D cutoff convergence streak',streak,2,'min');check('D survival prediction',abs(survival-predicted));check('D full-vector convergence',vector_error);check('D boundary population',boundary)
K=v[0]*I
conditional=abs(np.trace(K))**2/(2*np.trace(K.conj().T@K).real)
check('D conditional identity fidelity',abs(conditional-1))
inverse=unitary(1j*g,-r)
return_vector=inverse@v
check('D full inverse vector',np.linalg.norm(return_vector-np.eye(cutoff)[:,0]))
states_d=random_states(32)
max_error=max(float(np.linalg.norm(np.kron(s,return_vector)-np.kron(s,np.eye(cutoff)[:,0]))) for s in states_d.T)
check('D arbitrary-state inverse',max_error)
reference_overlap=float(abs(return_vector[0])**2)
check('D untouched-reference inverse',abs(reference_overlap-1))
D=dict(r=r,code_survival=survival,leakage=1-survival,conditional_identity_fidelity=float(conditional),unconditional_identity_entanglement_overlap=float(abs(np.trace(K)/2)**2),inverse_entangled_reference_overlap=reference_overlap,random_states=32,cutoff_history=history,scope='Effective closed two-mode squeezing, no environmental loss. Number-difference sectors are exactly invariant in this model only.')

root=Path(__file__).resolve().parent
result=dict(status='PASS' if all(c['passed'] for c in checks) else 'FAIL',provenance='Codex equation-derived model checks; not an external human audit or hardware measurements',python=platform.python_version(),numpy=np.__version__,seed=SEED,tolerance=TOL,plan_sha256=hashlib.sha256((root/'PLAN.md').read_bytes()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),A=A,B=B,C=C,D=D,checks=checks,deferred=['E full versus effective driven dynamics','F three-spin numerical fixture'])
(root/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:result[k] for k in ['status','python','numpy','seed','A','B','C','D']},indent=2))
print('Checks:',len(checks),'Failed:',[c['name'] for c in checks if not c['passed']])
raise SystemExit(0 if result['status']=='PASS' else 1)
