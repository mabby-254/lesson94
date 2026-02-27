from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        number = int(request.form["number"])
        
        if number % 2 == 0:
            result = "The number is Even"
        else:
            result = "The number is Odd"
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)