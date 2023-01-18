from portfolio import app,mail
from flask import Flask, render_template, url_for, redirect, request, flash, jsonify
from flask_mail import Mail, Message

import pandas as pd
import json
import plotly
import plotly.express as px
import os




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




@app.route("/dashboard", methods=['GET', 'POST'])
def dashboard():
    data = pd.read_csv("portfolio/dashboard_data/dashboard_data.csv")
    creators_list = data['Creator'].unique().tolist()
    filt = request.form.get("creatorDropDown")
    if filt == None or filt == "All":
        filtered_data = data[data['Creator'].str.contains('Marvel Comics')]
        fig = px.bar(filtered_data, x = "Character", y="Speed")
        graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    else:
        filtered_data = data[data['Creator'].str.contains(filt)]
        fig = px.bar(filtered_data, x = "Character", y="Speed")
        graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    return render_template('dashboard.html', title="Dashboard", graphJSON=graphJSON, creator=filt, creators_list=creators_list)

















@app.route('/graph_examples')
def graph_examples():
    # graph 1
    df = px.data.medals_wide()
    fig1 = px.bar(df, x = "nation", y=['gold', 'silver', 'bronze'], title="Wide=Form Input")
    graph1JSON = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)

    #graph2
    df = px.data.iris()
    fig2 = px.scatter_3d(df, x = "sepal_length", y="sepal_width", z="petal_width", color="species", title = "Iris Dataset")
    graph2JSON = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)

    #graph3
    df = px.data.gapminder().query("continent=='Oceania'")
    fig3 = px.line(df, x="year", y="lifeExp", color='country', title="Life Expectancy")
    graph3JSON = json.dumps(fig3, cls=plotly.utils.PlotlyJSONEncoder)

    return render_template('dashboard2.html', title="Temp graphs", graph1JSON = graph1JSON, graph2JSON=graph2JSON, graph3JSON=graph3JSON)