from os import *
from moviepy.editor import VideoFileClip


directory = "./"
for filename in listdir(directory):
    if(filename.endswith(".mp4")):
        try:
            print(filename)
            clip = VideoFileClip(filename)
            name = filename.split(".")[0]
            clip.write_gif(f"{name}.gif")
            remove(filename)
        except Exception as e:
            print(e)
            pass
