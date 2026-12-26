"""GEMINI-B04.md'den parça başına tek prompt üretir: python3 tek_prompt.py (önce yap_b04.py)"""
import re,os
d=os.path.dirname(os.path.abspath(__file__)); s=open(d+'/GEMINI-B04.md').read()
for n,p in enumerate(s.split('## PARÇA ')[1:],1):
    b=re.findall(r'```\n(.*?)\n```',p,re.S); assert len(b)==10
    head,first=b[0].split('Now generate the first image:\n')
    old='I will ask for several images, ONE PER MESSAGE. Generate only the image I ask for, vertical 9:16.'; assert old in head
    c=[first]+[x.split('Next image:\n')[1] for x in b[1:]]; a,z=c[0][:5],c[-1][:5]
    head=head.replace(old,f'I need 10 images, {a} to {z}, described in the IMAGE LIST below. Every image is a SEPARATE full picture, vertical 9:16. Do NOT make a collage, a grid, a comic page or several panels in one image.')
    t=head+f'IMAGE LIST\n\n'+'\n\n'.join(c)+f'''

HOW TO WORK
- Generate the images in order, starting with {a}, each one as its own separate image. Before each image write only its code (for example "{a}") as chat text, never inside the picture.
- Keep faces, hair, clothes, rings and places identical in all 10 images.
- If you cannot make all 10 in one reply, make as many as you can and stop. When I write "devam", continue with the next code in the list. Do not skip or repeat any.
- Do not ask questions. Start now with {a}.
'''
    f=f'{d}/B04-PARCA-{n}-tek-prompt.txt'; open(f,'w').write(t); print(n,len(t),len(re.findall(r'^B4-\d\d ·',t,re.M)),a,z,'PER MESSAGE' in t)
