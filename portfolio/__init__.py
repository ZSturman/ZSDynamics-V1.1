import datetime
from flask import Flask, render_template, url_for, redirect, request, flash
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['SECRET_KEY'] = 'REMOVED'

app.config['DEBUG'] = True
app.config['TESTING'] = False

app.config['MAIL_SERVER'] = "smtp.gmail.com"
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_DEBUG'] = True

app.config['MAIL_USERNAME'] = "zacharysturman@zsdynamics.com"
app.config['MAIL_PASSWORD'] = "REMOVED"

app.config['MAIL_DEFAULT_SENDER'] = ("Zachary from ZSDynamics.com", "ZS@ZSDynamics.com")
app.config['MAIL_MAX_EMAILS'] = "None"
#app.config['MAIL_SUPRESS_SEND'] = True
app.config['MAIL_ASCII_ATTACHMENTS'] = "False"

mail = Mail()
mail.init_app(app)


def redirect_url(default='home'):
    return request.args.get('next') or \
           request.referrer or \
           url_for(default)

def add_subscriber(name, email):
    print("New Subscriber!")
    print("name:", name)
    print("email:", email)
    msg = Message(
        subject = 'New Subscriber: '+name,
        recipients= ["zasturman@gmail.com", "zacharysturman@zsdynamics.com"],
        body = "name: "+name+"\n email: "+email
    )
    mail.send(msg)



@app.route('/send_mail', methods=["GET", "POST"])
def send_mail():
    name = request.form.get("name")
    email = request.form.get("email")
    input_message = request.form.get("message")

    msg = Message(
        subject = 'Does the Test work?!',
        recipients= [email],
        html = """<h5>Hello, """+name+""". Thank you for reaching out</h5><br><br> <p><em>Here's what you said: </em></p> <br> <p>"""+ input_message +"""  <button>Click Me!</button>"""
    )
    mail.send(msg)
    return redirect(redirect_url())



@app.route('/subscribe', methods=["GET", "POST"])
def subscribe():
    name = request.form.get("new-subscribers-name")
    email = request.form.get("new-subscribers-email")

    msg = Message(
        subject = 'Welcome '+name+"!",
        recipients= [email],
        html = """<h5>Hello, """+name+""". Thank you for subscribing</h5><br> <p>Would you like to see the coolest stuff ZSDynamics has made?</p><br> <a href="youtube.com">Yes, of course</a>"""
    )

    add_subscriber(name, email)

    mail.send(msg)

    flash(f'Check your email for your welcome basket', 'success')


    return redirect(redirect_url())


@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', title="Home")

@app.route("/about")
def about():
    return render_template('about.html', title="About")

@app.route("/portfolio")
def portfolio():
    return render_template('portfolio.html', title="Portfolio")

@app.route("/data_analytics")
def data_analytics():
    return render_template('data_analytics.html', title="Data Analytics")

@app.route("/back_end")
def back_end():
    return render_template('back_end.html', title="Back-end Developer")
    
@app.route("/front_end")
def front_end():
    return render_template('front_end.html', title="Front-end Developer")

@app.route("/contact")
def contact():
    return render_template('contact.html', title="Contact Page")

@app.route("/services")
def services():
    return render_template('services.html', title="Services Page")

@app.route("/sliding_scale_project_page")
def sliding_scale_project_page():
    return render_template('sliding_scale_project.html', title="Examining Tip Redistributing")
