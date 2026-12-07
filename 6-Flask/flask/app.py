from flask import Flask, render_template, request, redirect, url_for

'''

'''

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to Home page"

# Render the pages
@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

# pass params in url
@app.route("/result/<name>/<int:score>", methods = ["GET"])
def result(name,score):
    res = ''
    if score >= 40:
        res = "Passed"
    else:
        res = "Failed"
        
    res = {"name": name, "score" : score, "result" : res}
    
    return render_template("result.html", results = res)

#post and get route
@app.route("/table", methods = ["GET", "POST"])
def table():
    if request.method == "GET":   
        return render_template("tableget.html")
    else:
        number = int(request.form['number'])
        return render_template("tablepost.html", number = number)

#dynamic url and redirect
@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        name = request.form["name"]
        science = float(request.form["science"])
        math = float(request.form["math"])
        data_science = float(request.form["data_science"])
        artificial_int = float(request.form["artificial_int"])
        
        avg_marks = (science+math+data_science+artificial_int)/4
    else:
        return render_template("resultSubmit.html")
    return redirect(url_for("result", name=name, score = avg_marks))    
        
   
if __name__ == "__main__":
    app.run(debug = True)