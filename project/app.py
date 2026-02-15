from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello from Flask!'


@app.route('/student')
def student():
    return 'Hello Vartha!'

if __name__ == '__main__':
    app.run(debug=True)
