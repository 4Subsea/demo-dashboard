from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

df = pd.read_csv('sample_data.csv', index_col=0, parse_dates=True)

app = Dash()

app.layout = [
    html.H1(children='My First Dash App', style={'textAlign':'center', 'fontFamily':'Trebuchet MS, sans-serif'}),
    dcc.Graph(id='graph-content', figure=px.line(df, y=['s1', 's2'], color_discrete_sequence=['#012b5d', '#faa634']))
]

if __name__ == '__main__':
    app.run(debug=True, port = 5050)
