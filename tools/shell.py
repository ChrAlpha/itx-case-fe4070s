from general import *
def make_shell():
    def main(*a):return add('case',*a)
    def panel(*a):return add('lid',*a)
    def vents(*a):return add('airtrim',*a)
    # Aluminium bezel. The display shroud forms the actual surface in the centre.
    rim=prism((0,0,0),(260,3.8,148),12,'Y',.65)
    opening=prism((10.4,-1,21.5),(257.5,5,128.5),12.2,'Y')
    rim=rim.cut(opening).cut(prism((0,1.15,4),(14,5,124)))
    rim=rim.cut(prism((9.5,1.2,0),(15.5,4.9,26)))
    def seam(points):
        x,z=points[0];u,v=points[1]
        f=.50
        return [(x-f,z),(x+f,z),(u+f,v),(u-f,v)]
    stripes=[seam([(84.5,22.1),(63,-1)]),seam([(84.5,125.9),(63,149)]),
             seam([(184,22.1),(205.5,-1)]),seam([(184,125.9),(205.5,149)])]
    for pts in stripes:rim=rim.cut(polyxz(pts,-.2,1.35))
    rim=rim.cut(cyl(230,0,10.4,4.92,1.2,'Y'))
    rim=rim.cut(cyl(216,0,10.4,.74,.36,'Y'))
    main('Face_bezel',rim,'frame',.73,.30)
    main('Power_key',cyl(230,.3,10.4,4.28,.9,'Y'),'edge',.72,.33)
    main('Key_witness',rect3(229.66,.18,10.65,.68,.12,2.5,.32,'Y'),'light',.49,.26)
    main('Status_pin',cyl(216,.05,10.4,.67,.28,'Y'),'silver',.6,.29)
    # Slot underneath the OEM bracket is open for its two toes.
    floor=prism((0,3.8,0),(260,202,2),5.0,'Z',.35)
    floor=floor.cut(prism((7.9,3.75,-1),(15.5,43.5,3),1.8)).cut(prism((41,83,-.5),(151,191,3),9))
    main('Base_tray',floor,'powder',.65,.36)
    main('Insulated_service_panel',prism((42,84,.5),(150,190,1.65),8),'matte',.35,.45)
    # Recessed left rib with an open I/O bay.
    left=prism((0,3.8,2),(2.2,202,146),5.5,'X',.48)
    # clear the bracket lip as well as display plugs and rear I/O shield
    left=left.cut(prism((-1,2,3),(3.5,46,125),3.4,'X'))
    left=left.cut(prism((-1,39,5),(3.5,201,56),1.5,'X'))
    slot=rect(69,62,195,139).buffer(-6).buffer(6,quad_segs=3)
    left=left.cut(polyyz(list(slot.exterior.coords)[:-1],-1,5))
    main('Output_end',left,'frame',.72,.32)
    vents('CPU_outlet',ribs(slot,'YZ',.48,1.72,-.31,4.4,1.16),'gloss',.6,.34)
    main('Output_upper_bar',rect3(2.2,45.8,56,10.4,151.4,4,.75,'Y'),'powder')
    main('Bracket_seat',rect3(2.2,4,120.7,9.5,39.3,3,.5,'Y'),'powder')
    main('Bracket_stop',rect3(2.2,6,2,4.9,34.5,4,1.1),'matte')
    # The flow-through fan faces an open transverse duct at the front end of the PSU.
    right=prism((257.6,3.8,2),(260,202,146),6,'X',.5)
    outlet=rect(44,14,95.5,135).buffer(-8).buffer(8,quad_segs=3)
    right=right.cut(polyyz(list(outlet.exterior.coords)[:-1],257,4))
    right=right.cut(cyl(257,149,73,46.8,4,'X'))
    main('Intake_end',right,'frame',.68,.3)
    vents('Side_relief',ribs(outlet,'YZ',258,1.75,-.85,5.4,1.45),'rim',.61,.34)
    main('SF_reveal',cyl(257.5,149,73,46.76,2.2,'X').cut(cyl(257,149,73,45.65,4,'X')),'edge',.69,.3)
    main('Tail_cradle',rect3(256.45,6,33,1.15,31,84,4,'X'),'matte',.32,.5)
    # The panel returns at +Y leave the SF switch and AC socket facing outward.
    rear=prism((2.2,200,2),(257.6,202,146),5,'Y',.4)
    rear=rear.cut(prism((190,199,9),(256.5,203,137),2,'Y'))
    cold=rect(17,31,185,131).buffer(-5).buffer(5,quad_segs=2)
    rear=rear.cut(polyxz(list(cold.exterior.coords)[:-1],199,4))
    main('AC_end',rear,'frame',.63,.35)
    vents('Rear_intake',ribs(cold,'XZ',200.3,1.55,.38,5.1,1.25),'gloss',.62,.37)
    main('PSU_shelf',rect3(188.5,98,8.3,68,101,2.2,2),'powder')
    main('PSU_upper_lip',rect3(188.5,99,135.5,68,101,2.3,2),'powder')
    # Lid, with a local recess for the right-angle plug and an unbroken exhaust slot.
    lid=prism((0,3.8,146),(260,202,148),7,'Z',.5)
    lid=lid.cut(prism((133,20,145),(165,63,149),3.5))
    v1=Polygon([(12,48),(111,48),(150,88),(12,88)]).buffer(-4).buffer(4,quad_segs=4)
    v2=Polygon([(168,45),(249,45),(249,90),(177,90),(167,79),(167,65)]).buffer(-3).buffer(3,quad_segs=3)
    v3=Polygon([(12,94),(155,94),(180,120),(180,191),(12,191)]).buffer(-5.5).buffer(5.5,quad_segs=4)
    for j,v in enumerate([v1,v2,v3]):
        lid=lid.cut(polyxy(list(v.exterior.coords)[:-1],145,4))
        topbars=ribs(v,'XY',146.05,1.58,1.035 if j==0 else -1.035,6.35,1.68,3.2)
        panel('Lid_vanes_'+str(j),topbars,'#42464a',.70,.34)
    panel('Power_relief',prism((134,21,147),(164,62,147.96),3.1,'Z',.15),'powder',.65,.34)

    # Fine countersunk witnesses, kept clear of the fans
    for x,y in [(8.3,12),(251,12),(8.3,195),(251,195)]:
        lid=lid.cut(cyl(x,y,147.79,1.77,.4))
        panel('Top_fastener_%d_%d'%(x,y),cyl(x,y,147.8,1.7,.2),'matte',.48,.32)
    panel('Lift_off_top',lid,'frame',.68,.35)
