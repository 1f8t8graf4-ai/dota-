"""Tapered projected fingers. Narrow distal pads and two independently placed joints."""
from math import hypot,atan2,degrees
from mirror import P,L,G,X,tr,pop,S
def mix(a,b,q):return tuple(x+(y-x)*q for x,y in zip(a,b))
def tip(path,rad,light,base,shade,nail=0,ring=False):
    normals=[]
    for a,b in zip(path,path[1:]):
        x=b[0]-a[0];y=b[1]-a[1]
        l=max(hypot(x,y),1e-5)
        normals.append((-y/l,x/l))
    def offset(i,m):
        u,v=mix(normals[max(0,i-1)],normals[min(2,i)],.5)
        return path[i][0]+m*rad[i]*u,path[i][1]+m*rad[i]*v
    l=[offset(i,-1) for i in range(4)]
    r=[offset(i,1) for i in range(4)]
    x,y=path[-1]
    u,v=normals[-1]
    cap=(x+v*rad[-1]*1.3,y-u*rad[-1]*1.3,*r[-1])
    top=min(a[1] for a in path)
    bottom=max(a[1] for a in path)
    color=G(top-3,bottom+3,light,base,shade)
    def arc(xs):
        a,b,c,d=xs
        return [a,mix(a,b,.72),(*b,*mix(b,c,.33)),mix(b,c,.73),(*c,*mix(c,d,.30)),d]
    P(color,*arc(l),cap,*arc(r[::-1])[1:])
    P('32fff0b2',*arc(l),offset(2,-.55),offset(1,-.38))
    P('354a1a2c',*arc(r),offset(2,.52),offset(1,.6))
    L('95763832',.88,*arc(r))
    L('bbffe2a3',.86,*arc(l))
    L('5b823725',.84,offset(1,.23),offset(1,.95))
    if nail:
        tr(x,y,rad[-1]/4,degrees(atan2(-u,v)))
        P('8affe1b7',(-6,-2.9),(-7,0,-6,2.4,-5,2.6),(-1,2.6),(1,1,1,-1,-1,-2.6))
        pop()
    if ring:
        a,b=path[:2]
        tr(*mix(a,b,.41),rad[0]/5.4,degrees(atan2(b[1]-a[1],b[0]-a[0])))
        P(X(-3,4,'874328','fff2ae','b76c2e','ffe48c'),(-3,-5.7),(1,-7,4,-5.8),(3,5.6),(0,6,-3,5.4))
        L('fff4cc',1,(-2,-5),(-1,-1));pop()
def palm(t):
    # Radial side stays toward the actor. Folded forms are foreshortened.
    tr(0,0,.96,-5)
    P(G(-67,5,'f9b979','d88158','903d39'),(-17,5),(-22,-7,-34,-16,-31,-35),(-30,-57),(-6,-64),(24,-53),(31,-35,31,-12,16,2),(-2,5))
    P('3a883b35',(-21,-47),(-12,-54,19,-48,23,-34),(15,-30,4,-24,-3,-12))
    L('98934438',1.25,(-19,-40),(-1,-48,18,-34))
    L('98eea370',1.3,(-10,-19),(6,-27,15,-26))
    # Do not rotate a rigid fist open. DIP curl trails the two larger joints.
    opens=[
       [(-23,-51),(-30,-77),(-31,-92),(-30,-103)],
       [(-8,-55),(0,-82),(5,-98),(8,-109)],
       [(7,-51),(20,-72),(31,-83),(43,-86)],
       [(21,-43),(36,-53),(46,-56),(54,-55)]]
    curled=[
       [(-23,-53),(-20,-67),(-13,-63),(-12,-51)],
       [(-8,-54),(-5,-66),(-1,-61),(0,-47)],
       [(6,-51),(11,-61),(14,-56),(14,-44)],
       [(19,-44),(24,-51),(26,-48),(25,-37)]]
    for j in (3,2,1,0):
        p=[mix(a,b,S(t,.054*j+.06*k,.81+.05*j+.02*k)) for k,(a,b) in enumerate(zip(curled[j],opens[j]))]
        w=[8.15,8.05,7.4,6.25][j]
        # Foreshortened knuckles stay inside a rounded silhouette while closing.
        if t<.45:
            cx,cy=p[1]
            tr(cx,cy,1-S(t,.17,.45))
            P(G(-5,7,'ffd193','efa371'),(-w*.8,1),(-w*.7,-6,w*.68,-6,w*.82,1),(w*.84,9,-w*.82,9,-w*.8,1))
            pop()
        tip(p,[w,w*.92,w*.81,w*.70],'ffda9d','f2a371','ce714e',t<.39)
    a=S(t,.07,.87)
    thumb=[(-15,-18),mix((-27,-30),(-32,-26),a),mix((-26,-43),(-48,-29),a),mix((-15,-51),(-63,-32),a)]
    tip(thumb,[12,11,8.4,6.9],'ffda9e','eda36f','cd694b')
    P(G(-39,0,'efffbd84','27b9523c'),(-35,-29),(-25,-43,-8,-32,-6,-17),(-8,1,-29,1,-35,-29))
    L('9e8a4136',1,(-23,-35),(-12,-34,-6,-27,-6,-19))
    pop()
