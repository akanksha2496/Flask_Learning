from flask import Flask, render_template, request

'''
It create an instace of flask class, 
which will be your WSGI (Web setrver Gateway interface) application.
which will further intreact wih webserver itself.
'''

#### WSGI appliation.
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask...</H1></html>"


@app.route("/index", methods=['GET'])
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')


@app.route("/form", methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        # Process the form data here
        return f"Form submitted successfully! Hello, {name}!"
    return render_template('form.html')


@app.route("/submit", methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        # Process the form data here
        return f"Form submitted successfully! Hello, {name}!"
    return render_template('form.html')

##variable rules in flask
@app.route("/success/<int:score>", methods=['GET', 'POST'])
def success(score):
    res = "success" if score >= 50 else "failure"
    return f"Your score is {score} and you are {res}!"

'''Entry point for an application'''
if __name__== "__main__":
    app.run(debug=True)