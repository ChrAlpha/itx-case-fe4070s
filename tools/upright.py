from flat import *
from shell import make_shell
def upright():
    make_fe();make_board();make_psu();make_shell()
    for p in parts:reposition(p,(0,0,284),ry=90)
    def support(*a):add('stand',*a)
    base=prism((0,0,0),(148,202,2.5),5,'Z',.55)
    base=base.cut(prism((11,10,-1),(137,195,3),5))
    support('Tower_foot',base,'powder',.65,.32)
    support('Cable_beam',prism((0,0,2.5),(148,4.5,24),3,'Y',.46),'frame',.72,.33)
    for x in (0,143):
        bar=prism((x,4.5,2.5),(x+5,202,24),1.5,'X',.25)
        bar=bar.cut(prism((x-1,18,6.2),(x+6,185,20.7),6.5,'X'))
        support('Tower_side_'+str(x),bar,'frame',.68,.32)
    support('Front_inlay',rect3(11,4.5,3,126,2,16,1,'Y'),'ink')
if __name__=='__main__':
    upright()
    finish('D77-vertical',(148,202,284))
