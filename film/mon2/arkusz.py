import sys; from PIL import Image, ImageDraw
L=sys.argv[2:]; k=min(6,len(L)); w=[Image.open(f'proby/{n}.png').convert('RGB') for n in L]; W,H=w[0].size; s=float(sys.argv[1]); W,H=int(W*s),int(H*s); o=Image.new('RGB',(W*k,H*-(-len(L)//k)))
for i,q in enumerate(w): o.paste(q.resize((W,H)),(i%k*W,i//k*H)); ImageDraw.Draw(o).text((i%k*W+5,i//k*H+5),L[i],fill='yellow',stroke_width=2,stroke_fill='black')
o.save('proby/_ark.png')
