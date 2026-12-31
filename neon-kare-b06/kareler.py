# 6. bölüm kare istemleri. Çıktı: istem/B6-NN.txt ve isler.json
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('istem',exist_ok=True)
C={'ada':'ADA (ada.png), 14, small, chin-length brown bob with full fringe, big round dark glasses; bottle-green school sweater over a white shirt collar, dark grey trousers, old black film camera hanging from a strap around her neck',
'nil':'NIL (nil.png), 22, shoulder-length light brown hair, rust hooded sweatshirt, light blue jeans, plain white headphones around her NECK',
'ali':'ALI RIZA (ali-riza.png), 63, thin, upright, swept-back grey hair, grey moustache, round wire glasses; light blue shirt, dark navy tie, chocolate-brown wool waistcoat with one gold watch chain, no jacket',
'nes':'NESRIN (nesrin.png), 59, short auburn wavy hair, soft round face; dusty-blue cardigan, cream blouse, dark brown skirt; ONE thin gold bangle on her RIGHT wrist only, LEFT wrist bare',
'zey':'ZEYNEP (zeynep.png), 37, short dark pixie hair, small gold studs, no make-up; mustard turtleneck sweater, blue jeans; thin black hair tie on her RIGHT wrist only',
'emr':'EMRE (emre.png), 34, short black hair, clean-shaven, tired eyes; light grey shirt with rolled sleeves, no tie, no jacket; black smartwatch with a blank dark screen on his LEFT wrist only',
'def':'DEFNE (defne.png), 30, long wavy honey-blonde hair, perfect make-up; pale pink silk blouse, cream trousers; no phone',
'lar':'LARA (lara.png), 26, waist-long straight black hair parted in the middle, dark red lipstick; deep burgundy fitted turtleneck, black trousers; crimson nails, thin silver snake ring on her RIGHT hand only'}
F={'ada':'ada','nil':'nil','ali':'ali-riza','nes':'nesrin','zey':'zeynep','emr':'emre','def':'defne','lar':'lara'}
KAFE='PLACE: a small cosy cafe in Kadikoy, late November afternoon after rain, wet pavement, round wooden tables outside and inside, olive awning without any writing, soft grey-gold light, a few yellow leaves. No customers.'
SOF='PLACE: the same dining room, table, lamp, window and clothes as in B6-10.png (deep navy night outside, warm yellow lamp, white lace cloth, soup bowls, steaming pot). Use B6-10.png only for place and clothes, do NOT repeat its composition.'
K=[
(1,'k',['ada','nil'],'Medium-wide shot outside the cafe. ADA, dark backpack on, stands on the pavement at left, surprised. NIL, wearing a dark olive waist-to-chest cafe apron over her sweatshirt, stands at right beside a small table, caught, eyes wide. They face each other.'),
(2,'k',['nil'],'Close medium shot, front view: NIL in a dark olive cafe apron holds a round empty tray flat against her chest with both hands, leaning forward, alarmed and angry, mouth slightly open.'),
(3,'k',[],'Wide empty view of the cafe front and its small round tables, chairs, wet reflections, ONE yellow plane leaf falling in the middle. NO people at all.'),
(4,'k',['ada'],'Close-up, front view: ADA, narrowed suspicious eyes behind her glasses, mouth closed, hands not visible.'),
(5,'k',['nil'],'Detail from slightly above: a small round wooden table with one empty white coffee cup on a saucer and ONE yellow leaf beside it. Exactly ONE hand of NIL (rust sleeve) reaches for the saucer. No face, no second hand.'),
(6,'k',['nil'],'Medium shot: NIL in a dark olive cafe apron has sat down on a cafe chair, shoulders dropped, both hands lying flat on the small table, looking down, bitter and exhausted.'),
(7,'k',['ada','nil'],'Side view, medium shot: NIL (dark olive apron) at right leans down a little towards ADA at left, pleading; ADA looks up at her, serious. Arms at their sides. A yellow leaf on the table between them.'),
(8,'b',[],'PLACE: outside a modest 1980s five-storey apartment building in Kadikoy at night, deep navy sky, bare plane tree, yellow leaves on the pavement. ONE window on the third floor glows warm yellow, all others dark. NO people, no cars, no signs.'),
(9,'s',['nes'],'Medium shot: NESRIN stands at the table and sets down the big steaming soup pot, both hands on its two handles with cream oven cloths, a tender happy smile. Only her.'),
(11,'s',['emr'],'Medium close shot, front view: EMRE sits at the table, leaning forward, both forearms on the cloth, hands apart, tense and pale. Full untouched soup bowl before him. Only him.'),
(12,'s',['lar'],'Medium shot, front view: LARA has stood up, both palms flat on the table, leaning forward, furious, mouth open. Only her.'),
(13,'s',['ali'],'Medium shot, front view: ALI RIZA sits upright at the head of the table before the window, both hands resting flat beside his soup bowl, hurt and dignified. Only him.'),
(14,'s',[],'Detail: the big soup pot in the centre with thin steam, untouched full soup bowls and bread around it. NO people, no hands.'),
(15,'s',['def'],'Medium close shot, three-quarter view: DEFNE sits, back straight, speaking politely but coldly, both hands folded together on the cloth. Only her.'),
(16,'s',['nes'],'Close medium shot, front view: NESRIN sits, worried, looking to one side as if between two people, hands in her lap out of sight. Only her.'),
(17,'s',['emr'],'Detail UNDER the table: EMRE\'s LEFT forearm (rolled light grey sleeve) resting on his knee in dark trousers, black smartwatch whose small blank screen glows soft white in the shadow, no numbers. Exactly ONE hand, no face, lace cloth edge above.'),
(18,'s',['emr'],'Tight close-up, front view: EMRE\'s face, staring straight at us, cruel and desperate, jaw tight. Dark blurred room behind. No hands.'),
(19,'s',['nes','zey','ada'],'Medium shot of exactly three people sitting side by side on one side of the table: NESRIN, ZEYNEP, ADA, left to right, all frozen in shock, looking towards the right edge of the picture. Hands in laps.'),
(20,'s',['zey'],'Detail: ZEYNEP\'s RIGHT hand (mustard cuff, thin black hair tie on the wrist) gripping a water glass hard on the lace cloth. Exactly ONE hand, no face.'),
(21,'s',['zey'],'Medium shot, front view: ZEYNEP has half risen from her chair, one palm on the table, the other arm at her side, about to blurt something out, upset. Only her.'),
(22,'s',['ali'],'Tight close-up, front view: ALI RIZA looks over the top of his glasses, one heavy silencing look, lips closed. No hands.'),
(23,'s',['ali','emr'],'Wide side view of the long table: ALI RIZA sits at the far left end, EMRE at the far right end, facing each other in profile, the pot between them. The other chairs are out of the frame. Exactly two people.'),
(24,'s',[],'View from straight above: the long table with the pot in the centre and exactly EIGHT full untouched soup bowls around it, spoons, bread, glasses; ONE yellow leaf shadow. NO people, no hands.'),
(25,'s',['lar'],'Medium close shot: LARA sits back in her chair, arms crossed, one eyebrow raised, scornful. Only her.'),
(26,'s',['zey'],'Medium close shot, front view: ZEYNEP sits, calm and firm, both hands resting on the cloth, black hair tie visible. Only her.'),
(27,'s',['nil'],'Medium close shot: NIL sits, eyes lowered, one hand holding the white headphone cup at her neck, the other hand on the table. No apron. Only her.'),
(28,'s',['nil'],'Close-up, front view: NIL has raised her head, stubborn, wet eyes, chin up. No apron, no hands.'),
(29,'s',['ada'],'Close-up, three-quarter view: ADA looks to the right, deeply disappointed, lips parted. No hands.'),
(30,'s',['ada'],'Medium close shot, front view: ADA, tears standing in her eyes, brave, speaking, both hands holding the camera at her chest. Only her.'),
(31,'s',['ali'],'Detail: ALI RIZA\'s brown waistcoat and navy tie, exactly ONE hand (light blue cuff) stopped still on the gold watch chain. No face, no second hand.'),
(32,'s',['def','emr'],'Medium shot: DEFNE stands behind her chair, hurt and proud, both hands on the chair back; EMRE sits beside her, looking down at the table. Exactly two people.'),
(33,'s',['nes'],'Detail on the lace cloth: NESRIN\'s LEFT fingertips touch the single thin gold bangle on her RIGHT wrist; dusty-blue cuffs. Exactly two hands, only one bangle, no face.'),
(34,'s',['nes'],'Close-up, front view: NESRIN, lips parted, about to speak, eyes wet, torn. Behind her the dark window with ONE yellow leaf falling outside. No hands.'),
]
STIL='STYLE: identical to the attached pictures: black ink linework with transparent watercolour washes, visible paper texture, autumn palette (mustard, rust, burnt orange, olive, deep brown, warm grey). NOT anime, NOT photorealistic, NOT 3D.\nANATOMY: exactly two hands per person at most, five separate fingers, natural wrists, no hands touching faces. Only the people listed, no extra people. NO text, letters, numbers, signs or logos.'
J=[]
for n,t,k,s in K:
    kim='\n'.join('- '+C[x]+'.' for x in k)
    y={'k':KAFE,'s':SOF,'b':''}[t]
    x=f'ONE single vertical 9:16 illustration, full-bleed, no border, not a collage.\n\nSHOT: {s}\n'+(f'\nCHARACTERS (copy face and hair EXACTLY from the named sheet; clothes as written here, not as on the sheet):\n{kim}\n' if k else '')+f'\n{y}\n\n{STIL}\n'
    open(f'istem/B6-{n:02d}.txt','w').write(x)
    r=[f'referanslar/{F[i]}.png' for i in k]+(['B6-10.png'] if t=='s' else ['referanslar/stil-balkon.png'])
    J.append({'kare':f'B6-{n:02d}','istem':f'istem/B6-{n:02d}.txt','referans':[a.replace('referanslar','referans') for a in r]})
json.dump(J,open('isler.json','w'),indent=1); print(len(J))
