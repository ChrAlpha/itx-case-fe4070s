from pathlib import Path
from itertools import combinations,permutations,product
import math,json
import numpy as np
from shapely.geometry import Point,box
from shapely.ops import unary_union
import flex
OUT=Path('export')
OUT.mkdir(exist_ok=True)
def sideways_boxes(blocks):
    return {k:((300-b[2],a[1],a[0]),(300-a[2],b[1],b[0])) for k,(a,b) in blocks.items()}
def vol(d):return math.prod(d)*1e-6
def check(dims,blocks):
    def overlap(a,b):
        return np.minimum(a[1],b[1])-np.maximum(a[0],b[0])
    for k,(a,b) in blocks.items():
        assert np.all(np.array(a) >= 0) and np.all(np.array(b)<=dims) and np.all(np.subtract(b,a)>0), k
    tests=list(combinations(blocks,2))
    conflicts={str((a,b)):overlap(blocks[a],blocks[b]).tolist() for a,b in tests if np.all(overlap(blocks[a],blocks[b])>1e-7)}
    assert not conflicts,conflicts
    return {'dims_mm':dims,'liters': round(vol(dims),6),'non_overlapping_boxes':blocks,'pair_count':len(tests),'conflicts':conflicts}
direct={
'FE_body':((12.5,0,23),(256,41,127)),
'FE_tongue':((55,36.7,15),(143,38.3,23)),
'FE_retaining_tab':((.57,1.3,119.7),(12,43.21,120.6)),
'FE_bracket':((11.64,3,0.53),(12.5,41.74,119.7)),
'GPU_20_elbow':((136,24,127),(162,55,147)),
'B650I':((14.5,29.76,9.9),(184.5,199.76,11.5)),
'AM5_backplate':((54,98,6),(144,183,9.9)),
'AM5_and_IHS':((71.5,113,11.5),(126.5,168,19.5)),
'NH_D9L':((51.5,93,19.5),(146.5,188,129.5)),
'VRM_IO':((13,41.8,11.5),(50,185,55)),
'EPS':((23,187,11.5),(42,199,47)),
'DDR5_estimate':((150.5,54,11.5),(167,196,57.5)),
'ATX24':((169,123,11.5),(184,175,50)),
'M2':((61,45,11.5),(143,83,34)),
'SFX':((191.5,99,10.5),(255,199,135.5)),
'PSU_DC_24':((191.5,75,10.5),(255,99,135.5))}
# Give the GPU tongue an explicit void within the slot; no physical double count.
sandwich={
'FE_body':((39.5,1,53.5),(143.5,42,297)),
'FE_tongue':((143.5,37.7,96),(151.5,39.3,184)),
'FE_bracket':((46.8,4,52.64),(165.97,42.74,53.5)),
'FE_tab':((45.9,2.3,41.57),(46.8,44.21,53)),
'FE_36_power':((3.5,24,174),(39.5,40,203)),
'riser_PCB':((155,30,87),(157,43,198)),
'B650I':((2,60.9,128),(172,62.5,298)),
'backplate':((18.76,57.9,168.5),(103.76,60.9,258.5)),
'AM5':((33.76,62.5,186),(88.76,70.5,241)),
'AXP90_X36':((13.76,70.5,166),(108.76,106.5,261)),
'DDR5_low':((5.76,62.5,145.5),(147.76,101.5,162)),
'SFX':((72,43,2),(172,106.5,127)),
'PSU_DC':((48,44,10),(72,106,120))}
planar={
'FE_body':((52.5,1,23),(296,42,127)),
'FE_tongue':((95,36,15),(183,38,23)),
'FE_bracket':((51.6,2,0.53),(52.5,41,120.6)),
'FE_tab':((40.57,1,119.7),(51.6,42.9,120.6)),
'GPU_20_elbow':((176,21,127),(202,53,147)),
'riser_PCB':((85,29,9.5),(189,43,11.5)),
'riser_lower':((63,43,11.5),(189,63,72)),
'riser_upper':((42,43,72),(172,63,132)),
'B650I':((2,55.8,132),(172,57.4,302)),
'AM5':((59,47.8,215.24),(114,55.8,270.24)),
'AXP90_X47':((39,0.8,195.24),(134,47.8,290.24)),
'SFX':((173.5,.75,202.5),(298.5,64.25,302.5)),
'PSU_DC':((173.5,1,178.5),(298.5,64,202.5))}
old={'board':((3,58,131),(173,59.6,301)),'AM5_backplate':((37,55,183),(117,58,244)),'carrier_L':((3,55,131),(8,57,301)),'carrier_R':((168,55,131),(173,57,301))}
def airflow(b,c,y0,rt=46):
    # Projection of an ideal fan disk on the XZ plane, swept in +Y. The case opening counts separately.
    disk=Point(*c).buffer(rt,quad_segs=1024)
    remain=disk; seen=[]
    for name,((x,y,z),(u,v,w)) in sorted(b.items(), key=lambda kv:kv[1][0][1]):
        if y<y0-1e-7:continue
        area=remain.intersection(box(x,z,u,w)).area
        if area>.001:
            seen.append({'next_solid':name,'clear_mm':round(y-y0,3),'projected_percent':round(area/disk.area*100,3)})
            remain=remain.difference(box(x,z,u,w))
    return {'axis':'+Y','xz':c,'R':rt,'y_start':y0,'projected_ray_hits':seen,'open_percent':round(remain.area/disk.area*100,3)}
def flex_budget():
    # Apply the same rigid rotation and translation as the CAD assembly.
    def upright_box(a, b):
        return ((a[2], a[1]+2.5, flex.DIMS[2]-b[0]),
                (b[2], b[1]+2.5, flex.DIMS[2]-a[0]))

    boxes = {k: upright_box(*box) for k, box in direct.items()
             if k not in ('SFX', 'PSU_DC_24', 'GPU_20_elbow')}
    boxes.update(Flex_ATX=flex.PSU, DC_exit=flex.DC, GPU_elbow=flex.ELBOW,
                 Flat_lead=flex.BRIDGE)
    result = check(flex.DIMS, boxes)
    result['air'] = airflow(boxes, (75, 57), 43.5)
    result['air']['center_to_rear_inner_plane_mm'] = 202.8 - 43.5
    result['air']['scope'] = ('Projected boxes only, excluding wire sweeps, frame, '
                              'grille and fan hub. Not an airflow rate.')
    result['desk_cm2'] = flex.DIMS[0] * flex.DIMS[1] / 100
    result['stack_mm'] = {
        'width_board_seated_card_power_lid': [11.5, 115.5, 20, 1.5],
        'depth_bezel_gap_card_to_board_clearance_rear': [1.5, 1, 199.76, .54, 1.2],
        'height_head_shroud_tip_pad_base_feet': [12.5, 243.5, 1, 1.2, .8],
    }
    np.testing.assert_allclose(list(map(sum, result['stack_mm'].values())), flex.DIMS)
    result['arithmetic_only'] = {}
    for label, dims in (
        ('bare_direct_with_20_mm_allowance', (147, 199.76, 255.43)),
        ('centered_bezel_with_feet', (148.5, 204, 269.3)),
        ('conventional_36_mm_allowance', (164.5, 204, 259)),
    ):
        result['arithmetic_only'][label] = {'dims_mm': dims, 'liters': round(vol(dims), 8)}
    return result


def enumeration():
    # Every axis-aligned packing has a separating axis and order for each pair.
    # Minimise extents via longest paths per axis, keeping the board's orientation fixed.
    best={}
    for ag,ap in product(permutations((244,112,41)),permutations((125,100,63.5))):
        shapes=[(170,170,49),ag,ap]
        for rels in product(range(6),repeat=3):
            sep=[[] for _ in range(3)]
            for (a,b),t in zip([(0,1),(0,2),(1,2)],rels):
                if t>2:a,b=b,a
                sep[t%3].append((a,b))
            dims=[]
            for ax in range(3):
                pos=[0]*3
                for i in range(2):
                    for a,b in sep[ax]:pos[b]=max(pos[b],pos[a]+shapes[a][ax])
                if any(pos[b]<pos[a]+shapes[a][ax] for a,b in sep[ax]):break
                dims.append(max(p+s[ax] for p,s in zip(pos,shapes)))
            if len(dims)!=3: continue
            kind='other'
            if ag[2]==41 and ap[2]==63.5:
                kind='flat' if not sep[2] else 'parallel'
            if kind not in best or vol(dims)<best[kind]['L']:
                best[kind]=dict(dims=dims,L=round(vol(dims),6),oriented_blocks=shapes,axes=sep)
    return best
r={'scope':'External AABB in mm, excluding detachable external plugs. Equipment layout only. Nominal not measured. No manufacturing fit, insertion, electrical, thermal or noise sign-off.',
'v01':{'dims_mm':[176,108,304],'liters':5.778432,'air':airflow(old,(59,251),43)},
'direct':check([260,202,148],direct),
'flex':flex_budget(),
'sandwich':check([300,107,174],sideways_boxes(sandwich)),
'flat':check([300,65,304],planar),
'direct_alternates':{str(a):round(vol(a),6) for a in [[244,197.85,125],[244,197.85,135.5],[248,202,148],[260,202,164],[260,202,168],[284,202,148],[260,202,128],[260,202,150]]},
'screen_only_3_boxes':enumeration(),
'limits':['Component reservations are estimates. GPU and riser sockets intentionally left out of box tests where they receive a mating edge. Cables beyond local reservations, screw bosses, IO ports and removal paths require a physical test.','The fan disk model only estimates obstruction by listed blocks. It excludes the hub, frame edge, wires and actual ventilation performance. Large distances do not imply large airflow.','v01 uses its own approximate coordinates. Other fan positions and 92 mm diameter are for comparison only.']}
r['direct']['air']=airflow(direct,(202,75),41)
r['sandwich']['air']=airflow(sideways_boxes(sandwich),(57,91.5),42)
r['flat']['air']=airflow(planar,(242,75),42)
r['direct']['sensitivity']=[]
for plus in (0,5,10,15):
    b=direct.copy()
    b['PSU_DC_24']=((191.5,75-plus,10.5),(255,99,135.5))
    r['direct']['sensitivity'].append({'plug_plus_cable_depth_mm':24+plus, 'axis_clearance_mm':34-plus, 'disk':airflow(b,(202,75),41)})
for k in ['v01','direct','sandwich','flat']:print(k,r[k]['liters'],r[k]['air'])
print(r['screen_only_3_boxes'],r['direct_alternates'])
(Path('work')/'latest.json').write_text(json.dumps(r,indent=2))
