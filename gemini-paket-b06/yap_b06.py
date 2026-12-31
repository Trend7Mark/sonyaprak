import os,re,shutil,runpy
os.chdir('/home/user/SonYaprak'); g=runpy.run_path('neon-kare-b06/kareler.py'); os.chdir('/home/user/SonYaprak')
C,F,K=g['C'],g['F'],g['K']
for p,a,b in ((2,14,23),(3,24,34)):
    L=[x for x in K if a<=x[0]<=b]; kim=[k for k in C if any(k in x[2] for x in L)]
    if p==3: kim=[k for k in C if k in ('ada','nil','ali','nes','zey','emr','def','lar') and any(k in x[2] for x in L)]
    t=f'''I am making a vertical illustrated web series. I need {len(L)} images from the IMAGE LIST. Every image is a SEPARATE full picture, vertical 9:16. NO collage, NO grid, NO panels.

ATTACHED
- B6-10.png = the EXACT drawing style, dining room, table and clothes. Never repeat its composition.
- The other files = character sheets. Copy each face and hair EXACTLY; clothes as written below, not as on the sheets.

RULES
STYLE: black ink linework with transparent watercolour washes, visible paper texture, autumn palette. NOT anime, NOT photorealistic, NOT 3D.
FORMAT: full-bleed, no border. NO text, letters, numbers, logos or phones.
ANATOMY: every hand has five separate fingers and a natural wrist; at most two hands per person; no hands touching faces. Only the people named in each image, NO extra people.
LEFT/RIGHT: when a person faces us, their RIGHT hand is on the LEFT side of the picture.
PLACE (all images): the dining room of B6-10.png at night: warm yellow lamp, navy window, dark wooden table, white lace cloth, soup bowls, steaming pot. Only ONE table in the room.

CHARACTERS
'''+'\n'.join('- '+C[k]+'.' for k in kim)+'\n\nIMAGE LIST\n\n'+'\n\n'.join(f'B6-{n:02d} · {s}' for n,_,_,s in L)+'''

DELIVERY
Generate ALL '''+str(len(L))+''' images now, one after another, without stopping and without waiting for me. Do not ask questions and do not wait for "next". Each image is its own full 9:16 file. Then put all of them into ONE ZIP file named B06-PARCA-'''+str(p)+'''.zip and give me one download link. File names inside the ZIP: B6-'''+f'{a:02d}'+'''.png to B6-'''+f'{b:02d}'+'''.png, matching the codes above. Full original resolution, no resizing, no contact sheet. Before you make the ZIP, check that all '''+str(len(L))+''' files are there; make any missing one first.
'''
    open(f'gemini-paket-b06/B06-PARCA-{p}-tek-prompt.txt','w').write(t)
    d=f'gemini-paket-b06/parca-{p}-ekler'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    shutil.copy('neon-kare-b06/B6-10.png',d)
    for k in kim: shutil.copy(f'karakterler/{F[k]}.png',d)
    shutil.make_archive(f'gemini-paket-b06/parca-{p}-ekler','zip',d); print(p,len(L),len(t),sorted(os.listdir(d)))
