from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    {
        'name':'harsha',
        'college':'kec'
    }
    return render_template("about.html", name=name, college=college)
    

if __name__ == "__main__":
    app.run(debug=True)