import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from PV import makeVideo

root = tk.Tk()
root.title("Photos To Video")
root.geometry("350x350")
chosenFolder = "test"
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)
root.columnconfigure(3, weight=1)
finished = False
sourcePath = tk.StringVar(value="Selected source will appear here")
destPath = tk.StringVar(value="Selected destination will appear here")

tk.Label(root, text="File Name").grid(row=0, column=2)
chosenFileName = tk.Entry(root)
chosenFileName.grid(row=1, column=2)
tk.Label(root, textvariable=sourcePath).grid(row=2, column=2)
tk.Label(root, textvariable=destPath).grid(row=4, column=2)
tk.Label(root, text="Time per each picture (in seconds)").grid(row=6, column=2)

chosenTime = tk.Entry(root)
chosenTime.grid(row=7, column=2)

def selectFolderSource():
    filePath = filedialog.askdirectory(initialdir=Path.home(), title="Select a folder")
    sourcePath.set(filePath)

def selectFolderDest():
    filePath = filedialog.askdirectory(initialdir=Path.home(), title="Select a folder")
    destPath.set(filePath)
    

def createVideo():
    if sourcePath.get() != "Selected source will appear here" and destPath.get() != "Selected destination will appear here" and chosenFileName.get() != "" and chosenTime.get() != "":
        try:  
            makeVideo(inputDir=sourcePath.get(), saveDir=destPath.get(), fileName=chosenFileName.get(), duration=float(chosenTime.get()))
            global finished
            finished = True
        except Exception as e:
            print(e)
            
    if finished == True:
        messagebox.showinfo("Photo to Video", "The video has been created")
        finished = False

tk.Button(root, text="Select a source folder", command=selectFolderSource).grid(row=3, column=2)
tk.Button(root, text="Select a destination folder", command=selectFolderDest).grid(row=5, column=2)
tk.Button(root, text="Start video creation", command=createVideo).grid(row=8, column=2)

root.mainloop()