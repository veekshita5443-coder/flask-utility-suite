from flask import Flask

app=Flask(__name__)

@app.route('/')
def welcome():
    return "<center><big>Welcome to Flaskapp</big></center>"


if __name__ == '__main__':
    app.run(debug=True)










