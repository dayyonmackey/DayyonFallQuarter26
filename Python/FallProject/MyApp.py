# import the Flask Library into this file
from flask import Flask, render_template

# CREATE APP
app = Flask(__name__)

# APP DATA
reportCard = [
    {
        "Name": "Philantrophic",
        "Grade": "B+",
        "Research": "DoorDash increase wages to their workers, they support their community in "
        "starvation, but make financial pledges to businesses rather than charity to their community."
    },
    {
        "Name": "Ethical",
        "Grade": "B",
        "Research": "DoorDash haven't settled much ethical areas in their policies."
    },
    {
        "Name": "Economic",
        "Grade": "B-",
        "Research": "DoorDash has profitable benefits and strong investor returns, but reportedly faces with criticism in finance."
    },
    {
        "Name": "Legal",
        "Grade": "C+",
        "Research": "DoorDash faces numerous lawsuits despite their committments to resolving their issues."
    },
]

# APP ROUTES
@app.route ('/') # The route for the home page
def Index(): # This function is called when the home page is loaded
    # Load the index html template
    return render_template("index.html", pillars=reportCard)

@app.route ('/philantrophic')
def Philantrophic():
    for pillar in reportCard:
        if pillar["Name"] == "Philantrophic":
            return render_template("philantrophic.html", pillar = pillar)

@app.route ('/ethical')
def Ethical():
    # loop through every dictionary in the reportcard list
    for pillar in reportCard:
        # Check if this is the "ethical" dictionary
        if pillar["Name"] == "Ethical":
            # Send only the ethical dictionary to ethical.html
            return render_template("ethical.html", pillar = pillar)

@app.route ('/economic')
def Economic():
    for pillar in reportCard:
        if pillar["Name"] == "Economic":
            return render_template("economic.html", pillar = pillar)

@app.route ('/legal')
def Legal():
    for pillar in reportCard:
        if pillar["Name"] == "Legal":
            return render_template("legal.html", pillar = pillar)

if __name__ == '__main__':
    app.run(debug = True)