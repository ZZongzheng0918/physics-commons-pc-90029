"""Discovery only. Numerov determinant matching and analytic sensitivity."""
import numpy as np
from scipy.optimize import minimize,linprog
from scipy.linalg import solve_banded
from numpy.polynomial import Chebyshev as T, Polynomial as P
import json
from pathlib import Path
raw=json.loads(Path('../reference/optimized_control_verification.json').read_text())
ref=np.array([float(r.split(' ')[0][1:]) for r in raw['profile_coefficients']])
m=np.array([float(r.split(' ')[0][1:]) for r in raw['moments']['moment_M2']])
mm=np.stack([1/(2*np.arange(8)+1),m])
B=np.array([np.pad(T.basis(2*j).convert(kind=P).coef[::2],(0,7-j)) for j in range(2,8)]).T
B[:2,:]=-np.linalg.solve(mm[:,:2],mm[:,2:]@B[2:,:])
x0=np.linalg.solve(B[2:,:],ref[2:])
k0=.6141700146899239
c0=.33326074186694615+.1196663198946918j
def mass(y):
    return np.polynomial.polynomial.polyvander(y,7)@B
def coeff(x):return np.eye(8)[0]+B@x
def peaks(x):
    p=P(coeff(x))
    y=p.deriv().roots()
    y=np.r_[0,np.sort(y.real[(abs(y.imag)<1.e-8)&(y.real>0)&(y.real<1)]),1]
    return y,p(y)
class Shooting:
    def __init__(self,n=2400,c=c0):
        self.n=n
        z=self.z=np.arange(1-n,n)*12/n
        self.h=12/n
        self.u=np.tanh(z)
        self.ddu=-2*self.u*(1-self.u**2)
        self.q=.5/np.cosh(4*z)**2
        self.D=mass(np.tanh(4*z)**2)
        self.band=-np.ones((3,len(z)),complex)/self.h**2
        self.load=np.zeros(len(z),complex)
        self.load[n-1]=1/self.h
        self.c=c
    def match(self,x,k,c):
        q=self.q*(1+self.D@x)
        d=1/(self.u-c)
        V=k*k+self.ddu*d-q*d**2
        L=1/(1-V*self.h**2/12)
        self.band[1]=2/self.h**2+V*L+self.load
        y=solve_banded((1,1),self.band,self.load,check_finite=False)
        y0=y[self.n-1]
        w=y*L/y0
        W=w*w*self.h
        val=1/y0-1
        der=W@((self.ddu-2*q*d)*d*d)
        dk=2*k*np.sum(W)
        dq=(-(W*d**2*self.q))@self.D
        return val,der,np.r_[dq,dk],w
    def evaluate(self,t):
        x,k=t[:-1],t[-1]
        c=self.c
        for i in range(16):
            val,der,dg,w=self.match(x,k,c)
            c-=val/der
            if abs(val/der)<2.e-11:break
        if abs(val/der)>1.e-6 or c.imag<=0: raise ValueError((t,c,val/der))
        self.c=c
        self.w=w
        return k*c.imag,np.r_[np.zeros(6),c.imag]-k*(dg/der).imag
if __name__=='__main__':
    t0=np.r_[x0,k0]
    obj=Shooting(3000)
    print('original',t0,peaks(x0),obj.evaluate(t0))
    for n in [3000,8000,18000]:
        obj=Shooting(n)
        def fun(t):
            g,h=obj.evaluate(t)
            return -g,-h
        def con(t):
            y,v=peaks(t[:-1])
            return .5-np.abs(v-1)
        def jac(t):
            y,v=peaks(t[:-1])
            return np.column_stack([np.sign(1-v)[:,None]*mass(y),np.zeros(len(y))])
        a=minimize(fun,t0,jac=True,method='SLSQP',constraints=dict(type='ineq',fun=con,jac=jac),
              bounds=[(-1,1)]*6+[(.15,.8)],options=dict(ftol=1.e-13,maxiter=80,disp=True))
        t0=a.x
        print('energy',obj.evaluate(t0),'root',obj.c,'x',repr(t0.tolist()),'ext',peaks(t0[:-1]),'coefs',repr(coeff(t0[:-1]).tolist()),flush=True)
        Path('estimate.json').write_text(json.dumps(dict(k=t0[-1],x=t0[:-1].tolist(),c=[obj.c.real,obj.c.imag],q=coeff(t0[:-1]).tolist())))
