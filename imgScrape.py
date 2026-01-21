from bs4 import BeautifulSoup
import requests
import os
from time import sleep
from urllib.parse import urljoin
import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import filedialog

# URL OF THE WEBSITE
url = "https://kpopping.com/documents/"

# CUSTOM HEADERS TO MIMIC A BROWSER, NEED TO CHANGE DEPENDING ON THE WEBSITE
headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://kpopping.com/"
    }

directory = ""

# WHAT IS LOOKED FOR NEEDS TO BE CHANGED DEPENDING ON THE WEBSITE
def searchForImgTag(url):
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')
    imgs = []

    links = soup.find_all(
        "a",
        rel="nofollow",
        attrs={"data-fancybox": "gallery"}
    )
    for link in links:
        img = link.find("img")
        if img and img.get("src"):
            imgs.append(img)

    return imgs

# FUNCTION TO DOWNLOAD IMAGES
def downloadImages():
    if linkOne.get() != "":
        imgs = searchForImgTag(linkOne.get())
        
        for img in imgs:
            img_url = urljoin(linkOne.get(), img["src"])
            fileName = os.path.basename(img["src"].split("?")[0])
            ext = os.path.splitext(fileName)[1]

            fullPath = os.path.join(directory, os.path.splitext(fileName)[0])

            r = requests.get(img_url, headers=headers)
            with open(fullPath + ext, 'wb') as file:
                file.write(r.content)

            print(f"Downloaded: {fullPath + ext}")
            sleep(2)

        print("Finished downloading images from first link.")

    if linkTwo.get() != "":
        imgs = searchForImgTag(linkTwo.get())

        for img in imgs:
            img_url = urljoin(linkTwo.get(), img["src"])
            fileName = os.path.basename(img["src"].split("?")[0])
            ext = os.path.splitext(fileName)[1]

            fullPath = os.path.join(directory, os.path.splitext(fileName)[0])

            r = requests.get(img_url, headers=headers)
            with open(fullPath + ext, 'wb') as file:
                file.write(r.content)

            print(f"Downloaded: {fullPath + ext}")
            sleep(2)

        print("Finished downloading images from second link.")

    if linkThree.get() != "":
        imgs = searchForImgTag(linkThree.get())

        for img in imgs:
            img_url = urljoin(linkThree.get(), img["src"])
            fileName = os.path.basename(img["src"].split("?")[0])
            ext = os.path.splitext(fileName)[1]

            fullPath = os.path.join(directory, os.path.splitext(fileName)[0])

            r = requests.get(img_url, headers=headers)
            with open(fullPath + ext, 'wb') as file:
                file.write(r.content)

            print(f"Downloaded: {fullPath + ext}")
            sleep(2)
            
        print("Finished downloading images from third link.")

# FUNCTION TO SELECT DOWNLOAD FOLDER FROM COMPUTER
def selectFolder():
    global directory
    directory = filedialog.askdirectory(title="Select Download Folder")
    folderLabel.config(text=f"Download Folder: {directory}")



# GUI SETUP
root = Tk()
root.title("Image Scraper GUI")
root.geometry("720x400")
root.resizable(False, False)
app = Frame(root)
app.pack(pady=20)

linkOne = StringVar()
linkTwo = StringVar()
linkThree = StringVar()

titleLabel = ttk.Label(app, text="Image Scraper GUI")
titleLabel.pack(pady=10)

linkOneEntry = ttk.Entry(app, textvariable=linkOne)
linkOneEntry.pack(pady=10, ipadx=175, ipady=5)
linkTwoEntry = ttk.Entry(app, textvariable=linkTwo)
linkTwoEntry.pack(pady=10, ipadx=175, ipady=5)
linkThreeEntry = ttk.Entry(app, textvariable=linkThree)
linkThreeEntry.pack(pady=10, ipadx=175, ipady=5)

selectFolderButton = ttk.Button(app, text="Select Download Folder", command=lambda: selectFolder())
selectFolderButton.pack(pady=10)
folderLabel = ttk.Label(app, text=f"Download Folder: {directory}")
folderLabel.pack(pady=10)
scrapeButton = ttk.Button(app, text="Start Scraping", command=lambda: downloadImages())
scrapeButton.pack(pady=10)

root.mainloop()