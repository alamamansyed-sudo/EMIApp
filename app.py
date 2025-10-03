from flask import flask
app=Flask(__name__)
@app.route('/')
def home():
    return "EMI app";
@app.route('/register')
def register():
    return "get loan inputs"
if __name__==__main__;
   app.run(debug=True)