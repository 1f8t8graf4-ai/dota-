import os
style=os.getenv('V','A');A=style=='A';B=style=='B';C=style=='C'
def sel(x,y,z):return (x if A else y if B else z)
def readscript(name):exec(compile(open(name+'.py').read(),name+'.py','exec'),globals())
for mod in ['base','visual','face','suit','desk','room','gesture','flex','motion','shading','shoot']:readscript(mod)
