from cabin import *
import sys, time

out = os.environ.get("CACHE", "/tmp/nf_cache")
os.makedirs(out, exist_ok=True)


def write(i, img):
    cv2.imwrite(out + "/p%04d.jpg" % i, img[:, :, ::-1], [1, 97])


if __name__ == "__main__":
    t0 = time.time()
    e = Engine(900, 1600, atlas())
    init(e)
    for scene in sys.argv[1:]:
        if scene == "seat":
            for i in list(range(48, 126)) + list(range(774, 900)):
                write(i, interior(e, (i - (774 if i >= 774 else 48)) / 30, i >= 774))
        elif scene == "spaces":
            import spaces

            spaces.init_rooms(e)
            for i in range(126, 480):
                write(i, spaces.get(e, i / 30))
        elif scene == "road":
            import street

            street.init_street(e)
            for i in range(603, 774):
                write(i, street.get(e, i / 30))
        print(scene, time.time() - t0, flush=True)
