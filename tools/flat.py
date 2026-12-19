from model import *
import general
from scipy.interpolate import PchipInterpolator
def reposition(p,translation,rz=0,rx=0,ry=0):
    ar=np.eye(4);shp=p.get('shape')
    for deg,axis in [(rz,(0,0,1)),(rx,(1,0,0)),(ry,(0,1,0))]:
        if not deg:continue
        ar=trimesh.transformations.rotation_matrix(np.deg2rad(deg),axis)@ar
        if shp:shp=shp.rotate((0,0,0),axis,deg)
    ar[:3,3]=translation
    if shp:p['shape']=shp.translate(translation)
    else:p['mesh'].apply_transform(ar)
def make_flat():
    make_fe();make_board();make_psu()
    for p in list(parts):
        if p['group']=='gpu':
            reposition(p,(40,1,0))
        elif p['group']=='board' and not p['name'].startswith('MB_post'):
            reposition(p,(-12.5,67.3,102.24),rx=90)
        elif p['group']=='psu':
            reposition(p,(309,255.75,103.5),rz=-90,ry=-90)
        elif p['name']=='GPU_direct_elbow':
            reposition(p,(40,1,0))
        else:parts.remove(p)
    board=lambda *a:add('board',*a)
    cpu=lambda *a:add('cpu',*a)
    for x,z in [(35.02,138.34),(12.16,295.64),(167.1,138.34),(167.1,295.64)]:
        board('MB_column_'+str(int(x))+'_'+str(int(z)),cyl(x,57.4,z,3,7,'Y'),'rim')
    # NB cooler installed height along -Y, nominal underside of the AM5 lid is on the board.
    cpu('X47_base',rect3(65,42.6,222,43,5.2,42,4,'Y'),'copper')
    cpu('X47_fins',[rect3(40.2+2.01*i,15.8,195.5,.43,26.8,94.5) for i in range(47)],'#956b4c',.63,.4)
    cpu('X47_pipes',[cyl(40,33,z,3,93,'X') for z in (213,231,254,273)],'copper')
    frame=rect3(40.5,.8,196.74,92,15,92,4,'Y').cut(cyl(86.5,0,242.74,44,17,'Y'))
    cpu('TL_9015_frame',frame,'matte',.2,.47)
    hubfan('cpu','TL_9015',(86.5,1.55,242.74),43.45,12,'Y',9,False,14)
    rise=lambda *a:add('riser',*a)
    rise('PCIe_4_base_reservation',rect3(85,29,9.5,104,14,2,1.7),'pcb')
    slot=rect3(93,34.1,11.5,95,8.8,11.5,.95).cut(rect3(94.8,37.5,14.9,88.4,2,9))
    rise('PCIe_4_socket_reservation',slot,'rim')
    rise('PCIe_4_tongue',rect3(42.5,31.5,138.94,88,20.7,1.6),'pcb')
    # Discrete strips show routing extent only. Flat cable bend and terminations are unverified.
    path=np.array([[0,33,138.94],[0,33,136.4],[0,34,134.3],[0,36,133],[0,42,132.5],[0,45.5,131.4],[0,47,129],[0,48,124],[10,49,99],[26,50,73],[41,50,54],[52.5,49,29],[52.5,48,18],[52.5,46,14],[52.5,43,11]])
    arc=np.insert(np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1)),0,0)
    cable=PchipInterpolator(arc,path)(np.linspace(0,arc[-1],150))
    print('Riser centre path',np.round(np.linalg.norm(np.diff(cable,axis=0),axis=1).sum(),2))
    vs=[];fs=[]
    for i in range(10):
        s0=42.5+i*8.8;n=len(vs)
        for j,(x,y,z) in enumerate(cable):
            vs.extend([(s0+x,y,z),(s0+x+8.2,y,z)])
            if j:
                u=n+j*2
                fs.extend([(u-2,u-1,u),(u,u-1,u+1)])
    rise('PCIe_lane_illustration',trimesh.Trimesh(vs,fs,process=False),'#333b43',.18,.5)
    # Power cable interpolates inside the gap below the SFX, to the right of the board.
    spans=[]
    for i in range(8):
        a=i-3.5
        spans.append(wire([(189+2*a,55,141),(192+2*a,58,151),(201+1.5*a,54,161),(198+1.25*a,49,172),(195+1.35*a,49,181.5)],.85))
    for i in range(10):
        a=i-4.5
        spans.append(wire([(275+2*a,51,181.5),(274+2*a,49,170),(260+1.5*a,43,160),(229+1*a,24,157+.95*a),(192+1*a,14,166+a),(172+.78*a,13,184+1.5*a),(164+.65*a,12,204+1.3*a),(164+.82*a,12,237+1.8*a),(163+.82*a,19.8,245+1.8*a)],.68))
    add('wire','Flat_power_paths',trimesh.util.concatenate(spans),'wire',.22,.45)
def flat_case():
    def shell(*a):return add('case',*a)
    def face(*a):return add('lid',*a)
    def vent(*a):return add('airtrim',*a)
    outer=prism((0,0,0),(300,.6,304),5,'Y',.14)
    outer=outer.cut(prism((51,-1,21.5),(297.5,2,128.5),12.2,'Y'))
    for x,z,r in [(86.5,242.74,45.4),(236,252.5,46.0)]:
        outer=outer.cut(cyl(x,-1,z,r,3,'Y'))
    # vents share the exact half-angle of the central X on the graphics card
    cuts=[]
    for a in [Polygon([(6,178),(6,135),(124,135),(84,178)]),Polygon([(127,143),(166,183.6),(92,183.6)]),Polygon([(134,135),(219,135),(176,177.7)]),Polygon([(184,181.5),(228,137),(290,137),(290,198),(199,198)])]:
        a=a.buffer(-3).buffer(3,quad_segs=3)
        outer=outer.cut(polyxz(list(a.exterior.coords)[:-1],-1,3))
        cuts.append(a)
    outer=outer.cut(cyl(25,-.5,75,6.85,2,'Y'))
    face('Planar_face',outer,'frame',.68,.31)
    for j,v in enumerate(cuts):
        face('Planar_diagonals_'+str(j),ribs(v,'XZ',.10,.65,.98 if j%2==0 else -.98,5.72,1.56,2),'rim',.68,.35)
    for x,z,r in [(86.5,242.74,45.4),(236,252.5,46)]:
        face('Polished_reveal_'+str(int(x)),cyl(x,.07,z,r,.48,'Y').cut(cyl(x,-.2,z,r-.63,1.2,'Y')),'edge')
    face('Flush_key',cyl(25,.18,75,6.5,2.42,'Y'),'titan',.67,.3)
    # Skin remains thin around the unmodified SFX shell.
    rear=prism((0,64.4,0),(300,65,304),5,'Y',.15)
    rear=rear.cut(cyl(242,63,75,50,3,'Y'))
    region=rect(9.5,145,153,279).buffer(-9).buffer(9,quad_segs=3)
    rear=rear.cut(polyxz(list(region.exterior.coords)[:-1],64,2))
    shell('Planar_spine',rear,'powder',.67,.34)
    vent('Back_vents',ribs(region,'XZ',64.4,.55,-.52,6,1.66),'rim',.6,.36)
    shell('FE_back_ring',cyl(242,63,75,50,1.8,'Y').cut(cyl(242,62,75,49,4,'Y')),'edge')
    shelf=prism((0,.6,0),(300,64.4,2),4,'Z',.35).cut(prism((49,.3,-1),(55,44,2.4),1.1))
    shell('Lower_foot',shelf,'frame',.71,.35)
    shell('Left_pillar',prism((0,1,120),(2,64,139),3,'X'),'frame')
    shell('Left_lower_guide',rect3(0,.6,2,2,63.8,9,2,'X'),'frame')
    shell('Right_pillar',rect3(299,.6,2,1,63.8,300,2,'X'),'frame')
    arch=rect3(1,.6,302.5,171,63.8,1.5,2).cut(rect3(27,6,302,119,42,3,5))
    shell('Top_bridge',arch,'frame')
    vent('CPU_relief',ribs(rect(27,6,146,48).buffer(-5).buffer(5,quad_segs=4),'XY',302.6,1.15,.86,5.75,1.55),'rim')
    shell('FE_support',rect3(296.5,.6,35,2.5,40,81,3,'X'),'matte')
    shell('Split_rail',rect3(3,.6,129,168,22,2),'powder')
    shell('SFX_separator',rect3(172.3,.6,202,1,63.8,100,3,'X'),'powder')
if __name__=='__main__':
    make_flat()
    flat_case()
    finish('F59',(300,65,304))
