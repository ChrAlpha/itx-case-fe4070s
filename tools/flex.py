"""U78. Reuse the direct slot geometry, with the Flex ATX long axis upright."""
import trimesh
from shapely.geometry import Point, Polygon

from flat import reposition
from general import (
    add, comp, cyl, finish, hubfan, parts, polyxz, polyyz, prism, rect3, ribs, wire,
)
from model import make_board, make_fe

DIMS = (148.5, 204, 259)
PSU = ((59, 53, 106), (140.5, 93.5, 256))
DC = ((84.75, 53, 82), (114.75, 79, 106))
ELBOW = ((127, 26.5, 97), (147, 52, 123))
BRIDGE = ((141.5, 52, 97), (147, 99.5, 123))


def make_flex_psu():
    # Rotate the broad inlet face toward the FE backplate. The AC side is up.
    def psu(name, shape, color='matte'):
        return add('psu', name, shape, color)

    body = prism(*PSU, 1.1, 'Z', .25)
    body = body.cut(cyl(84, 73.25, 240, 17.6, 17))
    vents = [rect3(x, 52, z, 3.5, 2, 10, 1.2, 'Y')
             for x in range(67, 135, 6) for z in (114, 128)]
    psu('AP_MFATX80P868_reference', body.cut(comp(*vents)), '#555b60')
    psu('Flex_intake_slots', [
        rect3(x, 53.9, z, 3.5, .1, 10, 1.2, 'Y')
        for x in range(67, 135, 6) for z in (114, 128)
    ], 'dark')
    psu('Flex_fan_cavity', cyl(84, 73.25, 240, 17.5, .3), 'dark')
    hubfan('psu', 'Flex_exhaust', (84, 73.25, 241), 16.8, 12, 'Z', 7, True, 7)
    psu('Flex_grille', [
        cyl(84, 73.25, 254.5, r, 1).cut(cyl(84, 73.25, 254, r-.85, 2))
        for r in (8, 12, 16)
    ] + [rect3(66.5, 72.7, 255.5, 35, 1.1, .5),
         rect3(83.45, 55.75, 255.5, 1.1, 35, .5)], 'rim')
    port = rect3(111, 59, 256, 26, 32, 2.5, 2)
    psu('Flex_AC_inlet', port.cut(rect3(114, 62, 256.3, 20, 26, 3, 2)), 'ink')
    psu('AC_contact_blades', [rect3(x, y, 256.3, 1, 4, 1.8)
                              for x, y in [(119, 68), (119, 78), (127, 73)]], 'silver')
    psu('Fixed_lead_exit', rect3(86, 54, 99, 27, 22, 7, 4), 'ink')


def power_paths():
    # Only the flat part of the lead crosses the 6.5 mm slot outside the PSU.
    add('wire', 'GPU_direct_elbow', comp(
        rect3(127, 27.5, 99, 18.85, 14, 22, 1.6, 'X'),
        rect3(141.7, 41.5, 99, 4.15, 14, 22, 1, 'Y')), 'ink', .16, .49)
    cables = []
    for i in range(8):
        j = i - 3.5
        cables.append(wire([
            (143.8, 55.5, 110+2*j), (143.8, 76, 110+2*j),
            (143.8, 91+1.5*j, 102+2*j), (138, 104+1.7*j, 88+2*j),
            (124, 94, 80+2.6*j), (115+2.4*j, 76, 76),
            (105+2.2*j, 65, 85), (105+1.8*j, 65, 99),
        ], .75))
    for i in range(10):
        j = i - 4.5
        cables.append(wire([
            (97+1.8*j, 59, 99), (97+1.8*j, 59, 85),
            (98+1.8*j, 78, 70), (96+1.8*j, 110, 68),
            (91+1.8*j, 132, 74), (75+j, 149+2*j, 81),
            (61, 150+2*j, 82), (47.5, 150+2*j, 82),
        ], .78))
    for i in range(6):
        j = i - 2.5
        cables.append(wire([
            (93+1.9*j, 72, 99), (93+1.9*j, 74, 89),
            (100+1.9*j, 94, 89), (105+1.9*j, 151, 94),
            (96+1.9*j, 184, 100), (93+1.9*j, 197, 117),
            (93+1.9*j, 197, 151), (93+1.9*j, 197, 201),
            (80+1.9*j, 197, 220+1.9*j), (63, 197, 226+1.9*j),
            (47, 197, 226+1.9*j),
        ], .7))
    add('wire', 'Flex_power_paths', trimesh.util.concatenate(cables), 'wire', .2, .54)


def make_bezel():
    # The face overlaps the shroud in projection only. The rear surface is 1 mm clear.
    panel = prism((0, 0, .8), (148.5, 1.5, 259), 5, 'Y', .18)
    window = prism((24.5, -1, 4.5), (125.5, 2, 245), 9.5, 'Y')
    panel = panel.cut(window)
    extensions = []
    for start, end in ((.5, 23.5), (126.5, 148)):
        for sign in (-1, 1):
            a, b = (124.75 + sign * (75 - x) * .97 for x in (start, end))
            extensions.append(polyxz([(start, a-2.6), (end, b-2.6),
                                      (end, b+2.6), (start, a+2.6)], 0, .08))
    add('case', 'FE_overlap_bezel', panel.cut(comp(*extensions)), 'frame', .73, .33)
    add('case', 'X_satin_inlays', extensions, '#424649', .68, .37)


def make_frame():
    def frame(name, shape, color='frame'):
        return add('case', name, shape, color, .67, .35)

    # Bottom support is solid. All intakes are on vertical faces.
    frame('Base_plate', prism((0, 1.5, .8), (148.5, 204, 2), 3), 'powder')
    frame('Tip_pad', rect3(35, 10, 2, 80, 26, 1, 2), 'matte')
    add('stand', 'Recessed_feet', [
        rect3(x, y, 0, 24, 12, .8, 3)
        for x in (8, 116.5) for y in (10, 184)
    ], 'ink')
    tray = prism((0, 1.5, 2), (2, 202.8, 259))
    tray = tray.cut(prism((-1, 4, 243), (3, 46, 251), 1.5, 'X'))
    frame('Mainboard_tray', tray, 'powder')
    # Captive bracket fold, separate cutouts for the board, PSU and tower.
    top = prism((2, 1.5, 257.8), (147, 202.8, 259))
    for a, b in [((3, 2.5), (124, 48)), ((5, 42), (55, 201.5)),
                 ((58, 52), (141.5, 94.5)), ((61, 101), (140, 196))]:
        top = top.cut(prism((*a, 257), (*b, 260), 1.5))
    top = top.cut(cyl(135, 24, 257, 5.1, 4))
    frame('Top_IO_plate', top)
    frame('Flush_key', cyl(135, 24, 257.8, 4.6, 1.1), 'edge')
    frame('Key_mark', rect3(134.6, 24, 258.9, .8, 3, .1, .35), 'light')
    frame('Bracket_seat', rect3(120.7, 7, 247, 3.3, 39, 10.8, .5, 'Y'), 'powder')
    frame('Flex_top_flange', prism((58, 52, 256), (141.5, 94.5, 257.8), 1.5)
          .cut(prism((64, 54, 255), (139, 92.5, 259), 1.5)), 'powder')
    frame('Flex_lower_saddle', prism((59, 52, 104.5), (140.5, 94.5, 106), .8)
          .cut(prism((83, 51, 104), (116, 81, 107), 2)), 'powder')
    add('airtrim', 'Tower_exhaust', ribs(
        Polygon([(61, 101), (140, 101), (140, 196), (61, 196)])
        .buffer(-1.5).buffer(1.5), 'XY', 257.9, 1, -.55, 4.4, 1.25), 'gloss')


def make_panels():
    rear = prism((0, 202.8, 2), (148.5, 204, 259))
    rear = rear.cut(cyl(75, 202, 57, 49, 3, 'Y'))
    rear = rear.cut(prism((23, 202, 118), (135, 205, 242), 5, 'Y'))
    add('case', 'Rear_panel', rear)
    for name, opening, slope in [
        ('Axial_outlet', Point(75, 57).buffer(49, quad_segs=64), -.65),
        ('Tower_intake', Polygon([(23, 118), (135, 118), (135, 242), (23, 242)])
         .buffer(-5).buffer(5), .65)
    ]:
        add('airtrim', name, ribs(opening, 'XZ', 202.9, 1, slope, 4.8, 1.22), 'gloss')

    lid = prism((147, 1.5, 2), (148.5, 202.8, 259))
    for i, outline in enumerate([
        [(51, 14), (94, 14), (94, 85), (73, 92), (51, 69)],
        [(51, 163), (88, 200), (88, 243), (51, 243)],
        [(100, 106), (137, 143), (137, 243), (100, 243)],
        [(149, 143), (186, 106), (186, 243), (149, 243)],
    ]):
        region = Polygon(outline).buffer(-5).buffer(5, quad_segs=4)
        lid = lid.cut(polyyz(list(region.exterior.coords)[:-1], 146, 4))
        add('lid', f'Side_vanes_{i}', ribs(region, 'YZ', 147.05, 1.4,
            -1.45 if i in (0, 3) else 1.45, 6.2, 2.6), '#414549', .66, .32)
    add('lid', 'Right_service_panel', lid, 'frame', .67, .36)


def make_flex():
    make_fe()
    make_board()
    for part in parts:
        reposition(part, (0, 2.5, DIMS[2]), ry=90)
    make_flex_psu()
    power_paths()
    make_bezel()
    make_frame()
    make_panels()


if __name__ == '__main__':
    make_flex()
    finish('U78', DIMS)
