from pathlib import Path
import json, math, os, sys, itertools, numpy as np, trimesh, cadquery as cq
from shapely.geometry import box as rect, Polygon
from shapely import affinity
OUT=Path('export')
M=Path('work/mesh')
for p in (OUT,M):p.mkdir(exist_ok=True,parents=True)
V=cq.Vector
colors={'frame':'#363a3d','edge':'#62696d','matte':'#1a1d20','rim':'#595d61','powder':'#282b2e','ink':'#16181b','titan':'#8d9599','gloss':'#393b3e','dark':'#101215','fan':'#202327','wire':'#22252a','silver':'#afb6bc','pcb':'#212b29','gold':'#b79957','light':'#bddfdd','hub':'#494c50','copper':'#946345'}
parts=[]
def prism(a,b,r=0,axis='Z',ch=0):
    dims=np.subtract(b,a).tolist()
    wp=cq.Workplane("XY").box(*dims,centered=(False,False,False))
    if r:wp=wp.edges('|'+axis).fillet(r)
    if ch:wp=wp.faces('>'+axis+' or <'+axis).edges().chamfer(ch)
    return wp.val().translate(a)
def rect3(x,y,z,l,w,h,r=0,ax='Z',ch=0):return prism((x,y,z),(x+l,y+w,z+h),r,ax,ch)
def cyl(x,y,z,r,h,ax='Z'):
    return cq.Solid.makeCylinder(r,h,V(x,y,z),V(*{'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax]))
def polyxz(pts,y,d,rad=0,bev=0):
    w=cq.Workplane('XZ',origin=(0,y,0)).polyline(pts).close().extrude(-d)
    if rad:w=w.edges('|Y').fillet(rad)
    if bev:w=w.faces('<Y or >Y').edges().chamfer(bev)
    return w.val()
def polyyz(pts,x,d):return cq.Workplane('YZ',origin=(x,0,0)).polyline(pts).close().extrude(d).val()
def polyxy(pts,z,d):return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().extrude(d).val()
def comp(*shapes):return cq.Compound.makeCompound(list(shapes))
def add(group,label,shape,color='frame',metal=.55,rough=.33):
    if isinstance(shape,list):shape=comp(*shape)
    ismesh=isinstance(shape,trimesh.Trimesh)
    if not ismesh and not shape.isValid():raise ValueError(label+" invalid")
    parts.append(dict(group=group,name=label,color=colors.get(color,color),metal=metal,rough=rough,**({'mesh':shape} if ismesh else {'shape':shape})))
    return shape
def ribs(clip,plane,a,d,tilt=0,pitch=4,w=1.35,k=0):
    if isinstance(clip,list):clip=Polygon(clip)
    if clip.is_empty:return []
    xx,yy,xx1,yy1=clip.bounds
    ranges=[v-u*tilt-k for v in (yy,yy1) for u in (xx,xx1)]
    poly={'XY':polyxy,'XZ':polyxz,'YZ':polyyz}[plane]
    result=[]
    for i in range(math.floor((min(ranges)-w)/pitch),math.ceil(max(ranges)/pitch)+1):
        l0=xx-3;l1=xx1+3;r0=k+tilt*l0+i*pitch;r1=k+tilt*l1+i*pitch
        seg=clip.intersection(Polygon([(l0,r0),(l1,r1),(l1,r1+w),(l0,r0+w)]))
        if seg.is_empty:continue
        for ge in ([seg] if seg.geom_type=='Polygon' else seg.geoms):
            if ge.area>0.03:result.append(poly(list(ge.simplify(.001).exterior.coords)[:-1],a,d))
    return result
def hubfan(group,name,cen,r,dep,ax,n=7,rev=False,hub=14):
    x,y,z=cen
    def tr(x1,y1,z1):
        if ax=='Y':return (x+x1,y+z1,z+y1)
        if ax=='X':return (x+z1,y+x1,z+y1)
        return (x+x1,y+y1,z+z1)
    vecs=[]; faces=[]
    for i in range(n):
        nj,ni=11,21
        vstart=len(vecs)
        for j in range(ni):
            t=j/(ni-1)
            rad=(hub-.18)+(r-hub+.18)*t
            theta=2*math.pi*i/n+(.63*t-.21*math.sin(t*math.pi))*(1 if not rev else -1)
            span=2*math.pi/n*(.99-.33*t)
            for k in range(nj):
                u=k/(nj-1);a=theta+span*(u-.5)
                dz=dep*(.05+.11*t+(.81-.27*t)*u+.12*math.sin(u*math.pi))
                vecs.append(tr(rad*math.cos(a),rad*math.sin(a),dep-dz if rev else dz))
        for j in range(ni-1):
            for k in range(nj-1):
                a=vstart+j*nj+k
                faces.extend([[a,a+nj,a+nj+1],[a,a+nj+1,a+1]])
    add(group,name+'_blades',trimesh.Trimesh(vecs,faces,process=False),'fan',.25,.46)
    add(group,name+'_rotor',cyl(x,y,z,hub,dep,ax),'hub',.72,.29)
    offset=dep-.55 if rev else .05
    a=tr(0,0,offset);b=tr(0,0,offset-.15)
    annulus=cyl(*a,hub+.95,.5,ax).cut(cyl(*b,hub+.15,.85,ax))
    add(group,name+'_outer_ring',annulus,'rim',.73,.28)
    add(group,name+'_brushed',cyl(*tr(0,0,dep if rev else -.17),hub-1.15,.17,ax),'gloss',.73,.29)
def wire(points,r=.9):
    import scipy.interpolate as si
    pts=np.array(points)
    tck,u=si.splprep(pts.T,s=0,k=2)
    sample=np.linspace(0,1,len(pts)*10);p=np.array(si.splev(sample,tck)).T
    tang=np.array(si.splev(sample,tck,der=1)).T
    tang=tang/np.linalg.norm(tang,axis=1,keepdims=True)
    a=np.array([1,0,0.])
    if abs(np.dot(a,tang[0]))>.96:a=np.array([0,1.,0])
    v=[];f=[];ns=10
    ang=np.linspace(0,2*np.pi,ns,endpoint=False)
    for i,(tip,dir) in enumerate(zip(p,tang)):
        a-=np.dot(a,dir)*dir;a=a/np.linalg.norm(a)
        b=np.cross(dir,a)
        v.extend([tip+r*(a*np.cos(theta)+b*np.sin(theta)) for theta in ang])
        if i:
            for j in range(ns):
                p0=i*ns+j;p1=i*ns+(j+1)%ns
                f.extend([(p0-ns,p1-ns,p1),(p0-ns,p1,p0)])
    return trimesh.Trimesh(v,f,process=False)
def finish(layout='D77',dims=(260,202,148)):
    print('Tessellating',len(parts),flush=True)
    scene=trimesh.Scene()
    assembly=cq.Assembly(name=layout+'_Layout_only')
    objs=[]; group_bounds={}
    for i,p in enumerate(parts):
        n=p['name'];c=p['color'];g=p['group']
        rgb=[int(c[j:j+2],16) for j in (1,3,5)]
        if 'shape' in p:
            s=p['shape']
            assembly.add(s,name=n,color=cq.Color(*[v/255 for v in rgb]))
            vs,fs=s.tessellate(.12,.18)
            mesh=trimesh.Trimesh(vertices=np.array([v.toTuple() for v in vs]),faces=np.array(fs),process=False)
        else:mesh=p['mesh']
        lo,hi=mesh.bounds
        assert (lo>=-0.0001).all() and (hi<=np.array(dims)+.0001).all(), (n,lo,hi)
        if g not in group_bounds:group_bounds[g]=[lo,hi]
        else:group_bounds[g]=[np.minimum(lo,group_bounds[g][0]),np.maximum(hi,group_bounds[g][1])]
        mesh.apply_scale(.001)
        mesh.export(M/(n+'.ply'))
        mat=trimesh.visual.material.PBRMaterial(name=n,baseColorFactor=rgb+[255],metallicFactor=p['metal'],roughnessFactor=p['rough'],doubleSided=True)
        mesh.visual=trimesh.visual.TextureVisuals(material=mat)
        scene.add_geometry(mesh,node_name=n,geom_name=n,metadata={'group':g})
        obj={k:v for k,v in p.items() if k not in ('shape','mesh')}
        obj['t']=len(mesh.faces);obj['src']='CAD' if 'shape' in p else 'mesh'
        objs.append(obj)
    print({k:np.round(np.array(v),4).tolist() for k,v in group_bounds.items()})
    (M.parent/'groups.json').write_text(json.dumps(objs))
    scene.export(OUT/(layout+'.glb'))
    print('STEP',flush=True)
    assembly.export(str(OUT/(layout+'.step')))
    print('Done',len(objs),sum(i['t'] for i in objs),'triangles',flush=True)
