import json,subprocess,os,concurrent.futures as C; from kwestie import *
def g(k):
    f=f'glos/{k[0]}.stt.json'
    if not os.path.exists(f): open(f,'w').write(subprocess.run(['curl','-s','https://api.elevenlabs.io/v1/speech-to-text','-H','xi-api-key: dummy','-F','model_id=scribe_v1','-F','language_code=pol','-F','timestamps_granularity=character','-F',f'file=@glos/{k[0]}.mp3'],capture_output=True,text=True).stdout)
    d=json.load(open(f)); al=json.load(open(f'glos/{k[0]}.json')); tx=''.join(al['characters']); w=[(x['text'],round(x['start'],2),round(x['end'],2)) for x in d['words'] if x['type']!='spacing']; o=f"{k[0]} {k[1]} {w[0][1]}-{w[-1][2]} {d['text']}"
    for q in WUL:
        j=tx.lower().rfind(q) if q in k[2].lower() else -1
        if j>=0: o+=f"   ### {q}: wg nagrania {al['character_start_times_seconds'][j]:.2f}-{al['character_end_times_seconds'][j+len(q)-1]:.2f}; wg STT {[x for x in w if x[0].lower()[:3]==q[:3]]}"
    return o
with C.ThreadPoolExecutor(4) as ex: print('\n'.join(ex.map(g,K)))
