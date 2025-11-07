import dash
import numpy as np
import plotly.graph_objs as go
from dash import dcc, html
from dash.dependencies import Input, Output
import webbrowser
from threading import Timer
import os

# Initialize the Dash app
app = dash.Dash(__name__)

# Define the functional response models
def type_I(N, a):
    return a * N

def type_II(N, a, h):
    return (a * N) / (1 + a * h * N)

def type_III(N, a, h):
    return (a * N**2) / (1 + a * h * N**2)

# Define the layout of the app
app.layout = html.Div([
    html.H1("Predator Functional Responses"),
    
    # Create sliders for the parameters a (attack rate) and h (handling time)
    html.Div([
        html.Label("Attack Rate (a):"),
        dcc.Slider(
            id='a-slider',
            min=0,
            max=1,
            step=0.01,
            value=0.1,
            marks={i/10: str(i/10) for i in range(0, 11)}
        ),
    ]),
    
    html.Div([
        html.Label("Handling Time (h):"),
        dcc.Slider(
            id='h-slider',
            min=0,
            max=0.2,
            step=0.01,
            value=0.05,
            marks={i/100: str(i/100) for i in range(0, 21)}
        ),
    ]),

    # Create a graph to display the functional responses
    dcc.Graph(id='functional-response-plot')
])

# Callback to update the plot based on slider values
@app.callback(
    Output('functional-response-plot', 'figure'),
    Input('a-slider', 'value'),
    Input('h-slider', 'value')
)
def update_plot(a, h):
    # Generate the prey density range
    N = np.linspace(0, 100, 200)
    
    # Calculate the functional responses for the given values of a and h
    f1 = type_I(N, a)
    f2 = type_II(N, a, h)
    f3 = type_III(N, a, h)

    # Create the Plotly figure
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=N, y=f1, mode='lines', name='Type I'))
    fig.add_trace(go.Scatter(x=N, y=f2, mode='lines', name='Type II'))
    fig.add_trace(go.Scatter(x=N, y=f3, mode='lines', name='Type III'))

    # Update the layout with titles and labels
    fig.update_layout(
        title="Predator Functional Responses",
        xaxis_title="Prey Density (N)",
        yaxis_title="Feeding Rate",
        legend_title="Functional Response Types"
    )

    return fig

if __name__ == '__main__':
    def open_browser():
        webbrowser.open_new("http://127.0.0.1:8050/")

    # Only open in the main process
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        Timer(1, open_browser).start()

    app.run(debug=True)
