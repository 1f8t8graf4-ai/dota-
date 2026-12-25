# characters/materials.py — материалы героя по его цветам. Имена как у ChatGPT: общий свет shading.py их узнаёт.
CL=HERO['colors']
hair=material('Temples',CL['hair'],.64);ash=material('Silver',CL['ash'],.52);hairD=material('Part',CL['hairD'],.53);brow=material('Brow',CL['brow'],.67)
lip=material('Vermilion',CL['lip'],.54);lip2=material('Upper lip',CL['lip2'],.68);dark=material('Creases',CL['dark'],.7)
eye=material('Sclera',CL['sclera'],.29);iris=material('Iris',CL['iris'],.36);pupil=material('Pupil','171922',.26)
glint=material('Spark','fefff8',.22,0,1.6);eyeshade=material('Sclera',CL.get('eyeshade','b2a394'),.29);ivory=material('Ivory','d9d2c4',.4)
color(skin,CL['skin']);color(skin2,CL['skin2']);color(fold,CL['fold'])
