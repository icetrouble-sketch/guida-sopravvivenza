import sys
from PIL import Image
names=sys.argv[2:]; outp=sys.argv[1]
ims=[Image.open(n+'.png').convert('RGB') for n in names]
W=660; ims=[im.resize((W,int(im.height*W/im.width))) for im in ims]
rows=(len(ims)+1)//2; hs=[max(ims[r*2].height, ims[r*2+1].height if r*2+1<len(ims) else 0) for r in range(rows)]
sheet=Image.new('RGB',(W*2,sum(hs)),'white'); y=0
for r in range(rows):
    for c in range(2):
        i=r*2+c
        if i<len(ims): sheet.paste(ims[i],(c*W,y))
    y+=hs[r]
sheet.save(outp)
