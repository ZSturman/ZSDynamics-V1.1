from portfolio import app,mail
from flask import Flask, render_template, url_for, redirect, request, flash, jsonify, session
from flask_mail import Mail, Message

import pandas as pd
import json
import plotly
import plotly.express as px
import plotly.graph_objects as go
import os
import re
import random


reviews_list = [
    {"review":"I was impressed by Zachary's expertise in data cleaning and analysis. The results were presented in an organized and easy-to-understand way.", "source":"John Doe, XYZ Inc."},
    {"review":"Working with Zachary on our data visualization project was a pleasure. The final product exceeded our expectations and was delivered on time.", "source":"Jane Doe, ABC Ltd."},
    {"review":"As a Python beginner, I appreciated Zachary's patience and clear explanations. Zachary helped me understand complex concepts and execute a successful project.", "source":"Bob Smith, Tech Company"},
    {"review":"I was pleased with Zachary's professionalism throughout our data analysis project. Communication was prompt and results were delivered as promised.", "source":"Rachel Lee, Marketing Agency"},
    {"review":"The data visualizations created by Zachary for our team were outstanding. They were not only visually appealing but also effectively conveyed the key insights.", "source":"Tom Brown, Financial Institute"},
    {"review":"I highly recommend Zachary for any data cleaning or analysis project. Zachary's attention to detail and efficiency saved us a lot of time and effort.", "source":"Sarah Johnson, Retail Company"},
    {"review":"As a manager, I appreciate Zachary's communication skills and ability to deliver results on time. Zachary is a true asset to any team.", "source":"David Lee, Consulting Firm"},
    {"review":"I was impressed by Zachary's skill with Python. The scripts Zachary wrote for our company have saved us a significant amount of time and effort.", "source":"Emily Davis, Manufacturing Company"},
    {"review":"Working with Zachary on our data analysis project was a seamless experience. Zachary was able to turn our raw data into meaningful insights with ease.", "source":"Michael Anderson, Healthcare Company"},
    {"review":"I highly recommend Zachary for their professionalism and expertise in data analysis. Zachary helped us make data-driven decisions that improved our bottom line.", "source":"Jessica Parker, Software Company"}
    ]



mailing_list_txt_list=["Unlock the secrets to better data-driven decisions with exclusive insights and analysis", "Sign up now for personalized tips delivered straight to your inbox", "Join Zachary's community of data science enthusiasts and receive the latest news, tutorials, and case studies in your inbox", "Be the first to know the latest breakthroughs in data science - sign up for Zachary's newsletter now"]

email_subject_line_list = ['Request for Data Science/ Data Analysis Information']

email_body_list = ["Hi Zachary,%0D%0A%0D%0A I hope this email finds you well. I came across your portfolio website and was impressed by your experience and expertise in data science. I am interested in learning more about your services and would appreciate it if you could share with me more information on the projects you've worked on, your rates, and availability.%0D%0A%0D%0A Thank you for your time and I look forward to hearing back from you soon."]

subscriber_list = ['subscriber@example.com']


@app.context_processor
def random_txt_subscribe():
    mailing_list_txt = random.choice(mailing_list_txt_list)
    email_subject_line = random.choice(email_subject_line_list)
    email_body = random.choice(email_body_list)
    return dict(mailing_list_txt = mailing_list_txt, email_subject_line=email_subject_line, email_body=email_body, reviews_list=reviews_list)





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

    def to_emailer():

        if email in subscriber_list:
            msg = Message(
            subject = 'Thanks for reaching out!',
            recipients= [email],
            html = """<h5>Hello, """+name+""". Thank you for reaching out</h5><br><br> <p><em>Here's what you said: </em></p> <br> <p>"""+ input_message +"""  <button>Click Me!</button>"""
            )
        else:
            msg = Message(
            subject = 'Thanks for reaching out!',
            recipients= [email],
            html = """<h5>Hello, """+name+""". Thank you for reaching out</h5><br><br> Why dont you subscribe bro?  <button>Subscribe!</button>"""
        )
        
        mail.send(msg)

    def to_me():
        msg = Message(
            subject = 'To Me',
            recipients= ["zacharysturman@zsdynamics.com"],
            html = "from: "+name+" email: "+email+" message: "+input_message
        )
        mail.send(msg)
    
    to_emailer()
    to_me()
    flash(f"Thanks for reaching out! A reply will be sent to your email soon", 'success')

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
    all_data = pd.read_csv("portfolio/dashboard_data/dashboard_all_columns_with_imgs.csv")
    num_vs=2
    random_rows = all_data

    level_list = all_data['Level'].unique().tolist()
    level_list = sorted(level_list)
    creator_list = all_data['Creator'].unique().tolist()
    creator_list = sorted(creator_list)
    tier_list = all_data['Tier'].unique().tolist()
    tier_list = sorted(tier_list)

    if request.method == 'POST':
        session['level'] = request.form.get('selectLevel')
        session['creator'] = request.form.get('selectCreator')
        if session['level'] != "any":
            level_filter = session.get('level')
            if level_filter == 'Any':
                level_filter = None
            else:
                level_filter = int(level_filter)
                all_data = all_data[all_data['Level']== level_filter]
                print("Level - ", all_data.shape)

        if session['creator'] != "any":
            creator_filter = session.get('creator')
            if creator_filter == 'Any':
                creator_filter = None
            else:
                all_data = all_data[all_data['Creator']== creator_filter]
                print("Creator - ", all_data.shape)
    else:
        level_filter = None
        creator_filter=None
    
    html_data = all_data.drop('Super_powers', axis=1)

    data_shape = all_data.shape
    data_shape = int(data_shape[0])
    if data_shape < 2:
        not_enough_data = True
    else:
        not_enough_data = False
        random_rows = all_data.sample(n=num_vs)

    import_list = []
    counter = 0
    for i, row in random_rows.iterrows():
        var_name = "row" + str(counter)
        var_char = "char_img" + str(counter)
        character = row['Character']
        character = re.sub(r"[^a-zA-Z0-9()-]", "_", character)
        creator = row['Creator_World']
        creator = re.sub(r"[^a-zA-Z0-9()-]", "_", creator)
        char_img = "images/db_chars/"+character+"_"+creator+".jpg"
        globals()[var_name] = row
        globals()[var_char] = char_img
        import_list.append(var_char)
        import_list.append(var_name)
        counter += 1

    max_index = random_rows['Overall'].idxmax()

    winner = random_rows.at[max_index, 'Character']

    keep_columns = ['Combat', 'Durability', 'Intelligence', 'Power', 'Speed', 'Strength']
    random_rows = random_rows[keep_columns]

    color1 = "rgba(139, 218, 234, 0.9)"
    color1_border = "rgb(91, 144, 155)"
    color2 = "rgba(234, 139, 139, 0.9)"
    color2_border = "rgb(169, 99, 99)"

    color_map = [color1, color2]
    color_border = [color1_border, color2_border]
    names = [row0['Character'], row1['Character']]


    vs_fig=go.Figure()
    for i in range(num_vs):
        vs_fig.add_trace(go.Bar(x=random_rows.columns, y=random_rows.iloc[i], marker=dict(color=color_map[i], line=dict(width=2, color=color_border[i])), name=names[i], hoverinfo='x+y+text'))

    vs_fig.update_layout(barmode='group', yaxis_range=[0,105], showlegend=False, paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=25, t=25, b=25), xaxis=dict(showgrid=False, tickfont=dict(color='rgba(255, 255, 253, 0.815)', size=16)), yaxis=dict(showgrid=False, tickfont=dict(color='rgba(255, 255, 253, 0.815)')), plot_bgcolor='rgba(0,0,0,0)', hoverlabel=dict(font=dict(size=18, color='white'), bgcolor='black'))
    graphJSON = json.dumps(vs_fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    return render_template('dashboard.html', title="Dashboard", graphJSON=graphJSON, row0=row0, row1=row1, winner=winner, char_img1=char_img1, char_img0=char_img0, level_list=level_list, level_filter=level_filter, creator_list=creator_list, creator_filter=creator_filter, html_table=html_data.to_html(classes='html_dashboard', border=1), not_enough_data=not_enough_data)





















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






@app.route("/dashboard_old", methods=['GET', 'POST'])
def dashboard_old():
    data = pd.read_csv("portfolio/dashboard_data/dashboard_data.csv")


    creators_list = data['Creator'].unique().tolist()
    alignments_list = data['Alignment'].unique().tolist()

    creators_list.sort()
    alignments_list.sort()

    creators_list.insert(0, "All")
    alignments_list.insert(0, "All")

    html_data = data

    if request.method == 'POST':
        session['creator'] = request.form.get('creator')
        session['character'] = request.form.get('character')

        if session['creator'] == None:
            creator_filter = creator_filter
            character_list = data['Character'].unique().tolist()
        else:
            creator_filter = session.get('creator')
            character_list_filter = data[data['Creator'].isin([creator_filter])]
            character_list = character_list_filter['Character'].tolist()



        if session['character'] == None:
            character_filter = character_filter
        else:
            character_filter = session.get('character')

    else:
        creator_filter = "All"
        character_filter = None
        character_list = data['Character'].unique().tolist()
        
    character_list.sort()


    if character_filter != None:
        char_filter = data['Character'] == character_filter
        character_data = data[char_filter]

        attributes = ['Strength', 'Speed', 'Intelligence', 'Durability', 'Combat', 'Power']

        if creator_filter != None and creator_filter != "All":
            char_filter2 = data['Creator'] == creator_filter
            character_data2 = data[char_filter2]
        else:
            character_data2 = None

        result = character_data.isin(character_data2)

        char_result = character_data[result]
        char_result = char_result.dropna()
        char_result = char_result.drop_duplicates()
        
        char_result = pd.DataFrame(char_result.values, columns=char_result.columns)
        char_result = char_result[attributes]

        character_graph = None

        if not char_result.empty:
            strength = char_result['Strength'].loc[0]
            speed = char_result['Speed'].loc[0]
            intelligence = char_result['Intelligence'].loc[0]
            durability = char_result['Durability'].loc[0]
            combat = char_result['Combat'].loc[0]
            power = char_result['Power'].loc[0]

            attribute_values = [strength, speed, intelligence, durability, combat, power]
            character_fig = px.bar(x=attributes, y=attribute_values)
            character_fig.update_yaxes(range=[0, 100])
            character_graph = json.dumps(character_fig, cls=plotly.utils.PlotlyJSONEncoder)

    else: 
        character_data = None
        character_graph = None




    if creator_filter == None or creator_filter == "All":
        filtered_data = data
    else:
        filtered_data = data[data['Creator'].str.contains(creator_filter)]


    alignment_colors_dict = {"Good": "#60b160", "Bad": "#ce6d6d", "Unknown": "#808080", "Neutral": "#f0b13c"}

    maxed_filt = data['Overall'] == 100
    maxed_group = data[maxed_filt]
    maxed_group_totals = maxed_group['Creator'].value_counts()
    maxed_group_dict = maxed_group_totals.to_dict()

    maxed_fig = px.bar(y = maxed_group_dict.values(), x=maxed_group_dict.keys())
    maxed_graph = json.dumps(maxed_fig, cls=plotly.utils.PlotlyJSONEncoder)

    top_90_filt = data['Overall'] >= 95 
    top_90_group = data[top_90_filt]
    top_90_filt = top_90_group['Overall'] != 100 
    top_90_group = top_90_group[top_90_filt]
    top_90_group_totals = top_90_group['Creator'].value_counts()
    top_90_group_dict = top_90_group_totals.to_dict()

    top_90_fig = px.bar(y = top_90_group_dict.values(), x=top_90_group_dict.keys())
    top_90_graph = json.dumps(top_90_fig, cls=plotly.utils.PlotlyJSONEncoder)



    scatter_fig = px.scatter(data_frame=data, x='Strength', y='Intelligence', color='Creator')
    scatter_graph = json.dumps(scatter_fig, cls=plotly.utils.PlotlyJSONEncoder)




    overall_data = filtered_data.sort_values(by=["Overall", "Character"], ascending=[False, True]).head(20)
    overall_fig = px.bar(overall_data, y = "Overall", x="Character", color='Alignment', color_discrete_map=alignment_colors_dict)
    overall_fig.update_layout(yaxis_range=[0,100], legend=dict(title='Alignment'))
    overall_graph = json.dumps(overall_fig, cls=plotly.utils.PlotlyJSONEncoder)

    strength_data = filtered_data.sort_values(by=["Strength", "Character"], ascending=[False, True]).head(15)
    strength_fig = px.bar(strength_data, y = "Character", x="Strength", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    strength_fig.update_layout(xaxis_range=[0,100], legend=dict(title='Alignment'))
    strength_graph = json.dumps(strength_fig, cls=plotly.utils.PlotlyJSONEncoder)

    speed_data = filtered_data.sort_values(by=["Speed","Character"], ascending=[False, True]).head(15)
    speed_fig = px.bar(speed_data, y = "Character", x="Speed", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    speed_fig.update_layout(xaxis_range=[0,100])
    speed_graph = json.dumps(speed_fig, cls=plotly.utils.PlotlyJSONEncoder)

    intelligence_data = filtered_data.sort_values(by=["Intelligence","Character"], ascending=[False, True]).head(15)
    intelligence_fig = px.bar(intelligence_data, y = "Character", x="Intelligence", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    intelligence_fig.update_layout(xaxis_range=[0,100])
    intelligence_graph = json.dumps(intelligence_fig, cls=plotly.utils.PlotlyJSONEncoder)

    durable_data = filtered_data.sort_values(by=["Durability","Character"], ascending=[False, True]).head(15)
    durable_fig = px.bar(durable_data, y = "Character", x="Durability", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    durable_fig.update_layout(xaxis_range=[0,100])
    durable_graph = json.dumps(durable_fig, cls=plotly.utils.PlotlyJSONEncoder)

    combat_data = filtered_data.sort_values(by=["Combat","Character"], ascending=[False, True]).head(15)
    combat_fig = px.bar(combat_data, y = "Character", x="Combat", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    combat_fig.update_layout(xaxis_range=[0,100])
    combat_graph = json.dumps(combat_fig, cls=plotly.utils.PlotlyJSONEncoder)

    power_data = filtered_data.sort_values(by=["Power","Character"], ascending=[False, True]).head(15)
    power_fig = px.bar(power_data, y = "Character", x="Power", orientation='h', color='Alignment', color_discrete_map=alignment_colors_dict)
    power_fig.update_layout(xaxis_range=[0,100])
    power_graph = json.dumps(power_fig, cls=plotly.utils.PlotlyJSONEncoder)

    print(data.shape)




    return render_template('dashboard_old.html', title="Dashboard", speed_graph=speed_graph, strength_graph = strength_graph, intelligence_graph=intelligence_graph, creator=creator_filter, durable_graph=durable_graph, combat_graph=combat_graph, power_graph=power_graph, creators_list=creators_list, alignments_list=alignments_list, character_list=character_list, character=character_filter, character_graph=character_graph, character_data=character_data, overall_graph=overall_graph, html_table = html_data.to_html(classes='html_dashboard', border=1), maxed_group_dict=maxed_group_dict, maxed_graph=maxed_graph, top_90_graph=top_90_graph, scatter_graph=scatter_graph)
