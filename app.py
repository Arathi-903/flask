from flask import Flask, redirect, render_template,url_for 

app = Flask (__name__)

@app.route('/')
def contact():
    return render_template('contact.html')


@app.route('/')
def home():
    return render_template('home.html')



if __name__ == '__main__':
    app.run(debug = True)
