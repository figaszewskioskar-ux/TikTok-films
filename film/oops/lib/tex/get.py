"""CC0 textures from Poly Haven (https://polyhaven.com/license), 1k JPG: colour, normal (GL), roughness"""
import json, os, urllib.request, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); L = dict(wood='fine_grained_wood', stone='rock_face_03', plaster='white_plaster_02', rust='rusty_metal_02', rock='cliff_side', grass='leafy_grass', cobble='grassy_cobblestone')
def g(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'cc0-fetch'}), timeout=60).read()
def one(k):
    d = json.loads(g('https://api.polyhaven.com/files/' + L[k])); o = []
    for n, keys in dict(col=('Diffuse', 'diff'), nor=('nor_gl',), rgh=('Rough', 'rough')).items():
        q = next((d[x] for x in keys if x in d), None)
        if q: open(f'{H}/{k}_{n}.jpg', 'wb').write(g(q['1k']['jpg']['url'])); o.append(n)
    return k, L[k], o
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(5) as P: R = [print(*r) or r for r in P.map(one, L)]
    open(H + '/LICENSE.txt', 'w').write('Textures: Poly Haven, CC0 (public domain). https://polyhaven.com/license\n' + '\n'.join(f'{a}: https://polyhaven.com/a/{b}' for a, b, _ in R) + '\n')
