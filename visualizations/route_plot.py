
import numpy as np
import plotly.graph_objects as go


def create_route_plot(
    cities,
    distance_matrix,
    result=None,
    route_color="#802F45",
    title="Interactive City Network",
    animate=True,
    height=650
):

    fig = go.Figure()

    # =====================================
    # ROUTE CONNECTIONS
    # =====================================

    if result is not None:

        route = result["route"]

        route_x = cities[route, 0]
        route_y = cities[route, 1]

        # Neon glow layers
        for width, opacity in [
            (18, 0.0),
            (12, 0.0),
            (7, 0.04)
        ]:

            fig.add_trace(go.Scatter(
                x=route_x,
                y=route_y,
                mode="lines",
                line=dict(
                    color=route_color,
                    width=width
                ),
                opacity=opacity,
                hoverinfo="skip",
                showlegend=False
            ))

        # Main route line
        fig.add_trace(go.Scatter(
            x=route_x,
            y=route_y,
            mode="lines",
            line=dict(
                color=route_color,
                width=3
            ),
            name="Selected Route",
            hoverinfo="skip"
        ))

        # Distance labels
        for i in range(len(route) - 1):

            a = route[i]
            b = route[i + 1]

            mid_x = (
                cities[a, 0] + cities[b, 0]
            ) / 2

            mid_y = (
                cities[a, 1] + cities[b, 1]
            ) / 2

            distance = int(
                distance_matrix[a, b]
            )

            fig.add_annotation(
                x=mid_x,
                y=mid_y,
                text=str(distance),
                showarrow=False,
                font=dict(
                    size=13,
                    color="#802F45"
                ),
                bgcolor="#FFFFFF",
                bordercolor=route_color,
                borderwidth=1,
                borderpad=6,
                opacity=1
            )

    # =====================================
    # GLOWING CITY NODES
    # =====================================

    for size, opacity in [
        (36, 0.05),
        (28, 0.10),
        (22, 0.18)
    ]:

        fig.add_trace(go.Scatter(
            x=cities[:, 0],
            y=cities[:, 1],
            mode="markers",
            marker=dict(
                size=size,
                color="#802F45",
                opacity=opacity
            ),
            hoverinfo="skip",
            showlegend=False
        ))

    # City labels and coordinates
    fig.add_trace(go.Scatter(
        x=cities[:, 0],
        y=cities[:, 1],
        mode="markers+text",
        marker=dict(
            size=15,
            color="#802F45",
            line=dict(
                width=2,
                color="#FFFFFF"
            )
        ),
        text=[
            f"City {i+1}"
            for i in range(len(cities))
        ],
        textposition="top center",
        textfont=dict(
            size=14,
            color="#30272B"
        ),
        customdata=np.arange(
            1, len(cities) + 1
        ),
        hovertemplate=(
            "<b>City %{customdata}</b><br>"
            "X Coordinate: %{x:.0f}<br>"
            "Y Coordinate: %{y:.0f}"
            "<extra></extra>"
        ),
        name="Cities"
    ))

    # Starting city
    fig.add_trace(go.Scatter(
        x=[cities[0, 0]],
        y=[cities[0, 1]],
        mode="markers",
        marker=dict(
            size=19,
            color="#397B69",
            line=dict(
                color="#FFFFFF",
                width=2
            )
        ),
        name="Starting City",
        hovertemplate=(
            "Starting City: City 1"
            "<extra></extra>"
        )
    ))

    # =====================================
    # ROUTE ANIMATION
    # =====================================

    if result is not None and animate:

        route = result["route"]

        traveler_index = len(fig.data)

        fig.add_trace(go.Scatter(
            x=[cities[route[0], 0]],
            y=[cities[route[0], 1]],
            mode="markers",
            marker=dict(
                size=13,
                color="#B77924",
                symbol="diamond",
                line=dict(
                    color="#FFFFFF",
                    width=2
                )
            ),
            name="Traveling Salesman",
            hoverinfo="skip"
        ))

        frames = []

        for i in range(len(route) - 1):

            start = cities[route[i]]
            end = cities[route[i + 1]]

            for step in range(15):

                progress = step / 15

                position = (
                    start
                    + (end - start) * progress
                )

                frames.append(go.Frame(
                    name=str(len(frames)),
                    data=[go.Scatter(
                        x=[position[0]],
                        y=[position[1]]
                    )],
                    traces=[traveler_index]
                ))

        # Return to starting city
        frames.append(go.Frame(
            name=str(len(frames)),
            data=[go.Scatter(
                x=[cities[route[-1], 0]],
                y=[cities[route[-1], 1]]
            )],
            traces=[traveler_index]
        ))

        fig.frames = frames

        fig.update_layout(
            updatemenus=[dict(
    type="buttons",
    direction="right",
    showactive=False,
    active=-1,
                x=0.5,
                y=-0.27,
                xanchor="center",
                yanchor="top",
                bgcolor="#FFFFFF",
                bordercolor="#802F45",
                borderwidth=1,
                font=dict(
                    color="#30272B",
                    size=14
                ),
                buttons=[
                    dict(
                        label="▶ Play",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(
                                    duration=65,
                                    redraw=False
                                ),
                                transition=dict(
                                    duration=0
                                ),
                                fromcurrent=True,
                                mode="immediate"
                            )
                        ]
                    ),
                    dict(
                        label="⏸ Pause",
                        method="animate",
                        args=[
                            [None],
                            dict(
                                frame=dict(
                                    duration=0,
                                    redraw=False
                                ),
                                transition=dict(
                                    duration=0
                                ),
                                mode="immediate"
                            )
                        ]
                    ),
                    dict(
                        label="↻ Replay",
                        method="animate",
                        args=[
                            [
                                frame.name
                                for frame in frames
                            ],
                            dict(
                                frame=dict(
                                    duration=65,
                                    redraw=False
                                ),
                                transition=dict(
                                    duration=0
                                ),
                                fromcurrent=False,
                                mode="immediate"
                            )
                        ]
                    )
                ]
            )]
        )

    # =====================================
    # GRAPH STYLING
    # =====================================

    fig.update_layout(
        title=dict(
            text=title,
            font=dict(
                size=21,
                color="#802F45"
            )
        ),
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FCFAF7",
        font=dict(
            color="#30272B"
        ),
        height=height,

        xaxis=dict(
            range=[0, 105],
            title="X Coordinate",
            gridcolor="#DDD3CD",
            zeroline=False,
            constrain="domain",
            tickfont=dict(
                color="#51464A",
                size=13
            )
        ),

        yaxis=dict(
            range=[0, 105],
            title="Y Coordinate",
            gridcolor="#DDD3CD",
            zeroline=False,
            scaleanchor="x",
            scaleratio=1,
            constrain="domain",
            tickfont=dict(
                color="#51464A",
                size=13
            )
        ),

        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.15,
            yanchor="top",
            font=dict(
                size=14,
                color="#30272B"
            ),
            bgcolor="#FFFFFF",
            bordercolor="#DDD3CD",
            borderwidth=1
        ),

        margin=dict(
            l=40,
            r=40,
            t=65,
            b=170 if result and animate else 110
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_color="#30272B",
            bordercolor="#802F45"
        )
    )

    # V4 chart polish
    fig.update_layout(paper_bgcolor="#FFFFFF", plot_bgcolor="#FCFAF7", font_family="Arial, sans-serif", title_font_color="#802F45", title_font_size=22)
    fig.update_xaxes(gridcolor="#E5DDD6", zeroline=False)
    fig.update_yaxes(gridcolor="#E5DDD6", zeroline=False)
    # Preserve coordinates, aspect ratio, traces and animation frames.
    fig.update_annotations(font_size=14, font_color="#652438", bgcolor="#FFFFFF", bordercolor="#C7A477", borderwidth=1, borderpad=5, opacity=1)
    return fig
