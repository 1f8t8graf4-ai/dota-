import os
style=os.getenv('V','A');A=style=='A';B=style=='B';C=style=='C'
def sel(x,y,z):return (x if A else y if B else z)
def readscript(name):exec(compile(open(name+'.py').read(),name+'.py','exec'),globals())
for mod in ['base','visual','face','suit','desk','ours_room','gesture','ours_pov','ours_flex','ours_motion','ours_shading','ours_shoot']:readscript(mod)
