from inventory import *
import PIL.ImageChops as C
x=Image.open(io.BytesIO(z.read('word/media/image8.png'))).convert('RGB')
y=Image.open('../../manuscript_figures/section_4_5/figure_4_6_2_sequential_assignment.png').convert('RGB')
print(x.size,y.size,C.difference(x,y.resize(x.size)).getbbox())
for i in range(3):
 print(i,C.difference(x,y.crop((0,i,x.width,x.height+i))).getbbox())
x.thumbnail((730,700));x.save('assignment.png')
