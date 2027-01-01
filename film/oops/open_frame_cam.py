pier=at; t=3.35; PT=valley.at(415,1835,t); pier.matrix_basis=T(*PT)@R('X',math.radians(-27))@Sc(1,1,1)
m=hero.Hero('milo','a'); m.p.update(pos=(0,0,0),k=1.,yaw=.42,lean=-.04,head=(-.16,.10,0),f=dict(lid=1.15,brow=.5,mo=.8,sm=1.),hr=(-.50,-.12,.42),hl=(.74,-.06,.95)); m.show(True); m.apply(0.)
import bpy; top=m.e if hasattr(m,'e') else m.root; par=bpy.data.objects.new('mp',None); bpy.context.collection.objects.link(par); par.matrix_basis=pier.matrix_basis.copy(); top.parent=par
gi.haze(430,'#b3c0e5',.72,120); sk.set('sun')
E=sk.e; E[0].position=.0; E[0].color=hexk('#ffeedd'); E[1].position=.40; E[1].color=hexk('#2f8af2'); q=E.new(.05); q.color=hexk('#f3e6e0'); q=E.new(.16); q.color=hexk('#9dc2f6'); sk.k.default_value=.36; sk.l.data.color=hexk('#fff1dc')[:3]; sk.l.data.energy=6.4; sk.l.data.angle=.026; sk.l.rotation_euler=Vector((-.50,.42,-.76)).to_track_quat('-Z','Y').to_euler()
aim(c,(0,-8.5,48),(0,-8.5+10,48-10*math.tan(math.radians(18))),14); c.data.clip_start=.05
l=bpy.data.lights.new('milo','AREA'); l.energy=14; l.size=.9; l.color=hexk('#ffdcae')[:3]; o=bpy.data.objects.new('milo',l); bpy.context.collection.objects.link(o); q=pier.matrix_basis@Vector((.9,-2.2,1.9)); o.location=q; o.rotation_euler=((pier.matrix_basis@Vector((0,0,1.2)))-q).to_track_quat('-Z','Y').to_euler()
