from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello from Flask!'


@app.route('/stuvvv')
@app.route('/studvvv')
@app.route('/student')
def student():
    return 'Hello Vartha!'


@app.route('/student/<name>')
def student_name(name):
    return f'Hello {name}!'


@app.route('/student/<name>/<age>')
def student_name_age(name, age):
    return f'Hello {name}! You are {age} years old.'


if __name__ == '__main__':
    app.run(debug=True)
