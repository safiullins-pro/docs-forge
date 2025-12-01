
import plotly.graph_objects as go

# Data
platforms = ["Upwork", "Fiverr", "Freelancer.com", "Guru", "PeoplePerHour"]
commission_rate = [7.5, 15, 10, 6.95, 15]
setup_ease = [3, 2, 2, 2, 2]
income_potential = [65, 18, 12, 7, 5]

# Create grouped bar chart
fig = go.Figure()

# Add bars for each metric using brand colors
fig.add_trace(go.Bar(
    name='Commission %',
    x=platforms,
    y=commission_rate,
    marker_color='#1FB8CD'
))

fig.add_trace(go.Bar(
    name='Setup (1-5)',
    x=platforms,
    y=setup_ease,
    marker_color='#DB4545'
))

fig.add_trace(go.Bar(
    name='Income %',
    x=platforms,
    y=income_potential,
    marker_color='#2E8B57'
))

# Update layout
fig.update_layout(
    title='Top 5 Freelance Platforms',
    xaxis_title='Platform',
    yaxis_title='Value',
    barmode='group',
    legend=dict(
        orientation='h',
        yanchor='bottom',
        y=1.05,
        xanchor='center',
        x=0.5
    )
)

# Update traces
fig.update_traces(cliponaxis=False)

# Save as PNG and SVG
fig.write_image('chart.png')
fig.write_image('chart.svg', format='svg')
