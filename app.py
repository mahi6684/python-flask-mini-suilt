from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<center><big> Qs_flaskapp</big></center> <hr>"
@app.route('/bcode')
def bcode():
    return redirect(ur_for('/bcode.py')
@app.route('/surl')
def url():
    return redirect(ur_for('/surl.py')
if __name__ == '__main__':
    app.run(debug=True)
