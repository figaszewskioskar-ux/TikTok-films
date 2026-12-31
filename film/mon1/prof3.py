import sys,time,os; sys.argv=['x','brak']; exec(open('kadry.py').read().split("for n in L:")[0])
a,b,f=U['S07']; czysto(); ustawienia(360,640,4); s=bpy.context.scene; s.render.threads_mode='FIXED'; s.render.threads=4; an,R,op=f(); s=bpy.context.scene; c=s.cycles; S='/tmp/claude-0/s/730368322119/scratchpad/'
an(a); zrob(S+'x_.png')
def T(n,i): an(a+.1*i); z=time.time(); zrob(S+'v_.png'); print(n,round(time.time()-z,2),flush=True)
T('baza',1); T('baza',2); s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=0,1,.3,.9; T('kadr',3); T('kadr',4); c.use_denoising=False; T('bezod',5); c.samples=1; T('1p',6); s.render.image_settings.compression=0; T('1p k0',7)
