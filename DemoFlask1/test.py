from flask import Flask,request
app = Flask(__name__)


@app.route('/add')
def adding():
  return f"The blessing moon"

@app.route('/shubh')
def print_name():
  return f"Shubhendu"

@app.route('/user')
def print_user():
  data = request.args.get('name')
  return f"{data}"

if __name__=='__main__':
  app.run(host="0.0.0.0")