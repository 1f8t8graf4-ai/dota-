"""Decode the review cut in presentation order. No animation or audio generation."""
import argparse
import csv
from pathlib import Path

import cv2
import numpy as np


GROUPS = {
    '01-rain': [[0, 5, 23, 50], [68, 96, 123, 149], [155, 164, 179, 198], [215, 232, 244, 249]],
    '02-office': [[250, 277, 315, 331], [344, 369, 401, 453], [484, 511, 540, 569], [578, 605, 649, 650]],
    '03-deal': [[693, 723, 767, 817], [842, 879, 924, 941], [965, 997, 1019, 1047], [1078, 1111, 1146, 1169]],
    '04-call': [[1199, 1239, 1244, 1285], [1325, 1358, 1368, 1405], [1448, 1477, 1527, 1557], [1599, 1676, 1703, 1770]],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie', type=Path)
    parser.add_argument('output', type=Path, help='Use a new directory for each cut')
    parser.add_argument('--width', type=int, default=252)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    cap = cv2.VideoCapture(str(args.movie))
    if not cap.isOpened():
        raise SystemExit('Cannot read ' + str(args.movie))
    fps = cap.get(cv2.CAP_PROP_FPS)
    if abs(fps - 30) > 0.01:
        raise SystemExit('The frame list is for the 30 fps River timeline only.')
    width = args.width
    height = round(width * cap.get(cv2.CAP_PROP_FRAME_HEIGHT) / cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    wanted = {f for rows in GROUPS.values() for row in rows for f in row}
    frames = {}
    prev = None
    i = 0
    with (args.output / 'changes.csv').open('w', newline='') as out:
        log = csv.writer(out)
        log.writerow(['frame', 'seconds', 'mean_gray', 'mean_abs_gray_delta'])
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            delta = cv2.mean(cv2.absdiff(gray, prev))[0] if prev is not None else 0
            log.writerow([i, round(i / fps, 4), round(cv2.mean(gray)[0], 2), round(delta, 2)])
            prev = gray
            if i in wanted:
                tile = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)
                tile = cv2.copyMakeBorder(tile, 30, 0, 2, 2, cv2.BORDER_CONSTANT, value=(23, 20, 17))
                cv2.putText(tile, f'f{i:04}   {i/fps:05.2f}s', (8, 21),
                            cv2.FONT_HERSHEY_SIMPLEX, min(0.52, width / 330), (230, 225, 209), 1, cv2.LINE_AA)
                frames[i] = tile
            i += 1
    cap.release()
    if i != 1800:
        raise SystemExit(f'Expected the 1800-frame edit. Got {i}. Realign cuts before comparing.')
    for group, rows in GROUPS.items():
        sheet = np.vstack([np.hstack([frames[f] for f in row]) for row in rows])
        if not cv2.imwrite(str(args.output / (group + '.jpg')), sheet, [cv2.IMWRITE_JPEG_QUALITY, 93]):
            raise SystemExit('Failed to write ' + group)
    print(f'{i} frames decoded, {len(frames)} checkpoints, {len(GROUPS)} sheets')


if __name__ == '__main__':
    main()
