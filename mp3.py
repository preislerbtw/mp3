from pytubefix import YouTube
import os

yt = YouTube(str(input("Enter the YouTube video URL: ")))
video = yt.streams.filter(only_audio=True).first()
print("Enter destination (leave blank for current directory)")
destination = str(input(">> ")) or '.'

outFile = video.download(output_path=destination)
base, ext = os.path.splitext(outFile)
newFile = base + '.mp3'
os.rename(outFile, newFile)

print(yt.title + " has been successfully downloaded!")

