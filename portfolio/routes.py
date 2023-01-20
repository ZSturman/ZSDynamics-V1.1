from portfolio import app,mail
from flask import Flask, render_template, url_for, redirect, request, flash, jsonify, session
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
    dataframe = data

    creators_list = data['Creator'].unique().tolist()
    alignments_list = data['Alignment'].unique().tolist()

    creators_list.sort()
    alignments_list.sort()

    creators_list.insert(0, "All")
    alignments_list.insert(0, "All")



    if request.method == 'POST':
        session['creator'] = request.form.get('creator')
        session['alignment'] = request.form.get('alignment')
        session['character'] = request.form.get('character')

        if session['creator'] == None:
            creator_filter = creator_filter
            character_list = data['Character'].unique().tolist()
        else:
            creator_filter = session.get('creator')
            character_list_filter = data[data['Creator'].isin([creator_filter])]
            character_list = character_list_filter['Character'].tolist()
            print("character_list",character_list)



        if session['alignment'] == None:
            alignment_filter = alignment_filter
        else:
            alignment_filter = session.get('alignment')

        if session['character'] == None:
            character_filter = character_filter
        else:
            character_filter = session.get('character')

    else:
        creator_filter = "All"
        alignment_filter = "All"
        character_filter = None
        character_list = data['Character'].unique().tolist()
        
    character_list.sort()


    

    



    if creator_filter == None or creator_filter == "All":
        creator_data = data
    else:
        creator_data = data[data['Creator'].str.contains(creator_filter)]

    if alignment_filter == None or alignment_filter == "All":
        filtered_data = creator_data
    else:
        filtered_data = creator_data[data['Alignment'].str.contains(alignment_filter)]



    alignment_colors = {'Bad': 'red', 'Neutral': 'yellow', 'Good': 'green', 'Unknown':'black'}
    filtered_data['color'] = filtered_data['Alignment'].map(alignment_colors)


    strength_data = filtered_data.sort_values(by="Strength", ascending=False).head(15)
    strength_fig = px.bar(strength_data, y = "Character", x="Strength", orientation='h', color='Alignment')
    strength_fig.update_layout(xaxis_range=[0,100], legend=dict(title='Alignment'))
    strength_graph = json.dumps(strength_fig, cls=plotly.utils.PlotlyJSONEncoder)


    speed_data = filtered_data.sort_values(by="Speed", ascending=False).head(15)
    speed_fig = px.bar(speed_data, y = "Character", x="Speed", orientation='h', color='Alignment')
    speed_fig.update_layout(xaxis_range=[0,100])
    speed_graph = json.dumps(speed_fig, cls=plotly.utils.PlotlyJSONEncoder)

    intelligence_data = filtered_data.sort_values(by="Intelligence", ascending=False).head(15)
    intelligence_fig = px.bar(intelligence_data, y = "Character", x="Intelligence", orientation='h', color='Alignment')
    intelligence_fig.update_layout(xaxis_range=[0,100])
    intelligence_graph = json.dumps(intelligence_fig, cls=plotly.utils.PlotlyJSONEncoder)

    durable_data = filtered_data.sort_values(by="Durability", ascending=False).head(15)
    durable_fig = px.bar(durable_data, y = "Character", x="Durability", orientation='h', color='Alignment')
    durable_fig.update_layout(xaxis_range=[0,100])
    durable_graph = json.dumps(durable_fig, cls=plotly.utils.PlotlyJSONEncoder)

    combat_data = filtered_data.sort_values(by="Combat", ascending=False).head(15)
    combat_fig = px.bar(combat_data, y = "Character", x="Combat", orientation='h', color='Alignment')
    combat_fig.update_layout(xaxis_range=[0,100])
    combat_graph = json.dumps(combat_fig, cls=plotly.utils.PlotlyJSONEncoder)

    power_data = filtered_data.sort_values(by="Power", ascending=False).head(15)
    power_fig = px.bar(power_data, y = "Character", x="Power", orientation='h', color='Alignment')
    power_fig.update_layout(xaxis_range=[0,100])
    power_graph = json.dumps(power_fig, cls=plotly.utils.PlotlyJSONEncoder)




    return render_template('dashboard.html', title="Dashboard", speed_graph=speed_graph, strength_graph = strength_graph, intelligence_graph=intelligence_graph, creator=creator_filter, alignment=alignment_filter, durable_graph=durable_graph, combat_graph=combat_graph, power_graph=power_graph, creators_list=creators_list, alignments_list=alignments_list, character_list=character_list, character=character_filter, all_data = dataframe.to_html())

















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