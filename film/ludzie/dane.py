"""Pakuje dane MakeHuman (zasoby CC0 1.0) do jednego pliku ludzie.npz: siatka, cele kształtu, szkielet, wagi."""
import numpy as np, json, glob, os
D = '/home/user/makehumancommunity/makehuman/makehuman/data/'
V, T, F, FT, G = [], [], [], [], []; g = ''
for l in open(D + '3dobjs/base.obj'):
    q = l.split()
    if not q: continue
    if q[0] == 'v': V.append([float(x) for x in q[1:4]])
    elif q[0] == 'vt': T.append([float(x) for x in q[1:3]])
    elif q[0] == 'g': g = q[1]
    elif q[0] == 'f': p = [x.split('/') for x in q[1:]]; p = p + p[2:3] if len(p) == 3 else p; F.append([int(x[0]) - 1 for x in p]); FT.append([int(x[1]) - 1 for x in p]); G.append(g)
V = np.array(V, 'f4'); O = dict(V=V, T=np.array(T, 'f4'), F=np.array(F, 'i4'), FT=np.array(FT, 'i4')); N = sorted(set(G)); O['G'] = np.array([N.index(x) for x in G], 'i2'); O['Gn'] = np.array(N)
CH = [D + f'targets/macrodetails/{a}' for a in ('caucasian-female-old', 'caucasian-male-old', 'caucasian-male-young', 'caucasian-female-young')]
CH += [D + f'targets/macrodetails/universal-{s}-{w}-{m}muscle-{k}weight' for s in ('female', 'male') for w in ('old', 'young') for m in ('average', 'min', 'max') for k in ('average', 'max', 'min')]
for k in ('expression/units/caucasian', 'eyes', 'cheek', 'nose', 'forehead', 'neck', 'head', 'chin', 'mouth', 'ears', 'torso', 'eyebrows', 'stomach'): CH += [p[:-7] for p in glob.glob(D + f'targets/{k}/*.target')]
CH += [p[:-7] for p in glob.glob(D + 'targets/armslegs/*hand*.target')] + [p[:-7] for p in glob.glob(D + 'targets/armslegs/*arm*.target')]
ix, dv, st, nm = [], [], [0], []
for p in CH:
    A = [l.split() for l in open(p + '.target') if l.strip() and l[0] != '#']; ix.append(np.array([int(a[0]) for a in A], 'i4')); dv.append(np.array([[float(x) for x in a[1:4]] for a in A], 'f4').reshape(-1, 3)); st.append(st[-1] + len(A)); nm.append(p[len(D + 'targets/'):].replace('expression/units/caucasian', 'expr').replace('macrodetails/', ''))
O.update(ti=np.concatenate(ix), td=np.concatenate(dv).astype('f2') if 0 else np.concatenate(dv), ts=np.array(st), tn=np.array(nm)); s = json.load(open(D + 'rigs/default.mhskel')); w = json.load(open(D + 'rigs/default_weights.mhw'))['weights']; B = list(s['bones'])
O['szk'] = np.array(json.dumps(dict(bones={b: dict(h=s['joints'][v['head']], t=s['joints'][v['tail']], p=v['parent']) for b, v in s['bones'].items()}, wagi=[b for b in w]))); O['wi'] = np.concatenate([np.array([a[0] for a in w[b]], 'i4') for b in w]); O['ww'] = np.concatenate([np.array([a[1] for a in w[b]], 'f4') for b in w]); O['ws'] = np.cumsum([0] + [len(w[b]) for b in w])
np.savez_compressed('ludzie.npz', **O); print(os.path.getsize('ludzie.npz') / 1e6, len(nm)); print([n for n in nm if n.startswith(('neck', 'ears', 'eyebrows', 'stomach', 'nose'))])
