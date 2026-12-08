from flask import flask
app=Flask(__name__)
@app.route('/')
def home():
    return "EMI app";
@app.route('/register')
def register():
    return "get loan in"
@app.route('/validate')
def validate():
    return "get loan inputs validate form"

@app.route('/borrower')
def borrower():
    return "borrower details"
@app.route('/repayment')
def repayment():
    return "repayment details"
    @app.route('/plan')
def emiplan():
    return "emiplan" details"
@app.route('/default')
def default():
    return "default"
if __name__==__main__;
   app.run(debug=True)