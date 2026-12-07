"""
VantageFlow — Chart Builder Module
Light-theme Plotly charts styled with violet, lavender, purple, white, pink, and magenta.
"""
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

CHART_THEME = {
    'paper_bgcolor': '#faf5ff',
    'plot_bgcolor': '#ffffff',
    'font_color': '#2e1065',
    'grid_color': '#e9d5ff',
    'axis_color': '#4c1d95',
    'tick_color': '#5b21b6',
    'hover_bg': '#fdf2f8',
    'hover_border': '#7c3aed',
    'colors': [
        '#7c3aed',  # violet
        '#d946ef',  # magenta
        '#ec4899',  # pink
        '#5b21b6',  # purple
        '#a855f7',  # light purple
        '#db2777',  # deep pink
        '#8b5cf6',  # bright violet
        '#c026d3',  # deep magenta
        '#f472b6',  # soft pink
        '#9333ea',  # rich purple
    ],
}


def _layout_defaults():
    cfg = CHART_THEME
    return dict(
        font=dict(family="'IBM Plex Mono', Courier, monospace", size=11, color=cfg['font_color']),
        paper_bgcolor=cfg['paper_bgcolor'],
        plot_bgcolor=cfg['plot_bgcolor'],
        margin=dict(l=45, r=15, t=45, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    font=dict(size=10, color=cfg['font_color'])),
        hoverlabel=dict(bgcolor=cfg['hover_bg'], font_size=11,
                        font_family="'IBM Plex Mono', monospace",
                        bordercolor=cfg['hover_border']),
    )


def _colors():
    return CHART_THEME['colors']


def _apply_layout(fig, title=""):
    cfg = CHART_THEME
    fig.update_layout(
        **_layout_defaults(),
        title=dict(text=title, font=dict(size=13, color=cfg['font_color'],
                                         family="'VT323', monospace")),
    )
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor=cfg['grid_color'],
                     linecolor=cfg['axis_color'], linewidth=1,
                     tickfont=dict(size=10, color=cfg['tick_color']))
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor=cfg['grid_color'],
                     linecolor=cfg['axis_color'], linewidth=1,
                     tickfont=dict(size=10, color=cfg['tick_color']))
    return fig


def _pie_layout(fig, title=""):
    cfg = CHART_THEME
    fig.update_layout(
        **_layout_defaults(),
        title=dict(text=title, font=dict(size=13, color=cfg['font_color'],
                                         family="'VT323', monospace")),
    )
    return fig


def bar_chart(df, x, y, title="", color=None):
    fig = px.bar(df, x=x, y=y, color=color, color_discrete_sequence=_colors(),
                 title=title, barmode='group')
    return _apply_layout(fig, title)


def line_chart(df, x, y, title="", color=None):
    fig = px.line(df, x=x, y=y, color=color, color_discrete_sequence=_colors(),
                  title=title, markers=True)
    fig.update_traces(line=dict(width=2.5))
    return _apply_layout(fig, title)


def area_chart(df, x, y, title="", color=None):
    fig = px.area(df, x=x, y=y, color=color, color_discrete_sequence=_colors(), title=title)
    fig.update_traces(line=dict(width=2))
    return _apply_layout(fig, title)


def pie_chart(df, names, values, title=""):
    fig = px.pie(df, names=names, values=values, color_discrete_sequence=_colors(), title=title)
    fig.update_traces(textposition='inside', textinfo='percent+label',
                      textfont=dict(size=11, color='#ffffff'),
                      hoverinfo='label+percent+value')
    return _pie_layout(fig, title)


def donut_chart(df, names, values, title=""):
    fig = px.pie(df, names=names, values=values, hole=0.45,
                 color_discrete_sequence=_colors(), title=title)
    fig.update_traces(textposition='inside', textinfo='percent+label',
                      textfont=dict(size=11, color='#ffffff'))
    return _pie_layout(fig, title)


def scatter_plot(df, x, y, title="", color=None):
    fig = px.scatter(df, x=x, y=y, color=color, color_discrete_sequence=_colors(),
                     title=title, opacity=0.75)
    return _apply_layout(fig, title)


def stacked_bar(df, x, y, color, title=""):
    fig = px.bar(df, x=x, y=y, color=color, color_discrete_sequence=_colors(),
                 title=title, barmode='stack')
    return _apply_layout(fig, title)


def histogram(df, x, title="", nbins=30):
    fig = px.histogram(df, x=x, nbins=nbins, color_discrete_sequence=[_colors()[0]], title=title)
    fig.update_traces(marker_line_color=CHART_THEME['axis_color'], marker_line_width=0.5)
    return _apply_layout(fig, title)


def heatmap(corr_matrix, title="Correlation Heatmap"):
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values, x=corr_matrix.columns, y=corr_matrix.index,
        colorscale=[[0.0, '#4c1d95'], [0.5, '#ffffff'], [1.0, '#d946ef']],
        zmin=-1, zmax=1,
        text=np.round(corr_matrix.values, 2), texttemplate='%{text}',
        textfont=dict(size=10, color=CHART_THEME['font_color']),
    ))
    return _apply_layout(fig, title)


CHART_REGISTRY = {
    'Bar Chart': bar_chart, 'Line Chart': line_chart, 'Area Chart': area_chart,
    'Pie Chart': pie_chart, 'Donut Chart': donut_chart, 'Scatter Plot': scatter_plot,
    'Stacked Bar Chart': stacked_bar, 'Histogram': histogram, 'Heatmap': heatmap,
}
