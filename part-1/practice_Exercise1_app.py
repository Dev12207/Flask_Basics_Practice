from flask import Flask

app=Flask(__name__)
@app.route('/')
def home():
    return "This is For My Practice"
@app.route('/about')
def about():
    return "This is for the about Page of My Practice"
if __name__=='__main__':
    app.run(debug=True)
