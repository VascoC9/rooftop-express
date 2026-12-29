import sys
from PIL import Image
d,l=sys.argv[1:3];o=Image.new('RGB',(6*300,650))
for i in range(6):o.paste(Image.open(f'{d}/{l}{i+1}.png').convert('RGB').resize((296,642)),(i*300,0))
o.save('r.png')
