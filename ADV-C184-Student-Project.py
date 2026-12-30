from tkinter import *
import requests
import json

root = Tk()
root.overrideredirect(True)
root.geometry("900x900")
root.configure(bg = "white")

#Setting labels

newsupdate = Label(root, text = "BBC News Update", font = ("Helvetica", 18, "bold"))
newsupdate.place(relx = 0.5, rely = 0.1, anchor = CENTER)

news1 = Label(root, font = 'arial 15 bold', fg = "blue", bg = "white", wraplength = 900, justify = LEFT)
news1.place(relx = 0.5, rely = 0.2, anchor = CENTER)

news_desc1=Label(root, font = 'arial 15 bold', fg = "red", bg = "white", wraplength = 900, justify = LEFT)
news_desc1.place(relx=0.5, rely=0.25, anchor = CENTER)

news2=Label(root, font = 'arial 15 bold', fg = 'blue', bg = 'white', wraplength = 900, justify = LEFT)
news2.place(relx=0.5, rely=0.3, anchor = CENTER)

news_desc2=Label(root, font = 'arial 15 bold', fg = 'red', bg = 'white', wraplength = 900, justify = LEFT)
news_desc2.place(relx=0.5, rely=0.35, anchor = CENTER)

news3=Label(root, font = 'arial 15 bold', fg = 'blue', bg = 'white', wraplength = 900, justify = LEFT)
news3.place(relx=0.5, rely=0.4, anchor = CENTER)

news_desc3=Label(root, font = 'arial 15 bold', fg = 'red', bg = 'white', wraplength = 900, justify = LEFT)
news_desc3.place(relx=0.5, rely=0.45, anchor = CENTER)

news4=Label(root, font = 'arial 15 bold', fg = 'blue', bg = 'white', wraplength = 900, justify = LEFT)
news4.place(relx=0.5, rely=0.5, anchor = CENTER)

news_desc4=Label(root, font = 'arial 15 bold', fg = 'red', bg = 'white', wraplength = 900, justify = LEFT)
news_desc4.place(relx=0.5, rely=0.55, anchor = CENTER)

news5=Label(root, font = 'arial 15 bold', fg = 'blue', bg = 'white', wraplength = 900, justify = LEFT)
news5.place(relx=0.5, rely=0.6, anchor = CENTER)

news_desc5=Label(root, font = 'arial 15 bold', fg = 'red', bg = 'white', wraplength = 900, justify = LEFT)
news_desc5.place(relx=0.5, rely=0.65, anchor = CENTER)

def getNews():
    api_request = requests.get("https://newsapi.org/v1/articles?source=bbc-news&sortBy=top&apiKey=646b151bfd2544be92578d6cdc9e1fe4")
    api_output_json = json_loads(api_request.content)
    
    title1 = api_output_json['articles'][0]["title"]
    desc1 = api_output_json['articles'][0]["description"]
    
    title2 = api_output_json['articles'][2]["title"]
    desc2 = api_output_json['articles'][2]["description"]
    
    title3 = api_output_json['articles'][3]["title"]
    desc3 = api_output_json['articles'][3]["description"]
    
    title4 = api_output_json['articles'][5]["title"]
    desc4 = api_output_json['articles'][5]["description"]
    
    title5 = api_output_json['articles'][9]["title"]
    desc5 = api_output_json['articles'][9]["description"]
    
    news1['text'] = "Title: " + title1
    news_desc1['text'] = "Description: " + desc1
    
    news2['text'] = "Title: " + title2
    news_desc2['text'] = "Description: " + desc2
    
    news3['text'] = "Title: " + title3
    news_desc3['text'] = "Description: " + desc3
    
    news4['text'] = "Title: " + title4
    news_desc4['text'] = "Description: " + desc4
    
    news5['text'] = "Title: " + title5
    news_desc5['text'] = "Description: " + desc5

getNews()
root.mainloop()