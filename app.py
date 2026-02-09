from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html", title="Home Page")

@app.route("/about")
def about():
    return render_template("about.html", title="About Us")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        return render_template("contact.html", title="Contact Us", submitted=True)
    return render_template("contact.html", title="Contact Us", submitted=False)

if __name__ == "__main__":
    app.run(debug=True)