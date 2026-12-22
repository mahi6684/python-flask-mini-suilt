from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<center><big> Qs_flaskapp</big></center> <hr>"
if __name__ == '__main__':
    app.run(debug=True)
