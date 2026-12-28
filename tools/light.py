import mitsuba as mi, drjit as dr, json, math, sys, numpy as np
from pathlib import Path
mi.set_variant('llvm_ad_rgb')
dr.set_thread_count(10)
T=mi.ScalarTransform4f
parts=json.load(open('work/groups.json'))
def rgb(h):
    return [pow(int(h[i:i+2],16)/255.,2.18) for i in (1,3,5)]
def shot(name,W,spp):
    H=round(W*.69)
    cam,target,fov=([.563,-.594,.396],[.129,.089,.062],30.3)
    if name=='face':cam,target,fov=([.16,-.76,.088],[.13,.09,.074],21.6)
    if name=='reveal':cam,target,fov=([.42,-.378,.722],[.13,.093,.060],30.5)
    if name=='exploded':cam,target,fov=([.565,-.788,.745],[.136,.076,.11],34.)
    if name=='back':cam,target,fov=([-.51,.43,.404],[.123,.100,.06],34)
    if name=='end':cam,target,fov=([.873,-.19,.32],[.129,.089,.068],27.3)
    if name=='flat':cam,target,fov,H=([.681,-.841,.49],[.153,.033,.150],28.,round(W*.89))
    if name=='flat_back':cam,target,fov,H=([-.388,.85,.494],[.147,.03,.149],29.7,round(W*.89))
    if name=='flat_open':cam,target,fov,H=([.487,-.857,.475],[.155,.033,.15],29.4,round(W*.89))
    if name=='slim':cam,target,fov,H=([.605,-.765,.435],[.15,.052,.079],27.2,round(W*.69))
    if name=='slim_back':cam,target,fov,H=([-.441,.74,.379],[.15,.052,.079],28.8,round(W*.69))
    if name=='slim_open':cam,target,fov,H=([.485,-.638,.466],[.15,.052,.079],30,round(W*.69))
    if name=='vertical':cam,target,fov,H=([.575,-.636,.438],[.073,.094,.134],24.5,round(W*1.08))
    if name=='vertical_back':cam,target,fov,H=([-.46,.84,.46],[.073,.094,.134],26.6,round(W*1.08))
    if name in ('tower','tower_inside'):cam,target,fov,H=([.61,-.734,.395],[.073,.095,.134],25.2,round(W*1.07))
    if name=='flex':cam,target,fov,H=([.535,-.736,.361],[.074,.094,.124],22.9,round(W*1.07))
    if name=='flex_inside':cam,target,fov,H=([.822,-.342,.432],[.074,.098,.128],24.1,round(W*1.07))
    if name=='flex_back':cam,target,fov,H=([-.451,.804,.505],[.074,.1,.124],25.8,round(W*1.07))
    params={'type':'scene','integrator':{'type':'path','max_depth':6,'hide_emitters':True},
    'sensor':{'type':'perspective','to_world':T.look_at(origin=cam,target=target,up=[0,0,1]),'fov':fov,
              'sampler':{'type':'independent','sample_count':spp},
              'film':{'type':'hdrfilm','width':W,'height':H,'pixel_format':'rgb','rfilter':{'type':'gaussian'}}},
    'sweep':{'type':'rectangle','to_world':T.translate((.1,.05,-.0002))@T.scale(100),'bsdf':{'type':'diffuse','reflectance':{'type':'rgb','value':[.37,.39,.41]}}},
    'fill':{'type':'constant','radiance':{'type':'rgb','value':[.64,.65,.66]}}}
    lights=[
        ((-.23,-.32,.51),(.12,.04,.10),(.32,.18,1),[3.65,3.65,3.55]),
        ((.55,-.115,.37),(.23,.08,.10),(.085,.28,1),[3,3.05,3.18]),
        ((-.14,.34,.35),(.13,.07,.08),(.295,.075,1),[5.,5.,5.]),
        ((.26,.31,.13),(.16,.09,.09),(.2,.07,1),[1.85,1.86,1.9])]
    for i,(p,t,dim,power) in enumerate(lights):
        if name in ('tower','tower_inside','vertical','vertical_back','flex','flex_inside','flex_back') and i==2:power=[1.85,1.86,1.92]
        params['light'+str(i)]={'type':'rectangle','to_world':T.look_at(origin=p,target=t,up=(0,0,1))@T.scale(dim),'emitter':{'type':'area','radiance':{'type':'rgb','value':power}}}
    for i,p in enumerate(parts):
        delta=(0,0,0)
        if name in ('flat_open','reveal','slim_open','tower_inside','flex_inside') and p['group'] in ('case','airtrim','lid'):continue
        if name=='flex_inside' and p['group']=='stand':continue
        if name=='exploded':
            delta={'gpu':[0,-.109,.018],'cpu':[0,.018,.082],'psu':[.085,.009,.018],'board':[0,0,.018],'lid':[0,0,.173],'wire':[.028,0,.05]}.get(p['group'],[0,0,0])
            if p['group']=='airtrim':continue
            if p['group']=='case' and p['name']!='Base_tray':continue
        bsdf={'type':'principled','base_color':{'type':'rgb','value':rgb(p['color'])},
            'metallic':p['metal'],'roughness':p['rough']}
        params['m'+str(i)]={'type':'ply','filename':'work/mesh/'+p['name']+'.ply','to_world':T.translate(delta),'bsdf':{'type':'twosided','nested':bsdf}}
    scene=mi.load_dict(params)
    print('Rendering',name,W,spp,flush=True)
    a=mi.render(scene,spp=spp)
    mi.util.write_bitmap('work/'+name+'-'+str(W)+'.png',a,write_async=False)
    print('Rendered',flush=True)
shot(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
