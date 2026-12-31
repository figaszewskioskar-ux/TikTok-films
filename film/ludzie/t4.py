from obsada2 import *
czysto(); H=globals()[sys.argv[1]]()
for u in ('ub_podomka','ub_kosz','ub_kam'):
    if hasattr(H,u):
        P=H.petla(getattr(H,u), lambda c: c[:, 2] > -.13); print(u,len(P)); print(P[::max(1,len(P)//24)].round(3).tolist())
