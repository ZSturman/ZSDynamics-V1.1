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





@app.route("/front_end_old")
def front_end_old():
    return render_template('front_end_old.html', title="Front-end Developer")

@app.route("/services")
def services():
    return render_template('services.html', title="Services Page")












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




