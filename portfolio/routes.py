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

call_to_action_list = ["Discover what I can do", "Collaborate with me", "Let's start a project", "Explore my portfolio", "Find out how I can help", "Let's create something great", "See my work in action", "Let's work together"]

email_subject_line_list = ['Request for Data Science/ Data Analysis Information']

email_body_list = ["Hi Zachary,%0D%0A%0D%0A I hope this email finds you well. I came across your portfolio website and was impressed by your experience and expertise in data science. I am interested in learning more about your services and would appreciate it if you could share with me more information on the projects you've worked on, your rates, and availability.%0D%0A%0D%0A Thank you for your time and I look forward to hearing back from you soon."]

subscriber_list = ['subscriber@example.com']

def set_subscribed(sub=False):
    session['subscribed'] = sub
    print(sub)
    return sub

@app.context_processor
def random_txt_subscribe():
    mailing_list_txt = random.choice(mailing_list_txt_list)
    email_subject_line = random.choice(email_subject_line_list)
    email_body = random.choice(email_body_list)
    subscribed = session.get('subscribed', False)
    return dict(mailing_list_txt = mailing_list_txt, email_subject_line=email_subject_line, email_body=email_body, reviews_list=reviews_list, subscribed=subscribed)





def redirect_url(default='home'):
    return request.args.get('next') or \
           request.referrer or \
           url_for(default)

def add_subscriber(name, email):
    msg = Message(
        subject = 'New Subscriber: '+name,
        recipients= ["zasturman@gmail.com", "zacharysturman@zsdynamics.com"],
        body = "name: "+name+"\n email: "+email
    )
    mail.send(msg)
    set_subscribed()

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
            html = """<h5>Hello, """+name+""". Thank you for reaching out</h5><br><br> <p><em>Here's what you said: </em></p> <br> <p>"""+ input_message +"""  <button><a href={{ url_for('subscribe_from_email') }}>Click Me!</a></button>"""
            )
        else:
            msg = Message(
            subject = 'Thanks for reaching out!',
            recipients= [email],
            html = """<h5>Hello, """+name+""". Thank you for reaching out</h5><br><br> <button><a href="zsdynamics.com/subscribe_from_email">Click here to subscribe</a></button>"""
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
    if email is None or email == '':
        flash('Please enter a valid email', 'danger')
        return redirect(redirect_url())
    msg = Message(
        subject = 'Welcome '+name+"!",
        recipients= [email],
        html = """<h5>Hello, """+name+""". Thank you for subscribing</h5><br> <p>Would you like to see the coolest stuff ZSDynamics has made?</p><br> <a href="youtube.com">Yes, of course</a>"""
    )
    add_subscriber(name, email)
    mail.send(msg)
    set_subscribed(True)
    flash(f'Check your email for your welcome basket', 'success')

    return redirect(redirect_url())

@app.route('/already_subscribed', methods=['POST'])
def already_subscribed():
    set_subscribed(True)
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


@app.route("/sliding_scale_project_page")
def sliding_scale_project_page():
    return render_template('sliding_scale_project.html', title="Examining Tip Redistributing")

@app.route("/subscribe_from_email", methods=['GET','POST'])
def subscribe_from_email():
    flash(f'You have successfully subscribed to ZSDynamics', 'success')
    return render_template('thanks_for_subscribing.html', title="Thank For Subscribing!")


@app.route("/battle_fictional_character", methods=['GET', 'POST'])
def battle_fictional_character():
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
    
    return render_template('battle_fictional_character.html', title="Fictional Character Battle", graphJSON=graphJSON, row0=row0, row1=row1, winner=winner, char_img1=char_img1, char_img0=char_img0, level_list=level_list, level_filter=level_filter, creator_list=creator_list, creator_filter=creator_filter, html_table=html_data.to_html(classes='html_dashboard', border=1), not_enough_data=not_enough_data)





@app.route("/periodic_table", methods=['GET', 'POST'])
def periodic_table():
    df = pd.read_csv("portfolio/dash_application/data/periodic_table.csv")
    df['Element Type'].fillna("Unknown", inplace=True)
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace(' ', '_')
    column_list = df.columns.to_list()
    df['year_of_discovery'] = df['year_of_discovery'].fillna(0).astype(int)
    df['year_of_discovery'] = df['year_of_discovery'].replace(0, "unknown")


    element_type_list = df['element_type'].unique()
    phase_list = df['phase'].unique()
 
    unique_item_lists = {}
    for col in column_list:
        unique_items = df[col].unique()
        unique_item_lists[col] = unique_items


    dropdown_list = ['period', 'phase', 'element_type']
    not_displayed = ['display_row', 'display_column']
    in_square = ['atomic_weight', 'atomic_number','element','symbol']
    more_info_list = ['most_stable_crystal', 'isotopes', 'discoverer', 'year_of_discovery', 'electron_configuration']
    range_list = ['electronegativity', 'melting_point_(k)', 'boiling_point_(k)', 'specific_heat_capacity']
    not_sure_yet_list = ['ionic_radius', 'atomic_radius', 'density', 'group', 'first_ionization_potential']

    min_values = {}
    max_values = {}
    step_value ={}
    for col in range_list:
        #for each column I want to find the min and max values
        min_values[col] = df[col].astype(float).min()
        max_values[col] = df[col].astype(float).max()
        step_value[col] = df[col].value_counts()


    elements = df.to_dict('records')
    return render_template("periodic_table.html", elements=elements, unique_item_lists=unique_item_lists, column_list=column_list, dropdown_list=dropdown_list, not_displayed=not_displayed, in_square=in_square, more_info_list=more_info_list, min_values=min_values, max_values=max_values, range_list=range_list, step_value=step_value, element_type_list=element_type_list, phase_list=phase_list)


@app.route('/update_selected_element', methods=['POST'])
def update_selected_element():
    df = pd.read_csv("portfolio/dash_application/data/periodic_table.csv")
    df['Element Type'].fillna("Unknown", inplace=True)
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace(' ', '_')

    element_name = request.json['elementName']
    filter_data = df['element'] == element_name
    selected_element = df[filter_data].to_dict()
    return selected_element
