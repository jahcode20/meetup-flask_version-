from flask import Flask, redirect, render_template, request, url_for
from pymongo import MongoClient
client = MongoClient()
import pprint

db = client.trackerDB
###data = db.list_collection_names()
##metupdata = []
meetups = db.meetups  
##for meetup in meetups.find():
##    metupdata.append(meetup)
##
##print(metupdata)

app = Flask(__name__)

@app.route("/")
def Index():
    meetupData = []
   ## item_number = 1
   ## for meetup in meetups.find():
   ##     meetup["number"] = item_number 
   ##     print("hi")
   ##     meetupData.append(meetup)
   ##     item_number += 1
##
   ## print(meetupData)

    return render_template("index.html")


@app.route("/signin", methods=['POST'])
def Signin():
    if request.method == "POST":
        user = {}
        user["email"] = request.form["email"]
        user["password"] = request.form["password"]
        print(user)
        return redirect(url_for("Index",  code=302))

@app.route("/auth")
def auth():
    return render_template("signin.html")

@app.route("/addmeetout")
def Addmeetout():
    return render_template("addmeetout.html")


@app.route("/postmeetup", methods=["POST"])
def Postmeetout():
    if request.method == 'POST':
       title = request.form["title"]
       address = request.form["address"]
       url = request.form["url"]
       description = request.form["description"]
       meetup ={ "title": title, "address": address, "image": url, "description": description}
       print(meetup)
       #meetups.insert_one(meetup)
       return redirect(url_for("Index"))
    

if __name__ =="__main__":
    app.run(debug= True)