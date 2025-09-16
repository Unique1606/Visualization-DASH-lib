
import pandas as pd
from dash import Dash, html, dcc, Input, Output, State
import plotly.graph_objs as go
import plotly.express as px
import base64
import io

# Initialize the Dash app
app = Dash(__name__)

# Global dataframe (will update after upload)
df = pd.DataFrame()

# Define the layout of the app
app.layout = html.Div(
    style={'fontFamily': 'Arial, sans-serif', 'padding': '20px', 'backgroundColor': 'skyblue'},
    children=[
        # Marquee Tag for your name at the top
        html.Div(
            children=[
                html.Marquee(
                    children=[
                        "Welcome to the Visualization Dashboard - Created by RAVINDRA!"
                    ],
                    style={'fontSize': '30px', 'color': 'black', 'fontWeight': 'bold', 'backgroundColor': 'orange'}
                )
            ],
            style={'textAlign': 'center', 'marginBottom': '20px'}
        ),
        # Heading for the page
        html.H1(
            'Visualization from CSV Data',
            style={
                'color': 'brown',
                'textAlign': 'center',
                'fontSize': '36px',
                'textTransform': 'uppercase',
                'fontWeight': 'bold',
                'fontFamily': 'Verdana, sans-serif'
            }
        ),
        html.P(
            'Choose Your Visualization! Select the Graph Type and the Columns for plotting from the dropdowns below and watch the magic happen!.',
            style={
                'color': '#2c3e50',
                'fontSize': '18px',
                'fontFamily': 'Georgia, serif',
                'textAlign': 'center',
                'lineHeight': '1.6'
            }
        ),
        # Upload Button
        html.Div(
            style={'marginTop': '20px', 'marginBottom': '20px', 'padding': '20px', 'backgroundColor': '#F5F5DC', 'borderRadius': '20px'},
            children=[
                html.Label("Upload CSV/XLSX File:", style={'fontSize': '18px', 'fontWeight': 'bold'}),
                dcc.Upload(
                    id='upload-data',
                    children=html.Div(['Drag and Drop or ', html.A('Select File')]),
                    style={
                        'width': '100%',
                        'height': '60px',
                        'lineHeight': '60px',
                        'borderWidth': '2px',
                        'borderStyle': 'dashed',
                        'borderRadius': '10px',
                        'textAlign': 'center',
                        'backgroundColor': '#ffffff',
                        'cursor': 'pointer'
                    },
                    multiple=False
                ),
                html.Div(id='upload-status', style={'marginTop': '10px', 'fontWeight': 'bold', 'color': 'green'})
            ]
        ),
        # Dropdown for chart type
        html.Div(
            style={'marginTop': '50px', 'padding': '50px', 'backgroundColor': '#F5F5DC', 'borderRadius': '20px'},
            children=[
                html.Label('SELECT THE CHART THAT WILL GET DISPLAYED:', style={'fontSize': '20px', 'fontWeight': 'bold'}),
                dcc.Dropdown(
                    id='chart-dropdown',
                    options=[
                        {'label': 'Line Chart', 'value': 'line'},
                        {'label': 'Bar Chart', 'value': 'bar'},
                        {'label': 'Scatter Plot', 'value': 'scatter'},
                        {'label': 'Box Plot', 'value': 'boxplot'},
                        {'label': 'Histogram', 'value': 'histogram'},
                        {'label': 'Heatmap', 'value': 'heatmap'},
                        {'label': 'Pie Chart', 'value': 'piechart'}
                    ],
                    placeholder='Select chart here',
                    style={'fontSize': '18px', 'color': '#2c3e50'}
                )
            ]
        ),
        # Dropdowns for X and Y columns
        html.Div(
            style={'marginTop': '20px', 'padding': '10px', 'backgroundColor': '#F5F5DC', 'borderRadius': '20px'},
            children=[
                html.Label('Select X-axis:', style={'fontSize': '18px', 'fontWeight': 'bold'}),
                dcc.Dropdown(id='x-column-dropdown', placeholder='Select X-axis column', style={'fontSize': '18px', 'color': '#2c3e50'}),
                html.Label('Select Y-axis:', style={'fontSize': '18px', 'fontWeight': 'bold'}),
                dcc.Dropdown(id='y-column-dropdown', placeholder='Select Y-axis column', style={'fontSize': '18px', 'color': '#2c3e50'})
            ]
        ),
        # Graph component to display the selected chart
        html.Div(
            style={'marginTop': '20px', 'padding': '10px', 'border': '1px solid #d1d1d1', 'borderRadius': '20px'},
            children=[dcc.Graph(id='chart-graph')]
        )
    ]
)

# Parse uploaded file
def parse_contents(contents, filename):
    content_type, content_string = contents.split(',')
    decoded = base64.b64decode(content_string)
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(io.StringIO(decoded.decode('utf-8')))
        elif filename.endswith('.xlsx'):
            df = pd.read_excel(io.BytesIO(decoded))
        else:
            return None
    except Exception as e:
        print(e)
        return None
    return df

# Update dropdown options after upload
@app.callback(
    [Output('x-column-dropdown', 'options'),
     Output('y-column-dropdown', 'options'),
     Output('upload-status', 'children')],
    [Input('upload-data', 'contents')],
    [State('upload-data', 'filename')]
)
def update_dropdowns(contents, filename):
    global df
    if contents is not None:
        df = parse_contents(contents, filename)
        if df is not None:
            options = [{'label': col, 'value': col} for col in df.columns]
            return options, options, f"✅ File '{filename}' uploaded successfully!"
        else:
            return [], [], "❌ Error: Could not read file."
    return [], [], ""

# Callback to update the graph based on dropdown selection
@app.callback(
    Output('chart-graph', 'figure'),
    [Input('chart-dropdown', 'value'),
     Input('x-column-dropdown', 'value'),
     Input('y-column-dropdown', 'value')]
)
def update_graph(chart_type, x_column, y_column):
    global df
    if df.empty or not x_column or not y_column:
        return go.Figure()  # Empty figure if no columns are selected

    if chart_type == 'line':
        figure = go.Figure(data=[go.Scatter(x=df[x_column], y=df[y_column], mode='lines', name='Line Chart')])
        figure.update_layout(title='Line Chart', xaxis_title=x_column, yaxis_title=y_column)
    elif chart_type == 'bar':
        figure = go.Figure(data=[go.Bar(x=df[x_column], y=df[y_column], name='Bar Chart')])
        figure.update_layout(title='Bar Chart', xaxis_title=x_column, yaxis_title=y_column)
    elif chart_type == 'scatter':
        figure = go.Figure(data=[go.Scatter(x=df[x_column], y=df[y_column], mode='markers', name='Scatter Plot')])
        figure.update_layout(title='Scatter Plot', xaxis_title=x_column, yaxis_title=y_column)
    elif chart_type == 'boxplot':
        figure = go.Figure(data=[go.Box(x=df[x_column], y=df[y_column], name='Box Plot')])
        figure.update_layout(title="Box Plot", xaxis_title=x_column, yaxis_title=y_column)
    elif chart_type == 'histogram':
        figure = go.Figure(data=[go.Histogram(x=df[x_column], name='Histogram')])
        figure.update_layout(title="Histogram", xaxis_title=x_column)
    elif chart_type == 'heatmap':
        heatmap_data = df.corr()
        figure = px.imshow(heatmap_data, text_auto=True)
        figure.update_layout(title="Heatmap")
    elif chart_type == 'piechart':
        pie_data = df[x_column].value_counts().reset_index()
        pie_data.columns = [x_column, 'count']
        figure = px.pie(pie_data, names=x_column, values='count')
        figure.update_layout(title="Pie Chart")
    else:
        figure = go.Figure()

    return figure

# Run the app
app.run_server(port=8052, debug=True, use_reloader=False)
