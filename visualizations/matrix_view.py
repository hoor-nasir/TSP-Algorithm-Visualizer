
import streamlit as st
import pandas as pd


# ==========================================
# CITY COORDINATES TABLE
# ==========================================

def show_city_coordinates(cities):

    coordinates_df = pd.DataFrame({
        "City": [
            f"City {i + 1}"
            for i in range(len(cities))
        ],
        "X Coordinate": cities[:, 0],
        "Y Coordinate": cities[:, 1]
    })

    st.dataframe(
        coordinates_df,
        hide_index=True,
        use_container_width=True
    )


# ==========================================
# ADVANCED DISTANCE MATRIX
# ==========================================


def show_distance_matrix(
    distance_matrix,
    result=None
):

    n = len(distance_matrix)

    selected_edges = set()

    if result is not None:

        route = result["route"]

        for a, b in zip(route, route[1:]):

            selected_edges.add((a, b))
            selected_edges.add((b, a))

    # ======================================
    # PREMIUM MATRIX STYLING
    # ======================================

    html = """
    <style>

    .tsp-matrix-container {
        width: 100%;
        overflow-x: auto;
        padding: 10px 0;
    }

    .tsp-matrix {
        width: 100%;
        border-collapse: separate !important;
        border-spacing: 4px !important;
        border: none !important;
        font-family: Arial, sans-serif;
        table-layout: auto;
    }

    .tsp-matrix th {
        background: #FFFFFF !important;
        color: #802F45 !important;
        border: none !important;
        border-radius: 7px;
        padding: 15px 10px !important;
        text-align: center !important;
        font-size: 15px;
        font-weight: 600;
        white-space: nowrap;
    }

    .tsp-matrix td {
        background: #FFFFFF !important;
        color: #30272B !important;
        border: 1px solid #DDD3CD !important;
        border-radius: 7px;
        padding: 13px 10px !important;
        text-align: center !important;
        font-size: 17px;
        font-weight: 600;
        min-width: 48px;
        transition: 0.2s ease;
    }

    .tsp-matrix td.selected {
        background: #F2DFE5 !important;
        color: #802F45 !important;
        border: 1px solid #802F45 !important;
        box-shadow:
            0 0 10px rgba(128,47,69,0.15),
            inset 0 0 8px rgba(128,47,69,0.08);
    }

    .tsp-matrix td.diagonal {
        background: #F7F4EF !important;
        color: #796C70 !important;
        border: 1px solid #DDD3CD !important;
    }

    .tsp-matrix td:hover {
        border-color: #802F45 !important;
        box-shadow:
            0 0 14px rgba(128,47,69,0.15);
    }

    .tsp-matrix th.empty-cell {
        background: transparent !important;
        border: none !important;
    }

    .tsp-matrix-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 25px;
        margin-top: 18px;
        padding: 10px;
        font-size: 14px;
        color: #51464A;
    }

    .tsp-legend-item {
        display: flex;
        align-items: center;
        gap: 9px;
    }

    .tsp-legend-box {
        width: 16px;
        height: 16px;
        border-radius: 4px;
        display: inline-block;
    }

    </style>

    <div class="tsp-matrix-container">
    <table class="tsp-matrix">
    <thead>
    <tr>
    <th class="empty-cell"></th>
    """

    # Column headings
    for j in range(n):

        html += f"<th>City {j + 1}</th>"

    html += "</tr></thead><tbody>"

    # Matrix rows
    for i in range(n):

        html += f"<tr><th>City {i + 1}</th>"

        for j in range(n):

            value = int(round(distance_matrix[i, j]))

            if i == j:

                cell_class = "diagonal"

            elif (i, j) in selected_edges:

                cell_class = "selected"

            else:

                cell_class = "normal"

            html += (
                f'<td class="{cell_class}" '
                f'title="City {i+1} to City {j+1}: '
                f'{value} units">'
                f'{value}</td>'
            )

        html += "</tr>"

    html += "</tbody></table></div>"

    # ======================================
    # MATRIX LEGEND
    # ======================================

    html += """
    <div class="tsp-matrix-legend">

        <div class="tsp-legend-item">
            <span class="tsp-legend-box"
                style="
                    background:#F2DFE5;
                    border:1px solid #802F45;
                    box-shadow:0 2px 5px rgba(128,47,69,0.12);
                ">
            </span>
            Selected Route Connection
        </div>

        <div class="tsp-legend-item">
            <span class="tsp-legend-box"
                style="
                    background:#FFFFFF;
                    border:1px solid #DDD3CD;
                ">
            </span>
            Other Possible Connection
        </div>

        <div class="tsp-legend-item">
            <span class="tsp-legend-box"
                style="
                    background:#F7F4EF;
                    border:1px solid #796C70;
                ">
            </span>
            Same City — Zero Distance
        </div>

    </div>
    """

    # Direct HTML rendering
    st.html(html)

    if result is not None:

        st.caption(
            "Selected connections are highlighted "
            "in both directions because the "
            "distance matrix is symmetric."
        )

    else:

        st.info(
            "Run an algorithm to highlight "
            "the selected route connections."
        )


# ==========================================
# SELECTED ROUTE BREAKDOWN
# ==========================================

def show_route_breakdown(
    result,
    distance_matrix
):

    if result is None:

        st.info(
            "Run an algorithm to view "
            "the route breakdown."
        )

        return

    route = result["route"]

    rows = []
    cumulative_distance = 0

    for i in range(len(route) - 1):

        a = route[i]
        b = route[i + 1]

        distance = int(
            distance_matrix[a, b]
        )

        cumulative_distance += distance

        rows.append({
            "Step": i + 1,
            "From": f"City {a + 1}",
            "To": f"City {b + 1}",
            "Distance": distance,
            "Cumulative Distance":
                cumulative_distance
        })

    route_df = pd.DataFrame(rows)

    # Highlight distance columns
    styled_route = route_df.style.set_properties(
        subset=[
            "Distance",
            "Cumulative Distance"
        ],
        **{
            "color": "#802F45",
            "background-color": "#FFFFFF",
            "font-weight": "bold"
        }
    )

    st.dataframe(
        styled_route,
        hide_index=True,
        use_container_width=True
    )

    # City visiting sequence
    st.markdown("#### City Visiting Sequence")

    route_sequence = " → ".join(
        f"City {city + 1}"
        for city in route
    )

    st.info(route_sequence)

    # Route metrics
    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Cities Visited",
        len(set(route))
    )

    c2.metric(
        "Total Connections",
        len(route) - 1
    )

    c3.metric(
        "Total Route Distance",
        f"{cumulative_distance} units"
    )

    # Mathematical verification
    distance_values = [
        str(row["Distance"])
        for row in rows
    ]

    calculation = " + ".join(
        distance_values
    )

    st.markdown("#### Distance Calculation")

    st.latex(
        calculation
        + " = "
        + str(cumulative_distance)
        + r"\ \text{units}"
    )

    # Verify route distance
    if cumulative_distance == result["distance"]:

        st.success(
            "Verified: The sum of individual "
            "connections matches the algorithm's "
            "total route distance."
        )

    else:

        st.error(
            "Distance verification failed. "
            "The route distance does not match "
            "the algorithm output."
        )
