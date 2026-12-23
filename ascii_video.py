"""Play a video (or webcam) as live ASCII art.

Setup:  pip install opencv-python numpy
Run:    python ascii_video.py myvideo.mp4
        python ascii_video.py              (uses webcam)
Quit:   press Q or ESC
"""
import sys
import time

import cv2
import numpy as np

CHARS = " .:-=+*#%@"      # dark -> bright
COLS = 140                # more columns = more detail, but slower
CELL_W, CELL_H = 7, 11    # pixel size of one character


def make_tiles():
    """Draw each character once, so frames can be built very fast."""
    tiles = np.zeros((len(CHARS), CELL_H, CELL_W), np.uint8)
    for i, ch in enumerate(CHARS):
        cv2.putText(tiles[i], ch, (0, CELL_H - 2),
                    cv2.FONT_HERSHEY_PLAIN, 0.7, 255, 1)
    return tiles


def frame_to_ascii(frame, tiles):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)                    # boost contrast

    h, w = gray.shape
    rows = max(1, int(COLS * h / w * CELL_W / CELL_H))  # keep aspect ratio
    small = cv2.resize(gray, (COLS, rows), interpolation=cv2.INTER_AREA)

    # brightness 0-255 -> character index
    idx = small.astype(int) * (len(CHARS) - 1) // 255

    # (rows, cols, CELL_H, CELL_W) -> one big image
    return tiles[idx].transpose(0, 2, 1, 3).reshape(rows * CELL_H, COLS * CELL_W)


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else 0
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        sys.exit(f"Error: could not open {source}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    tiles = make_tiles()

    while True:
        start = time.time()
        ok, frame = cap.read()
        if not ok:
            break
        if source == 0:
            frame = cv2.flip(frame, 1)               # mirror the webcam

        cv2.imshow("ASCII Video", frame_to_ascii(frame, tiles))

        # wait just long enough to keep the original speed
        delay = max(1, int((1 / fps - (time.time() - start)) * 1000))
        key = cv2.waitKey(delay) & 0xFF
        if key in (27, ord("q"), ord("Q")):
            break
        if cv2.getWindowProperty("ASCII Video", cv2.WND_PROP_VISIBLE) < 1:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
