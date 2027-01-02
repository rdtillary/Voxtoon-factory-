import sys;from PIL import Image
o,c,*f=sys.argv[1:];c=int(c);w=330;h=587;r=-(-len(f)//c);S=Image.new('RGB',(c*(w+8),r*(h+8)))
for i,p in enumerate(f):S.paste(Image.open(p).convert('RGB').resize((w,h)),((i%c)*(w+8),(i//c)*(h+8)))
S.save(o,quality=86)
