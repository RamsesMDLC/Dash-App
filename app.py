# Run this app with `python app.py` and
# visit http://127.0.0.1:8050/ in your web browser.


#Dash: This is the core class to create a Dash web app.
#html: This module provides functions to create HTML components....
#...(like divs, headings, paragraphs, etc.).
#dcc: This stands for Dash Core Components. It is used to...
#...create interactive components like graphs, sliders, dropdowns, etc.
#plotly.express: This is a high-level interface to create plots...
#... using Plotly.
from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

#Instance of the Dash class is created and assigned to the...
#...variable "app". This object will be used to define the web...
#...application.
app = Dash()

# assume you have a "long-form" data frame
# see https://plotly.com/python/px-arguments/ for more options
df = pd.DataFrame({
    "Fruit": ["Apples", "Oranges", "Bananas", "Apples", "Oranges", "Bananas"],
    "Amount": [4, 1, 2, 2, 4, 5],
    "City": ["SF", "SF", "SF", "Panama", "Panama", "Panama"]
})

fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")

#app.layout: This defines the structure of the web page that will..
#...be displayed.
#html.Div(children=[...]): A Div is a container for other HTML..
#...elements. The children argument contains the components to...
#...be included inside the Div.
    #html.H1: This is an HTML <h1> header tag. It’s used here to...
    #... display the title "Hello Dash".
    #html.Div: Another container for text. This displays a short..
    #... description about Dash.
    #dcc.Graph: This component will display the Plotly graph. The...
    #...figure=fig argument sets the figure to the bar chart...
    #...created earlier. The id is a unique identifier for...
    #...this component.

app.layout = html.Div(children=[
    html.H1(children='Graph'),

    html.Div(children='''
        Fruits and Countries.
    '''),

    dcc.Graph(
        id='example-graph',
        figure=fig
    )
])

#This line checks if the script is being run directly...
#...(not imported as a module).

#app.run(debug=True): This starts the Dash application. The...
#...debug=True argument means that the app will automatically...
#... reload if you make changes to the code. It also shows...
# ... helpful error messages if something goes wrong.
if __name__ == '__main__':
    app.run(debug=True)
