import sys,time,cProfile,pstats; sys.argv=['x','brak']; exec(open('kadry.py').read().split("for n in L:")[0])
czysto(); p=Para('hz')
def g():
    for i in range(6): t=25.4+i/12; p.halina(t,'wskaz',yaw=.6); p.zdzisiek(t,yaw=-.3)
g(); q=cProfile.Profile(); q.runcall(g); pstats.Stats(q).sort_stats('tottime').print_stats(14)
