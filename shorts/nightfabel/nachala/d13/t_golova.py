"""Проба головы: -- npz выход вид ширина лучи"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from golova13 import *
a = sys.argv[sys.argv.index("--") + 1 :]
stage("0b1222", 0.25)
kit.s.cycles.transparent_max_bounces = 24
lib(), lib2()
H = np.eye(4)
k = 0.0011
H[:3, :3] = np.array([[1, 0, 0], [0, 0, -1], [0, -1, 0]]) * k
golova13(R13 / a[0], H, "actor")
flush()
area("Key", (-0.6, -0.7, 0.4), (0, 0, 0), "ffd0a0", 9, 0.4, 0.5)
area("Rim", (0.7, 0.5, 0.4), (0, 0, 0), "7aa8ff", 14, 0.3, 0.6)
area("Fill", (0.7, -0.7, 0.1), (0, 0, 0), "9ab0ff", 3, 0.6, 0.6)
camera({"lico": (0, -1.1, 0.0), "bok": (-0.95, -0.50, 0.02), "profil": (-1.1, -0.02, 0)}[a[2]], (0, 0, 0.0), 21)
preview(a[1], int(a[3]), int(a[4]))
