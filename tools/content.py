from pathlib import Path
import base64,json
import mitsuba as mi
mi.set_variant('llvm_ad_rgb')
base=Path('export')
data=json.loads((base/'dimensions.json').read_text())
def b64(b):return base64.b64encode(b).decode('ascii')
def enc(p):return b64(Path(p).read_bytes())
def module(p):return 'data:text/javascript;base64,'+enc(p)
layouts={'D77':'direct','F59':'flat','S56':'sandwich','D77-vertical':'portrait','U78':'flex'}
shots={
'D77':['hero-1800','reveal-1600','back-1300'],
'F59':['flat-1650','flat_open-1520','flat_back-1300'],
'S56':['slim-1280','slim_open-1150','slim_back-1100']}
cards={
'D77':dict(id='01　/　DIRECT',title='显卡直插，电源立放',cpu='NH-D9L · 110 mm',link='PCIe 4.0 ×16 直连',power='一体直角线 · 预留 20 mm',why='侧面出线，正面留给 FE',text='SFX 的 63.5 mm 窄边塞进显卡比主板长出的 74 mm。穿透扇中心离电源外壳约 58 mm，扣除 24 mm 模组端子区，中心余 34 mm。热风预期从顶部和右侧排出。',risk='CPU 净高约 126.5 mm，125 mm 的 NH-U9S 可同体积候选。插头区的 20 mm 需包含锁扣与装配余量。实测卡顶、供电线束和电源进气温度。',disk=[202,41,75,34],space=[[[136,24,127],[162,55,147]],[[191.5,75,10.5],[255,99,135.5]]]),
'F59':dict(id='02　/　PLANAR',title='单层平铺，双面通风',cpu='AXP90-X47 FULL · 47 mm',link='PCIe 4.0 转接 · 路径约 155 mm',power='一体直角线 · 预留 20 mm',why='穿透风扇背后留空',text='将显卡向右错开，插头落在电源下方。约 23 mm 厚的背面空间容纳转接线，线带只经过实心背板一侧。穿透扇正对背面直径 98 mm 的开口。',risk='线带需要横移约 52.5 mm，示意线长不能直接用于下单。实测两端方向、弯折和全速链路。电源两侧合计只剩 1.5 mm，薄面板支撑和站立稳定性待验证。',disk=[242,42,75,23],space=[[[176,21,127],[202,55,147]],[[173.5,1,178.5],[298.5,64,202.5]]]),
'S56':dict(id='03　/　SANDWICH',title='错位夹心，横向出线',cpu='AXP90-X36 · 36 mm',link='PCIe 4.0 转接 · 两端占位',power='卡左侧预留 36 mm',why='保持体积，调整到侧面出线',text='显卡向右出线，主板向左出线，电源 AC 朝上。16 针线沿显卡下边走，上边留给转接座。到 AM5 背板约 15.9 mm，到主板 PCB 约 18.9 mm。',risk='转接座方向相反，折返线束未贯通。内存装后限高约 44 mm，若高 46 mm，最窄风隙约降至 13.9 mm。还要核对挡片与电源间隙及 24 针接头。当前横放可满足 NVIDIA 手册关于 I/O 不可向下的要求。',disk=[57,42,91.5,15.9],space=[[[97,24,3.5],[126,40,39.5]],[[180,44,48],[290,106,72]]])}
links=[
('NVIDIA 4070 SUPER 安装手册 · p.2','https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf#page=2'),
('NVIDIA 安装朝向 · p.10','https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf#page=10'),
('NVIDIA 供电线 36 mm','https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/'),
('SFF-Ready 净高参考','https://www.nvidia.com/en-us/geforce/news/small-form-factor-sff-ready/'),
('PCIe CEM · 图 9-13 / 20 / 26','https://cdck-file-uploads-global.s3.dualstack.us-west-2.amazonaws.com/nvidia/original/3X/2/0/20a75bdbb6bc42db8b2cb0b7c77f3e492a274508.pdf#page=143'),
('MSI 主板 · p.24–25','https://download.msi.com/archive/mnu_exe/mb/MPGB650IEDGEWIFI.pdf#page=26'),
('SF750 2024','https://www.corsair.com/us/en/explorer/diy-builder/power-supply-units/sf750sf850sf1000-platinum-atx-31-everything-you-need-to-know/'),
('Type-5 直角线示例','https://www.moddiy.com/products/6132/Angled-12VHPWR-600W-PCIe-5.0-Dual-8-Pin-to-16-Pin-Power-Cable-for-Corsair-SHIFT.html'),
('AP-MFATX80P868 外壳','https://www.athenapower.com/product/power-supply/flex-atx/ap-mfatx80p868'),
('20 mm 原生直角线包络示例','https://www.moddiy.com/products/6178/Angled-ATX-3.0-12VHPWR-600W-PCIe-5.0-16-to-16-Pin-Native-Power-Cable.html'),
('NH-D9L 规格','https://www.noctua.at/en/products/nh-d9l-chromax-black/specifications'),
('125 mm NH-U9S 规格','https://www.noctua.at/en/products/nh-u9s-chromax-black/specifications'),
('Noctua 主板适配表','https://www.noctua.at/en/compatibility/by-components/motherboards/msi-mpg-b650i-edge-wifi'),
('AXP90-X47 FULL','https://www.thermalright.com/product/axp90-x47-full/'),
('AXP90-X36','https://www.thermalright.com/product/axp90-x36/'),
('FE 实物照片','https://gigazine.net/gsc_news/en/20240122-nvidia-geforce-rtx-4070-super-founders-edition-unboxing/'),
('FE 风扇与气流','https://lanoc.org/review/video-cards/nvidia-rtx-4070-super-founders-edition?showall=1'),
('Xikii FF04 原版','https://xikii.com/products/xikii-industry-ff04')]
shots['D77-vertical']=['tower-1420','tower_inside-1170','vertical_back-1100']
cards['D77-vertical']=dict(id='01 B　/　DIRECT · UPRIGHT',title='直插竖放，顶部出线',cpu='NH-D9L · 110 mm',link='PCIe 4.0 ×16 直连',power='一体直角线 · 预留 20 mm',why='换个朝向，占桌面积减少约 43%',text='将 I/O 转到顶部，按 NVIDIA 手册避开向下安装。260 mm 机身下增加 24 mm 底座，给底部 SFX 风扇留进气。底面约 299 cm²，横放约 525 cm²。',risk='显卡接口在顶面下约 12 mm，需核实插头能否自由插拔。电源在下，交流线从背面直出。底部风扇的进气阻力、热回流和抗倾覆仍需实测。',disk=[75,41,82,34],space=[[[127,24,122],[147,55,148]],[[10.5,75,29],[135.5,99,92.5]]])
shots['U78']=['flex-1420','flex_inside-1300','flex_back-1100']
cards['U78']=dict(id='04　/　DIRECT · 1U FLEX',title='1U 直插，顶部出线',cpu='NH-D9L · 110 mm',link='PCIe 4.0 ×16 直连',power='一体直角线 · 预留 20 mm',why='1U 电源立在显卡与塔散之间',text='电源按 800 W 的 AP-MFATX80P868 外壳占位，150 × 81.5 × 40.5 mm，长边竖立、向上排风，省去 24 mm 进气底座。比 SFX 竖放矮 25 mm，底面约 303 cm²，与其接近。SFX 竖放换成同款折边正面后约 8.71 L。',risk='20 mm 直角线与这款电源的适配尚未确认，普通线按 36 mm 预留约 8.69 L。电源到侧板内面 6.5 mm，薄线须能自然通过，不能靠侧板压紧。穿透扇中心线到后板约 159 mm，周边可能被内存和电源线遮挡一部分。实测插合、温度与 1U 风扇噪声。',disk=[75,43.5,57,159.3],space=[[[127,26.5,97],[147,52,123]],[[141.5,52,97],[147,99.5,123]],[[84.75,53,82],[114.75,79,106]]])
def make():
    pics={}; meshes={}
    for code,key in layouts.items():
        cards[code]['dims']=data[key]['dims_mm'];pics[code]=[]
        for f in shots[code]:
            dest=Path('work/'+f+'.jpg')
            if not dest.exists() or dest.stat().st_mtime < Path('work/'+f+'.png').stat().st_mtime:
                bitmap=mi.Bitmap('work/'+f+'.png')
                bitmap.write(str(dest),quality=93)
            pics[code].append('data:image/jpeg;base64,'+enc(dest))
        meshes[code]=enc(base/(code+'.glb'))
    src=Path('gallery.html').read_text()
    src=src.replace('<div id="sources"></div>','<div id="sources">'+'　 ·　 '.join('<a href="'+url+'" target="_blank" rel="noopener noreferrer">'+name+'</a>' for name,url in links)+'</div>')
    for key,repl in [('CORE',module('ref/three.module.min.js')),('ORBIT',module('ref/OrbitControls.js')),('CARDS',json.dumps(cards,ensure_ascii=False)),('MESHES',json.dumps(meshes)),('PICS',json.dumps(pics)),('LICENSE',Path('ref/three-license.txt').read_text())]:
        src=src.replace('__'+key+'__',repl)
    (base/'FE4070S.html').write_text(src,encoding='utf-8')
    print('Gallery',len(src))
if __name__=='__main__':make()
