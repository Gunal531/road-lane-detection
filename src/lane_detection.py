import cv2
import numpy as np
from .utils import region_of_interest, draw_lines

def detect_lanes(frame):

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5,5), 0)

    edges = cv2.Canny(blur, 50, 150)

    cropped = region_of_interest(edges)

    lines = cv2.HoughLinesP(
        cropped,
        2,
        np.pi/180,
        100,
        np.array([]),
        minLineLength=40,
        maxLineGap=5
    )

    line_image = draw_lines(frame, lines)

    combo = cv2.addWeighted(frame, 0.8, line_image, 1, 1)

    return combo