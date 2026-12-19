from flat import *
def orient_slim():
    for p in parts:reposition(p,(300,0,0),ry=-90)
def make_slim():
    make_fe();make_board();make_psu()
    for p in list(parts):
        if p['group']=='gpu': reposition(p,(166.5,1,41),ry=-90)
        elif p['group']=='board' and not p['name'].startswith('MB_post'):
            if p['name']=='AM5_backplate':
                p['shape']=rect3(54,98,6.9,90,85,3,5)
            if p['name']=='DIMM_2x24_visual':
                p['shape']=comp(*(rect3(x,54,11.5,6.5,142,39,1.1) for x in (150.5,160.5)))
            if p['name']=='DIMM_edges':p['shape']=p['shape'].translate((0,0,-7))
            reposition(p,(201.76,51,312.5),rz=90,rx=-90)
        elif p['group']=='psu':reposition(p,(-27,-148.5,137.5),rz=90,ry=180)
        else:parts.remove(p)
    def cpu(*a):add('cpu',*a)
    cpu('X36_base',rect3(40,70.5,193,43,5,41,3,'Y'),'rim')
    cpu('X36_fins',[rect3(14.8+2.01*i,75.5,166.3,.42,16,94.4) for i in range(47)],'rim',.72,.35)
    cpu('X36_pipes',[cyl(14,82,z,2.9,94,'X') for z in (184,204,223,243)],'rim',.73,.37)
    cpu('TL_9015_frame',rect3(15.26,91.5,167.5,92,15,92,4,'Y').cut(cyl(61.26,91,213.5,44,17,'Y')),'matte')
    hubfan('cpu','TL_9015',(61.26,92,213.5),43.6,13.6,'Y',9,True,14)
    # Riser terminations only, not a claim of a routable production harness.
    shoe=rect3(143.5,34.1,94,11.5,8.8,96,1,'X').cut(rect3(143,37.5,95.8,9.3,2,88.4))
    add('riser','GPU_edge_saddle',shoe,'rim')
    add('riser','Riser_termination',rect3(155,30,87,2,13,111,1.3,'X'),'pcb')
    add('riser','Board_termination',rect3(163.46,66.1,169.5,1.6,18,88),'pcb')
    add('wire','GPU_direct_housing',rect3(19.5,26,179,20,13,22,1,'X'),'matte')
    # The 36 mm forward allowance remains protected even with a right-angle housing.
def slim_case():
    def shell(*a):return add('case',*a)
    def fascia(*a):return add('lid',*a)
    def vent(*a):return add('airtrim',*a)
    front=prism((0,0,0),(174,.84,300),3,'Y',.2)
    front=front.cut(prism((38,-1,51.5),(145,2,298.5),12.2,'Y'))
    front=front.cut(cyl(159,-1,23,5.1,3,'Y'))
    for coords in [[(-1,98),(38,137),(38,138.4),(-1,99.4)],[(145,207.5),(175,237.5),(175,238.9),(145,208.9)],
                   [(-1,251),(38,212),(38,213.4),(-1,252.4)],[(145,142.5),(175,112.5),(175,113.9),(145,143.9)]]:
        front=front.cut(polyxz(coords,-.2,.66))
    fascia('Slim_face',front,'frame',.72,.31)
    fascia('Power_key',cyl(159,.22,23,4.56,1.3,'Y'),'edge')
    slot=Polygon([(8,7),(24,7),(24,47),(8,47)])
    # A left-facing IEC connector and PSU exhaust fan bay stay exposed.
    l=prism((0,.84,0),(1.5,106.5,300),3,'X')

    l=l.cut(prism((-.1,41.7,135),(2,57.8,288),4,'X'))
    l=l.cut(prism((-.1,4.8,5),(2,40.5,36.2),6.5,'X'))
    shell('Slim_left',l,'frame',.68,.32)
    rt=prism((172.5,.84,0),(174,106.5,300),3,'X')
    rt=rt.cut(prism((172,42.4,1.5),(175,106.85,127.5),1,'X'))
    rt=rt.cut(prism((172,42,134),(175,58,292),4,'X'))
    rv=rect(65,130,98,285).buffer(-5).buffer(5,quad_segs=2)
    rt=rt.cut(polyyz(list(rv.exterior.coords)[:-1],172,3))
    shell('SF_open_side',rt,'frame',.66,.32)
    vent('Slim_vanes',ribs(rv,'YZ',172.7,1.1,.88,5.2,1.55),'rim')
    base=prism((1.5,.84,0),(172.5,106.5,2),1.6,'Z')
    base=base.cut(prism((48,4,-1),(151,42.5,3),2.5))
    shell('Display_cable_bay',base,'powder')
    shell('Rear_exit_bar',rect3(2,44,2,69.5,2,5),'powder')
    shell('SFX_cradle',rect3(72,43,127,100,63,1),'powder')
    shell('Slot_ledge',rect3(5,44,128,4,16.9,169),'rim')
    shell('Top_crossbar',rect3(1.5,.84,298,171,40,2,2),'frame')
    # Separate opening for the upward motherboard I/O.
    shell('Top_fan_relief',rect3(1.5,42,298,171,2,2),'frame')
    rear=prism((1.5,106.55,1),(172.5,107,299),2,'Y')
    for x,z,r in [(61.26,213.5,45.2),(123.5,64.5,46)]:
        rear=rear.cut(cyl(x,106,z,r,2,'Y'))
    cut=rect(112,138,164,285).buffer(-5).buffer(5,quad_segs=3)
    rear=rear.cut(polyxz(list(cut.exterior.coords)[:-1],106,2))
    shell('Rear_trim',rear,'matte')
    vent('Rear_grid',ribs(cut,'XZ',106.55,.4,.88,7,1.55),'rim')
if __name__=='__main__':
    make_slim();slim_case();orient_slim()
    finish('S56',(300,107,174))
