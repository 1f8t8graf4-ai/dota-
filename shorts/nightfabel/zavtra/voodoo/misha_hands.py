"""Separate VOODOO hand study. Run with C:/render/Voodoo as the first argument."""
import sys
import subprocess
from pathlib import Path
from math import sin, exp
if __name__ == '__main__' and len(sys.argv)==1:
    sys.argv.append('C:/render/Voodoo')
import minute as edit
import drawing as D
from drawing import P,L,E,g,tr,clip,pop
import misha as M
import numpy as np
import cv2 as cv
step=edit.step
blue=M.blue
dest=Path('C:/render/Bureau')

# Retain the approved torso and upper sleeves up to the cuff seams.
def shirt():
    ivory=g(312,979,967,1203,'f5d5ab','f1d4ad','b89386','62576a')
    P(g(656,873,688,1060,'5a2731','c56c48','e19a63'),'M562 945L597 835 764 744 792 944 638 1111Z')
    P('5c2731','M577 887L605 846 731 800 775 784 738 877 602 947')
    L('a1543a',4,'M755 854Q731 914 679 984')
    P(ivory,'M238 1210Q256 1061 313 985L514 900 567 858Q575 899 628 978L649 1018Q728 937 780 851L833 898Q994 959 1042 995L1108 1325 994 1375 315 1362Z')
    P('997367','M565 879L534 980 596 941 646 1061 588 1011 529 1041 454 1091 487 951')
    P(g(506,925,586,966,'fff3cc','e4c29b'),'M574 843L516 887 466 1031 553 970 599 948Q571 897 574 843')
    L('ffedbd',6,'M574 844L517 887 469 1023')
    P('897074','M779 883L861 932 899 1086 738 978 664 1046 652 1034')
    P(g(729,884,851,986,'ead1b1','fae7c7','bda593'),'M777 835Q761 903 691 977L738 950 875 1046 836 903Z')
    P('fff2d5','M700 968L750 935 834 992 744 944')
    L('e7dbbd',3,'M642 1023L657 1100 671 1363')
    L('967978',4,'M657 1023L674 1151 682 1358')
    for x,y in [(674,1102),(681,1236)]:
        E('946558',x,y+4,10,11);E('e5c4a0',x,y,9,9)
        E('fff3c9',x-3,y-4,4,2);E('75504c',x+2,y,2,2)
    P('475b4351','M338 1057L458 1159 516 1174 440 1114 549 1157 382 1039M508 1288L632 1340 487 1224 398 1204M895 991L904 1184 789 1246 871 1148')
    P('806974','M797 1367L944 1048 1013 1268 982 1373')
    P('58fff0c4','M702 1263L823 1139 748 1179M451 1023L508 1080 407 1034')
    L('785e63',2,'M738 1126L861 1110 857 1240 796 1262 752 1241Z')
    L('f8d7b8',4,'M739 1125L863 1108')
    L('ffd584',6,'M276 1063L313 987 512 901')
    # Far sleeve and arm, resting at right.
    P(g(907,1006,1090,1203,'dfc8b6','a28987','5a5368'),'M965 956Q1052 960 1073 1057L1113 1295 1074 1368 872 1307 913 1214 922 1059')
    P('79616a','M971 1006L937 1199 1000 1139 946 1227 1041 1204 919 1265 893 1241 922 1085')
    P('efcfab','M1013 984Q1042 999 1065 1108L1039 1082 1011 1052')
    L(blue,6,'M790 854L835 902 979 958Q1045 975 1063 1047')

def sleeve():
    upper='M311 991Q244 1010 229 1119L184 1273Q171 1341 223 1377Q262 1409 366 1386L415 1284Q394 1161 388 1097L347 1023'
    P(g(214,1074,450,1216,'ffe6ab','f9c996','c0876b','78535a'),upper)
    P('9e6257','M374 1077Q393 1248 337 1260L311 1268 332 1247 238 1260 352 1224 310 1217 365 1205')
    P('d89769','M263 1070L314 1189 277 1153 292 1221 228 1215 264 1208')
    P('fff3c6','M309 993Q255 1012 236 1111L208 1201 247 1130 243 1153 256 1108 276 1074')
    L('ffe8ac',6,'M309 993Q258 1018 239 1084L190 1255')
    L('945d4b',2,'M215 1216Q253 1216 280 1240M316 1006Q368 1058 368 1103')
    P('684042','M200 1352Q253 1393 331 1315L367 1258 404 1287 377 1382Q237 1425 200 1352')
    P(g(236,1266,281,1405,'ffebbe','e8ab77','986359'),'M196 1287Q232 1240 334 1265L423 1292 383 1401 250 1377Q179 1365 196 1287')
    P('b47460','M205 1329L291 1301 237 1332 349 1337 315 1357')
    L('ffdf9e',4,'M220 1267Q248 1242 338 1262')


def far_hand(press):
    # The far wrist is foreshortened towards the camera. The heel holds the
    # paper, the fingers drop onto successively nearer parts of the drawing.
    P('624452','M871 1316L1004 1215 1092 1294 1080 1374 986 1383Z')
    cuff='M861 1297Q891 1242 936 1210Q1033 1214 1097 1278L1089 1377 1014 1374Q989 1311 861 1297Z'
    P(g(927,1218,1011,1375,'ffe1b7','cda48e','8d7074','5d5166'),cuff)
    P('996f68','M939 1211L913 1252 941 1233 1038 1270 977 1232')
    L('f7d8b5',3,'M866 1294Q918 1303 965 1324L1009 1367')
    L('86595a',2,'M897 1252Q928 1221 936 1217Q1027 1222 1092 1282')
    P('502c37','M874 1300Q928 1254 1019 1362L995 1375 914 1351')
    tr(1044,1326,29,1,.81)
    stud()
    pop()
    tr(931,1319,-.85*press,.947,1)
    tr(-931,-1319)
    # Thumb, thenar web, and the tucked outside edge.
    P(g(826,1332,850,1426,'ffbe78','cb6c44','813334'),
      'M912 1287Q863 1298 829 1322L793 1346Q782 1356 764 1373L738 1390Q724 1394 726 1403C733 1420 753 1415 767 1408L793 1393Q815 1384 835 1390L883 1368')
    L('ffcf8e',2.8,'M736 1391L765 1372 791 1348 837 1319')
    P('954332','M743 1407L779 1387 800 1365 856 1335 825 1393 791 1393Q754 1419 743 1407')

    skin='M902 1283Q858 1299 829 1321L803 1343Q784 1356 775 1379L747 1421Q742 1426 739 1441L723 1482C718 1497 730 1507 744 1501Q751 1498 755 1487L776 1452L804 1420L784 1459Q778 1469 778 1478L766 1510C761 1524 769 1533 782 1533Q795 1532 802 1519L818 1483L849 1443L833 1478L825 1507Q822 1520 834 1525C850 1531 858 1520 863 1508L875 1480L893 1457L887 1483Q885 1494 894 1497C907 1501 916 1491 922 1479L946 1443Q962 1428 973 1408L1009 1353C1000 1328 946 1285 902 1283Z'
    P(g(838,1301,935,1475,'fdb474','de8555','b55e45','803839'),skin)
    clip(skin)
    # Single uninterrupted finger shapes with light along one edge.
    P('52903a33','M738 1505L763 1451 781 1436 821 1378 800 1435 777 1500')
    P('4d793038','M787 1536L810 1477 840 1434 861 1399 845 1463 811 1539')
    P('5a832e2a','M847 1532L868 1471 888 1433 910 1417 879 1507')
    P('5469303a','M903 1506L922 1458 951 1415 964 1367 1014 1331 1024 1411 955 1509')
    L('f7b577',2.4,'M744 1448L750 1427 781 1381M782 1485L791 1459 822 1418M833 1496L843 1469')
    L('83362f',2.2,'M799 1429L818 1386M846 1451L862 1411M892 1462L904 1432')
    L('f7b577',3.4,'M823 1364L844 1349M862 1377L875 1369')
    pop()
    L('ffcf8c',3,'M725 1480L741 1436Q743 1425 751 1416L779 1373Q787 1357 806 1343')
    L('69313a',2,'M723 1493Q730 1508 746 1499M765 1520Q774 1543 796 1527M826 1518Q841 1533 855 1520')
    pop();pop()
    L('ffe0ac',3,'M899 1280Q957 1284 1008 1351')
    L('8cc0d4',2.5,'M1009 1351Q979 1302 930 1289')


def stud():
    E('694248',0,2,12,12)
    E(g(-8,-9,6,9,'fff2b3','bb6943','ffce7e'),0,0,10,10)
    E('302332',0,0,7.5,7.5)
    L('ffdb84',1.6,'M-6 -2L0 -5 3 -5')


def cuff_and_watch():
    P(g(315,1286,376,1404,'fff4c8','ebc598','af765d','6a4450'),
      'M316 1259Q359 1261 413 1287Q367 1320 363 1409L277 1380Q265 1312 316 1259')
    L('966355',2,'M322 1266Q280 1317 284 1377L356 1400')
    L('ffe9b2',3,'M317 1260Q352 1262 407 1286')
    L('824236',4,'M407 1287Q361 1333 364 1406')
    tr(313,1348,19,1,.86)
    stud()
    pop()
    tr(404,1347,20,1,.82)
    # Foreshortened leather band wraps the wrist. The gold lugs sit above it.
    P('64422331','M-34 -72Q-45 -8 -33 81L23 86Q49 21 29 -68Z')
    P(g(0,-71,0,77,'744130','331f2c','4a2930','251b26'),
      'M-29 -68Q-3 -74 24 -69Q41 -3 25 77L-26 79Q-37 25 -29 -68')
    L('b87b4d',1.4,'M-24 -66Q-34 0 -21 77M18 -69Q37 -5 19 75')
    for u in (-1,1):
        tr(0,0,0,1,u)
        for k in (-1,1):
            tr(0,0,0,k,1)
            P(g(17,35,29,47,'fff6b8','99522a','ffca75'),'M17 33L29 25 28 51 20 52Z')
            pop()
        pop()
    E('6e3927',1,5,45,43)
    E(g(-39,-28,40,36,'fffbcf','b96832','efa54d','fff7bd'),0,-1,44,43)
    E('5c352c',0,-2,40,39)
    E(g(-25,-36,22,32,'506278','162338','0f1827'),0,-2,37.5,36.5)
    E('0d1724',0,-1,27,26)
    for i in range(60):
        tr(0,-2,6*i)
        if i%5==0:L('f8d188',2.8 if i%15==0 else 1.9,'M0 -34L0 -27')
        else:L('9b8c76',.8,'M0 -34L0 -32')
        pop()
    L('ffe19f',3,'M-17 -12L0 -2 19 -21')
    L('da8034',1.5,'M0 -2L-10 26')
    E('ffdc8a',0,-2,3.8,3.8)
    L('fff6b9',2.4,'M-41 -12Q-34 -42 -2 -44')
    L('aaffd998',1.5,'M29 29L39 16')
    pop()

def pointing(lift):
    # The cuff stays seated while the palm rolls and the index opens from
    # its own knuckle. All folded fingertips tuck back towards the palm.
    tr(406,1346,-5.7*lift)
    tr(-406,-1346)
    # Reach from the seated wrist. The three curled fingers step towards
    # the lens, each with a separate lit joint and a shadow on its neighbour.
    P(g(484,1323,444,1460,'ffc580','df8251','9e4733'),
      'M362 1397Q360 1322 410 1288L512 1317 580 1351 585 1436 465 1462 413 1426Z')
    P(g(562,1321,607,1414,'ffbe73','ce7141','883538'),
      'M488 1322Q532 1300 570 1321Q593 1334 608 1355L632 1385Q644 1405 630 1417Q616 1423 598 1406L555 1384 491 1369')
    L('ffe093',3,'M499 1318Q543 1303 579 1327L602 1349')
    P('a95037','M573 1362L611 1377 633 1411 597 1416')
    P(g(484,1312,465,1472,'ffca7e','ed985e','cb6740','833530'),
      'M398 1417L424 1297Q467 1305 524 1318Q557 1324 578 1346L592 1412 551 1475 486 1478Q454 1471 432 1445L415 1430Z')

    # Folded fingers read as a single silhouette beside the extended index.
    folded=('M416 1412L438 1369L475 1340L511 1333L550 1359L602 1427Q615 1444 601 1467'
            'L568 1510C550 1533 505 1515 521 1485L541 1457L519 1489C502 1517 462 1498 473 1474'
            'L489 1450L465 1479C444 1495 421 1471 436 1451L444 1440Z')
    P(g(500,1350,503,1522,'ffba72','f19a60','ce704a','994132'),folded)
    P('4388322a','M458 1415Q480 1449 488 1451L468 1475 461 1450Z')
    P('4a87302b','M499 1402Q512 1433 540 1458L521 1485 522 1459Z')
    L('833228',3,'M458 1414Q465 1433 487 1451L472 1477Q470 1496 497 1501M499 1402Q513 1434 539 1458L520 1485Q508 1510 546 1519')
    L('ffc075',3,'M454 1407L475 1429M497 1395L519 1418')
    # At contact the tip stays at (693, 1565) in table coordinates. The
    # free portion now begins at (607, 1451), closer to the plan.
    tr(553,1361,-9.6*lift,.96-.21*lift,1-.056*lift)
    tr(-553,-1361)
    finger=('M490 1340Q517 1318 545 1326Q567 1331 586 1351'
            'L633 1399Q646 1412 652 1428'
            'C668 1460 688 1501 707 1536'
            'Q718 1557 703 1563Q690 1569 679 1559'
            'Q668 1549 654 1526L608 1451'
            'L560 1421Q537 1406 521 1381Q499 1356 490 1340')
    P(g(610,1374,552,1442,'ffc77a','ed9658','d27443','ae5134'),finger)
    clip(finger)
    P('53a84a30','M534 1390L608 1435Q619 1439 624 1452L666 1528Q684 1558 711 1555L697 1583 638 1548')
    pop()
    L('ffe29d',3.3,'M525 1326Q554 1320 586 1351L633 1399Q646 1412 652 1428L678 1480')
    L('87372c',2.1,'M561 1421L608 1451 654 1526Q669 1550 679 1559Q690 1569 703 1563')
    pop();pop()
    P('42ffcb81','M435 1302L505 1318 532 1342 493 1333')
    P('60b05539','M429 1358L487 1374 462 1356M448 1325L493 1345 465 1327')
    pop();pop()
    cuff_and_watch()

def frame(t,returning=False,labels=False):
    D.start(1080,1920)
    shirt()
    sleeve()
    if returning:
        tilt=2-6*step(t,7,23)+3*step(t,23,35)
        gaze=.66-.98*step(t,4,10)
        blink=exp(-((t-8)/1.9)**2)
        smile=.11+.51*step(t,20,46)
        lift=.75*(step(t,11,26)-step(t,26,42))
    else:
        tilt=-6*step(t,11,32)+8*step(t,30,54)
        gaze=-.17+.77*step(t,13,19)-1.0*step(t,45,52)
        blink=exp(-((t-21)/2.0)**2)+exp(-((t-53)/1.52)**2)
        smile=.9-.86*step(t,21,41)+.89*step(t,51,78)
        lift=1-step(t,7,29)+.32*(step(t,40,47)-step(t,47,54))
    tr(666,859+3*sin(t*.13),tilt)
    tr(-666,-859)
    M.face(gaze,blink,smile)
    pop();pop()
    far_hand(step(t,2,20))
    pointing(lift)
    a=D.surf.makeImageSnapshot().toarray(colorType=D.sk.ColorType.kBGRA_8888_ColorType,
                                         alphaType=D.sk.AlphaType.kPremul_AlphaType)
    base=edit.scene().copy()
    mask=a[:,:,3]
    sh=cv.GaussianBlur(cv.resize(mask,(270,480)),(13,13),3)
    sh[:260]=0
    sh=cv.resize(sh,(1080,1920))
    base=cv.multiply(base,cv.cvtColor(255-np.roll(sh,(12,10),axis=(0,1))//2,cv.COLOR_GRAY2BGR),scale=1/255)
    # Pin the support fingers. Lift and soften the index shadow in the air.
    region=mask[1210:1650,200:]
    contact=cv.GaussianBlur(region,(15,15),3.7)
    contact[:115]=0
    # Keep the second hand planted while the tip withdraws.
    contact[:,382:527]=np.uint8(contact[:,382:527]*(1-lift))
    if lift>.002:
        cast=cv.GaussianBlur(region[:,355:530],(0,0),5+7*lift)
        dy=round(13+42*lift)
        cast[:143]=0
        contact[dy:,355:530]=np.maximum(contact[dy:,355:530],np.uint8(cast[:-dy]*.52*lift))
    table=base[1214:1654,204:]
    table[:]=cv.multiply(table,cv.cvtColor(255-contact[:,:-4]//2,cv.COLOR_GRAY2BGR),scale=1/255)
    img=cv.add(cv.multiply(base,cv.cvtColor(255-mask,cv.COLOR_GRAY2BGR),scale=1/255),
               cv.multiply(a[:,:,:3],(1,.976,.945,1)))
    if returning:
        v=step(t,0,40)
        img=edit.pan(img,1.52-.44*v,650-91*v,801+201*v)
        if labels: edit.caption(img,t,'МИША ПРЕДЛАГАЕТ','ТЕБЕ ЕГО ДОЛЮ.',1195)
    else:
        img=edit.pan(img,1.035+.16*step(t,0,46)+.21*step(t,54,94),
                     547+63*step(t,0,48),970+119*step(t,49,94))
        if labels:
            if t<41: edit.caption(img,t,'А ЭТО','МИША ВУДУ.',1103)
            else: edit.caption(img,t-41,'ЕГО ТОШНИТ','ОТ НОЧНЫХ КЛУБОВ.',1160)
    return img


def main():
    dest.mkdir(exist_ok=True,parents=True)
    assert cv.imwrite(str(dest/'Misha-Hands.jpg'),frame(34),[1,98])
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-r','30',
         '-pix_fmt','bgr24','-i','-','-filter_threads','2','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264',
         '-preset','veryfast','-crf','15','-threads','5','-movflags','+faststart',str(dest/'Misha-Hands.mp4')]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for returning,n in [(False,87),(True,54)]:
            for t in range(n):
                p.stdin.write(memoryview(frame(t,returning,True)))
        p.stdin.close()
        assert p.wait()==0

if __name__=='__main__':
    main()
