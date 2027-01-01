"""Fast geometry sketch (numpy z-buffer, no Blender rendering): checks posing, framing, overlaps."""
import numpy as np, bpy
from PIL import Image
def sketch(w, h, out=None):
    dg = bpy.context.evaluated_depsgraph_get(); s = bpy.context.scene; cam = s.camera.evaluated_get(dg); P = np.array(cam.calc_matrix_camera(dg, x=w, y=h)) @ np.linalg.inv(np.array(cam.matrix_world)); Z = np.full((h, w), 9e9); I = np.zeros((h, w, 3)); I[:] = np.array([.62, .80, .95]); hid = {o.name for c in bpy.data.collections if c.hide_render for o in c.objects}; LT = np.array([.4, -.6, .75]); LT = LT / np.linalg.norm(LT); TX = []; TC = []; ZZ = []
    for o in s.objects:
        if o.type not in ('MESH', 'FONT') or o.name in hid: continue
        e = o.evaluated_get(dg); m = e.to_mesh(); n = len(m.vertices)
        if not n: continue
        v = np.empty(n * 3, 'f'); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(e.matrix_world)[:3, :3].T + np.array(e.matrix_world)[:3, 3]; m.calc_loop_triangles(); t = np.empty(len(m.loop_triangles) * 3, 'i'); m.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3); mi = np.empty(len(t), 'i'); m.loop_triangles.foreach_get('material_index', mi)
        C = []
        for x in m.materials:
            b = x.node_tree.nodes.get('Principled BSDF') if x else None; c = np.array(b.inputs['Base Color'].default_value)[:3] if b else np.ones(3) * .5; C.append(c)
        C = np.array(C or [[.5] * 3]); N = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); N /= np.maximum(1e-12, np.linalg.norm(N, axis=1, keepdims=True)); cp = np.array(cam.matrix_world)[:3, 3]; fl = np.sign(((cp - v[t[:, 0]]) * N).sum(1)); sh = .45 + .55 * np.maximum(0, (N * fl[:, None]) @ LT); q = np.c_[v, np.ones(n)] @ P.T; ok = (q[t][:, :, 3] > .05).all(1); x = np.c_[(q[:, 0] / q[:, 3] + 1) * w / 2, (1 - q[:, 1] / q[:, 3]) * h / 2]; TX.append(x[t][ok]); ZZ.append(q[:, 3][t][ok]); TC.append((C[np.clip(mi, 0, len(C) - 1)] * sh[:, None])[ok]); e.to_mesh_clear()
    TX, ZZ, TC = np.concatenate(TX), np.concatenate(ZZ), np.concatenate(TC); lo = np.maximum(0, np.floor(TX.min(1))).astype(int); hi = np.minimum([w - 1, h - 1], np.ceil(TX.max(1))).astype(int)
    for i in np.where((lo <= hi).all(1))[0]:
        a, b, c = TX[i]; d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(d) < 1e-9: continue
        x = np.arange(lo[i, 0], hi[i, 0] + 1) + .5; y = (np.arange(lo[i, 1], hi[i, 1] + 1) + .5)[:, None]; u = ((x - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (y - a[1])) / d; r = ((b[0] - a[0]) * (y - a[1]) - (x - a[0]) * (b[1] - a[1])) / d; iz = (1 - u - r) / ZZ[i, 0] + u / ZZ[i, 1] + r / ZZ[i, 2]; z = 1 / np.maximum(iz, 1e-6); sl = np.s_[lo[i, 1]:hi[i, 1] + 1, lo[i, 0]:hi[i, 0] + 1]; k = (u >= 0) & (r >= 0) & (u + r <= 1) & (z < Z[sl]); Z[sl][k] = z[k]; I[sl][k] = TC[i]
    im = Image.fromarray((np.clip(I, 0, 1) ** (1 / 2.2) * 255).astype('u1')); out and im.save(out); return im
