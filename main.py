#flask in python web framework used to build web applications and backend servesr


from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<h1>Welcome to H-GPT!</h1>"

if __name__ == "__main__":
    app.run(debug=True)
