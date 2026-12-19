from general import *
import time
start=time.time()
def make_fe():
    g='gpu'
    # FE visible intake is closest to the display outputs, the far fan is on the reverse.
    def fe(*a):return add(g,*a)
    def skin(y):
        s=prism((12.5,y,23),(256,y+3.2,127),11,'Y',.48)
        for cut in [left,right]:
            s=s.cut(polyxz(cut,y-1,5,8.0))
        for cut in [notch,[(x,150-z) for x,z in notch]]:
            s=s.cut(polyxz(cut,y-1,5,1.65))
        return s
    left=[(17.5,28),(88,28),(133,75),(88,122),(17.5,122)]
    right=[(251,28),(180,28),(135.5,75),(180,122),(251,122)]
    notch=[(82,15),(186.5,15),(134.25,69)]
    fe('FE_intake_contour',skin(0),'rim',.78,.25)
    fe('FE_rear_contour',skin(37.8),'rim',.76,.29)
    # Folded side walls open at the power connector and the PCIe fingers
    edge=[]
    for x,l in [(12.5,75),(181,75)]:
        shell=rect3(x,3.2,23,l,34.6,104,11,'Y',.27)
        shell=shell.cut(rect3(x+2,2.5,25,l-4,37,100,9,'Y'))
        shell=shell.cut(rect3(85.2 if x<100 else 160,2.5,21,24,37,108))
        edge.append(shell)
    fe('FE_end_wraps',edge,'gloss',.74,.29)
    # Preserve the deep herringbone texture of the exposed flow-through fins.
    L=Polygon(left).buffer(-8).buffer(8,quad_segs=3)
    R=Polygon(right).buffer(-8).buffer(8,quad_segs=3)
    fe('FE_backplate',polyxz(left,35.1,4.95,7.95),'powder',.58,.36)
    fe('FE_cold_plate_mass',rect3(14.8,15,25.8,132,20,98.4,9.5,'Y'),'ink',.36,.38)
    leftfin=ribs(L,'XZ',12.6,2.4,0,1.7,.43)
    fe('FE_horizontal_fins',leftfin,'rim',.66,.37)
    def chevrons(p,f,d):
        all=[]
        for side,xsl,band in [(1,1,rect(0,75,290,150)),(-1,-1,rect(0,0,290,75))]:
            clip=p.intersection(band)
            all+=ribs(clip,'XZ',f,d,xsl*.94,2.55,.57,75)
        return all
    fe('FE_chevron_fins',chevrons(R,1.4,24.4),'#585d60',.77,.32)
    fe('FE_fin_shadow',polyxz(right,26,.38,8),'dark',.30,.6)
    tri=Polygon([(91,23.2),(177,23.2),(134.25,66.3)])
    fe('FE_centre_herringbone',chevrons(tri,1,34)+chevrons(affinity.scale(tri,1,-1,origin=(134,75)),1,34),'gloss',.66,.39)
    fe('FE_center_web',rect3(129,14,65,10,16,20),'matte')
    # Rounded fan rings are separate from the FE centre rail.
    for name,xc,yy,rev in [('intake',67,1.05,False),('exhaust',202,28,True)]:
        ring=cyl(xc,yy,75,46.9,11,'Y').cut(cyl(xc,yy-1,75,45.7,14,'Y'))
        fe('FE_'+name+'_ring',ring,'ink',.49,.36)
        hubfan(g,'FE_'+name,(xc,yy+.2,75),45.1,10.85,'Y',7,rev,15.1)
    # OEM bracket and mounting tab budget. Connector centres approximate.
    br=prism((11.64,3,.53),(12.5,41.74,119.7))
    br=br.cut(rect3(11,2.5,0,2,40,11))
    for zz in [33,52.8,72.6,92.4]:
        br=br.cut(rect3(11,26.1,zz,2,9.7,17.2,1.2,'X'))
        br=br.cut(rect3(11,6.8,zz,2,16.7,17.2,.9,'X'))
    br=comp(br,*(rect3(11.64,yy,.53,.86,9.5,10.47,1.1,'X') for yy in (7,26)))
    fe('FE_bracket_2_slot',br,'rim',.76,.36)
    flange=prism((.57,1.3,119.7),(12,43.21,120.6))
    for yy in [9,29.32]:
        flange=flange.cut(cyl(5.5,yy,119,2.25,2))
    fe('FE_return_lip',flange,'rim',.75,.36)
    fe('FE_edge_fingers',comp(rect3(55,36.7,15,12,1.6,8),rect3(69,36.7,15,74,1.6,8)),'gold',.72,.39)
    fe('FE_16_contact',rect3(139.15,25.8,119,19.7,10.5,8,1.1),'ink',.18,.5)
    for zz in (59.5,90.5):
        fe('FE_end_fastener_'+str(int(zz)),cyl(255.8,30,zz,2.25,.2,'X'),'dark')
def make_board():
    def mb(*a):return add('board',*a)
    pcb=prism((14.5,29.76,9.9),(184.5,199.76,11.5),2.4)
    for x,y in [(47.52,36.1),(24.66,193.4),(179.6,36.1),(179.6,193.4)]:
        pcb=pcb.cut(cyl(x,y,9.6,1.9,3))
        mb('MB_post_'+str(int(x))+'_'+str(int(y)),cyl(x,y,2,3.05,7.9),'rim')
    mb('B650I_EDGE_plan',pcb,'pcb',.14,.47)
    mb('AM5_backplate',rect3(54,98,6,90,85,3.9,6),'ink')
    mb('AM5_retention',rect3(71.5,113,11.5,55,55,6,3),'rim')
    mb('R7_7700_IHS',rect3(79,120.5,17.5,40,40,2,2),'silver',.79,.36)
    shield=rect3(13,41.8,8,1.35,157,44.4,1.35,'X')
    for yy in [53,75,97,119,141,163]:
        shield=shield.cut(rect3(12,yy,17,3,15,20,1.2,'X'))
    mb('MB_rear_IO_shield',shield,'matte')
    mb('IO_VRM',rect3(15,47,11.5,34,138,43,3,'Z',.5),'#575e64',.59,.39)
    mb('IO_heatsink_ribs',[rect3(18+2.25*i,58,54.5,.8,125,.5) for i in range(13)],'rim')
    mb('NVMe_M2_1',rect3(61,45,11.5,82,38,20,2,'Z',.5),'#73797e',.6,.45)
    mb('M2_top_fan',cyl(120,64,31.5,16,2.5),'ink')
    slot=rect3(54,33.1,11.5,96,8.8,11.5,.8)
    slot=slot.cut(rect3(54.8,36.5,14.9,88.4,2.0,9))
    mb('PCIe_x16',slot,'titan')
    mb('DIMM_2x24_visual',[rect3(x,54,11.5,6.5,142,46,1.1) for x in (150.5,160.5)],'ink',.3,.45)
    mb('DIMM_edges',[rect3(x,58,57.0,3.2,134,.5,1) for x in (152.15,162.15)],'rim')
    mb('ATX24',rect3(169,123,11.5,15,52,36,1.3),'matte')
    mb('EPS8',rect3(24,188,11.5,17,10,35.5,1.4),'matte')
    def cpu(*a):return add('cpu',*a)
    cpu('NH_D9L_base',rect3(76,120,19.5,46,41,11,2),'rim')
    for i,x in enumerate((51.5,112.5)):
        cpu('NH_D9L_stack_'+str(i),[rect3(x,93,37.5+n*1.86,34,95,.55,1.9) for n in range(47)],'gloss',.65,.32)
        cpu('NH_D9L_plate_'+str(i),rect3(x,93,125,34,95,1.1,2,'Z',.25),'gloss',.68,.29)
        cpu('NH_D9L_pipes_'+str(i),[cyl(x+11+(n%2)*11,108+n*21.8,30.5,3,99) for n in range(4)],'powder',.67,.29)
    f=rect3(86.5,94.5,32,25,92,92,5,'X').cut(cyl(85,140.5,78,44,29,'X'))
    cpu('NF_A9_shroud',f,'matte',.15,.48)
    hubfan('cpu','NF_A9',(88,140.5,78),43.5,22,'X',7,True)
def make_psu():
    def p(*a):return add('psu',*a)
    s=prism((191.5,99,10.5),(255,199,135.5),1.6,'Y',.42)
    s=s.cut(cyl(237,149,73,45,20,'X'))
    p('SF750_2024_reference',s,'matte',.36,.45)
    p('SFX_fan_cavity',cyl(237,149,73,44.9,.3,'X'),'dark')
    hubfan('psu','SF92',(238,149,73),43.4,13,'X',7,True,14)
    p('SFX_original_grille',[cyl(253,149,73,r,.88,'X').cut(cyl(252.9,149,73,r-.94,1.2,'X')) for r in np.arange(15.,45.1,4.8)],'rim',.55,.37)
    p('SFX_guard_arms',[rect3(254,148.5,28,.94,1,90),rect3(254,104,72.5,.94,90,1)],'rim')
    p('SFX_AC_port',rect3(203,199,23,24,1.5,32,1.8,'Y'),'ink')
    p('SFX_rocker',rect3(232,199,28,15,1,23,1.3,'Y'),'ink')
    p('SFX_rear_vents',[rect3(196,199,66+n*3.6,54,.25,2) for n in range(18)],'dark')
    p('Type5_plug_bodies',[rect3(x,78,z,w,21,d,1,'Y') for x,z,w,d in [(197,20,16,32),(218,20,16,22),(236,53,13,17),(199,105,16,19),(219,105,16,19)]],'ink',.18,.44)
    add('wire','GPU_direct_elbow',comp(rect3(138,25,127,22,14,18.85,1.6),rect3(138,39,136.5,22,15,9.35,1.3,'Y')),'ink',.16,.49)
    # Schematic lanes. The power elbow clears the fan disk above the exhaust before it travels sideways.
    ribbons=[]
    for i in range(8):
        j=i-3.5
        ribbons.append(wire([(149+2*j,54,141),(151+2*j,62,141.3),(165+2*j,68,140),(191+2*j,69+i*.36,138),(205+2*j,68,132),(207+2*j,68,117),(207+2*j,78,115)],.9))
    for i in range(10):
        j=i-4.5
        ribbons.append(wire([(204,78,33+1.7*j),(204,68,30+1.6*j),(196,65,24+1.6*j),(184+1*j,80,24+1.5*j),(179+.8*j,107,47+1.05*j),(177+.8*j,124,62+.55*j),(176+.75*j,134+2*j,60),(176+.8*j,137+2*j,47.5)],.78))
    add('wire','Power_paths_illustrative',trimesh.util.concatenate(ribbons),'wire',.2,.54)
if __name__=='__main__':
    make_fe();make_board();make_psu()
    from shell import make_shell
    make_shell()
    print('Geometry built',time.time()-start)
    finish()
