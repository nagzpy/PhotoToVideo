import os
from PIL import ImageOps, Image
from moviepy import ImageSequenceClip
from pillow_heif import register_heif_opener
import numpy as np
import time

register_heif_opener()

validExtensions = ["jpg", "jpeg", "heic", "png"]

def makeVideo(inputDir, saveDir, fileName, duration):
    imgList = []
    for x in os.listdir(inputDir):
        txt = x.split(".")
        if txt[-1].lower() in validExtensions:
            pth = os.path.join(inputDir, x)
            with Image.open(pth) as img:
                finImg = ImageOps.pad(img, (1920, 1080), color="black")
                imgList.append(np.asarray(finImg))

    vid = ImageSequenceClip(imgList, fps=1/duration)
    if os.path.exists(os.path.join(saveDir, fileName+".mp4")):
        fileName += str(time.time())
    vid.write_videofile(os.path.join(saveDir, fileName+".mp4"))

