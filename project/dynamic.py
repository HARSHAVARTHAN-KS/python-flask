from flask import Flask, render_template

app = Flask(__name__)

# Basic page
@app.route("/")
def home():
    return render_template("about.html")

@app.route("/variable")
def var():
    return render_template("variable_example.html", name="Geeksforgeeks")

@app.route("/if")
def ifelse():
    return render_template("if_example.html", name="Practice GeeksforGeeks")

@app.route("/for")
def for_loop():
    courses = ['Java', 'Python', 'C++', 'MATLAB']
    return render_template("for_example.html", courses=courses)

if __name__ == "__main__":
    app.run(debug=True)