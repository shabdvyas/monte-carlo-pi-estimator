"""Monte Carlo pi estimator."""
import random,math
def estimate_pi(n,seed=42):
    rng=random.Random(seed); inside=sum(1 for _ in range(n) if rng.random()**2+rng.random()**2<=1)
    return 4*inside/n
def integrate(f,a,b,n,seed=1):
    rng=random.Random(seed); return (b-a)*sum(f(a+(b-a)*rng.random()) for _ in range(n))/n
def demo():
    for n in (100,1000,10000,100000):
        est=estimate_pi(n); print(f"n={n:6} pi~{est:.5f} error={abs(est-math.pi):.5f}")
    print("Integral sin(x) 0..pi ~",round(integrate(math.sin,0,math.pi,50000),4),"(exact 2)")
    print("Integral x^2 0..1 ~",round(integrate(lambda x:x*x,0,1,50000),4),"(exact 0.3333)")
if __name__=="__main__": demo()
