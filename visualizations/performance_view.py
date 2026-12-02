
import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ==========================================
# ALGORITHM CONFIGURATION
# ==========================================

COLORS = {
    "Brute Force": "#802F45",
    "Nearest Neighbor": "#946C43",
    "Held-Karp": "#397B69",
    "Branch & Bound": "#625B9B"
}

APPROACHES = {
    "Brute Force": "Exhaustive Search",
    "Nearest Neighbor": "Greedy",
    "Held-Karp": "Dynamic Programming",
    "Branch & Bound": "Search and Pruning"
}

EFFORT_TYPES = {
    "Brute Force": "Complete routes evaluated",
    "Nearest Neighbor": "Candidate city checks",
    "Held-Karp": "Implementation-specific DP effort",
    "Branch & Bound": "Implementation-specific search effort"
}


# ==========================================
# PREMIUM PERFORMANCE CHART
# ==========================================

def create_performance_chart(
    names,
    values,
    title,
    y_title,
    suffix,
    decimals=0
):

    colors = [
        COLORS.get(name, "#802F45")
        for name in names
    ]

    labels = [
        f"{value:.{decimals}f}{suffix}"
        for value in values
    ]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=names,
        y=values,
        marker=dict(
            color=colors,
            line=dict(
                color=colors,
                width=2
            )
        ),
        text=labels,
        textposition="outside",
        textfont=dict(
            color="#30272B",
            size=15
        ),
        cliponaxis=False,
        hovertemplate=(
            "%{x}<br>"
            "%{text}"
            "<extra></extra>"
        )
    ))

    maximum = max(values, default=0)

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
            color="#30272B",
            size=13
        ),
        height=420,
        showlegend=False,
        margin=dict(
            l=60,
            r=30,
            t=75,
            b=75
        ),
        xaxis=dict(
            tickfont=dict(
                color="#30272B",
                size=12
            ),
            showgrid=False
        ),
        yaxis=dict(
            title=y_title,
            gridcolor="#E9E2DC",
            range=[
                0,
                maximum * 1.25 if maximum > 0 else 1
            ]
        ),
        bargap=0.4
    )

    # V4 chart polish
    fig.update_layout(paper_bgcolor="#FFFFFF", plot_bgcolor="#FCFAF7", font_family="Arial, sans-serif", title_font_color="#802F45", title_font_size=22)
    fig.update_xaxes(gridcolor="#E5DDD6", zeroline=False)
    fig.update_yaxes(gridcolor="#E5DDD6", zeroline=False)
    return fig

# ==========================================
# PERFORMANCE ANALYSIS
# ==========================================

def show_performance_analysis(results):

    st.subheader("▥ Performance Analyzer")

    st.caption(
        "Comparative analysis of algorithmic "
        "efficiency, solution quality and "
        "computational performance."
    )

    if not results:

        st.info(
            "Run All Algorithms in the comparison "
            "section to generate performance data."
        )

        return

    names = list(results.keys())

    # ======================================
    # FIND VERIFIED OPTIMAL DISTANCE
    # ======================================

    optimal_distances = [
        result["distance"]
        for result in results.values()
        if result.get("optimal", False)
    ]

    optimal_distance = (
        min(optimal_distances)
        if optimal_distances
        else None
    )

    fastest = min(
        results,
        key=lambda name:
            results[name]["execution_time"]
    )

    fastest_time = (
        results[fastest]["execution_time"]
    )

    brute_time = (
        results["Brute Force"]["execution_time"]
        if "Brute Force" in results
        else None
    )

    speedup = (
        brute_time / fastest_time
        if brute_time is not None
        and fastest_time > 0
        else None
    )

    # ======================================
    # PERFORMANCE DATA
    # ======================================

    rows = []

    for name, result in results.items():

        distance = result["distance"]

        execution_time = (
            result["execution_time"] * 1000
        )

        if (
            optimal_distance is not None
            and optimal_distance > 0
        ):

            gap = (
                (distance - optimal_distance)
                / optimal_distance
            ) * 100

        elif optimal_distance == 0 and distance == 0:

            gap = 0.0

        else:

            gap = None

        rows.append({
            "Algorithm": name,
            "Approach": APPROACHES.get(name, ""),
            "Route Distance": distance,
            "Execution Time (ms)": execution_time,
            "Search Effort": result.get(
                "explored_states", None
            ),
            "Optimality Gap (%)": gap,
            "Optimality Guaranteed": (
                "Yes"
                if result.get("optimal", False)
                else "No"
            )
        })

    performance_df = pd.DataFrame(rows)

    greedy_gap = None

    for row in rows:

        if row["Algorithm"] == "Nearest Neighbor":

            greedy_gap = row["Optimality Gap (%)"]

    # ======================================
    # KEY PERFORMANCE INDICATORS
    # ======================================

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Fastest Algorithm",
        fastest
    )

    m2.metric(
        "Optimal Distance",
        f"{optimal_distance:.0f} units"
        if optimal_distance is not None
        else "Not verified"
    )

    m3.metric(
        "Speedup vs Brute Force",
        f"{speedup:.2f}×"
        if speedup is not None
        else "N/A"
    )

    m4.metric(
        "Greedy Optimality Gap",
        f"{greedy_gap:.2f}%"
        if greedy_gap is not None
        else "N/A"
    )

    st.divider()

    # ======================================
    # EXECUTION TIME AND DISTANCE CHARTS
    # ======================================

    c1, c2 = st.columns(2)

    with c1:

        time_fig = create_performance_chart(
            names=names,
            values=performance_df[
                "Execution Time (ms)"
            ].tolist(),
            title="Execution Time Comparison",
            y_title="Execution Time (ms)",
            suffix=" ms",
            decimals=4
        )

        st.plotly_chart(
            time_fig,
            use_container_width=True,
            theme=None,
            key="performance_time_chart"
        )

        st.caption(
            "Lower execution time indicates "
            "faster performance for this run."
        )

    with c2:

        distance_fig = create_performance_chart(
            names=names,
            values=performance_df[
                "Route Distance"
            ].tolist(),
            title="Route Distance Comparison",
            y_title="Distance (units)",
            suffix=" units"
        )

        st.plotly_chart(
            distance_fig,
            use_container_width=True,
            theme=None,
            key="performance_distance_chart"
        )

        st.caption(
            "Lower route distance indicates "
            "a better solution."
        )

    st.divider()

    # ======================================
    # OPTIMALITY GAP ANALYSIS
    # ======================================

    st.markdown("### 🎯 Optimality Gap Analysis")

    st.write(
        "The optimality gap measures how far "
        "an algorithm's solution is from "
        "the verified optimal solution."
    )

    st.latex(
        r"\text{Optimality Gap}="
        r"\frac{D_{\text{algorithm}}"
        r"-D_{\text{optimal}}}"
        r"{D_{\text{optimal}}}"
        r"\times100"
    )

    if optimal_distance is not None:

        gap_df = performance_df.dropna(
            subset=["Optimality Gap (%)"]
        )

        if not gap_df.empty:

            gap_fig = create_performance_chart(
                names=gap_df["Algorithm"].tolist(),
                values=gap_df[
                    "Optimality Gap (%)"
                ].tolist(),
                title="Optimality Gap Comparison",
                y_title="Optimality Gap (%)",
                suffix="%",
                decimals=2
            )

            st.plotly_chart(
                gap_fig,
                use_container_width=True,
                theme=None,
                key="performance_gap_chart"
            )

        else:

            st.info(
                "Percentage gap is undefined "
                "for a zero optimal distance."
            )

    else:

        st.warning(
            "No verified optimal solution is "
            "available. Optimality gaps cannot "
            "be calculated reliably."
        )

    st.divider()

    # ======================================
    # SEARCH EFFORT ANALYSIS
    # ======================================

    st.markdown("### 🔍 Search Effort Analysis")

    st.caption(
        "Each algorithm performs a different "
        "type of computational search."
    )

    effort_rows = []

    for name, result in results.items():

        effort_rows.append({
            "Algorithm": name,
            "Recorded Effort": result.get(
                "explored_states", None
            ),
            "Measurement Type": EFFORT_TYPES.get(
                name, "Algorithm-specific effort"
            )
        })

    effort_df = pd.DataFrame(effort_rows)

    st.dataframe(
        effort_df,
        hide_index=True,
        use_container_width=True
    )

    st.info(
        "Search effort values represent different "
        "operations across algorithms. They should "
        "not be treated as directly equivalent "
        "units of computational work."
    )

    st.divider()

    # ======================================
    # THEORETICAL COMPLEXITY ANALYSIS
    # ======================================

    st.markdown("### 🧠 Algorithm Complexity Analysis")

    complexity_data = [
        {
            "Algorithm": "Brute Force",
            "Approach": "Exhaustive Search",
            "Time Complexity": "O(n!)",
            "Auxiliary Space": "O(n)",
            "Optimal": "Guaranteed"
        },
        {
            "Algorithm": "Nearest Neighbor",
            "Approach": "Greedy",
            "Time Complexity": "O(n²)",
            "Auxiliary Space": "O(n)",
            "Optimal": "Not Guaranteed"
        },
        {
            "Algorithm": "Held-Karp",
            "Approach": "Dynamic Programming",
            "Time Complexity": "O(n² × 2ⁿ)",
            "Auxiliary Space": "O(n × 2ⁿ)",
            "Optimal": "Guaranteed"
        },
        {
            "Algorithm": "Branch & Bound",
            "Approach": "Search and Pruning",
            "Time Complexity": "O(n!) worst case",
            "Auxiliary Space": "Implementation dependent",
            "Optimal": "Guaranteed"
        }
    ]

    complexity_df = pd.DataFrame(
        complexity_data
    )

    st.dataframe(
        complexity_df,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Standard theoretical complexities for "
        "common implementations. Auxiliary space "
        "excludes the shared O(n²) distance matrix. "
        "Actual complexity depends on implementation."
    )


    # ======================================
    # AUTOMATIC PERFORMANCE INSIGHTS
    # ======================================

    st.markdown("### ◇ Automatic Performance Insights")

    st.success(
        f"{fastest} recorded the lowest execution "
        f"time of {fastest_time * 1000:.4f} ms."
    )

    shortest = min(
        result["distance"]
        for result in results.values()
    )

    shortest_algorithms = [
        name
        for name, result in results.items()
        if result["distance"] == shortest
    ]

    st.info(
        f"The shortest distance found was "
        f"{shortest:.0f} units, achieved by "
        + ", ".join(shortest_algorithms)
        + "."
    )

    if greedy_gap is not None:

        if abs(greedy_gap) < 1e-9:

            st.success(
                "Nearest Neighbor matched the "
                "verified optimal distance for "
                "this city configuration. "
                "However, optimality is not "
                "guaranteed for every configuration."
            )

        elif greedy_gap > 0:

            st.warning(
                f"Nearest Neighbor produced a route "
                f"{greedy_gap:.2f}% longer than "
                "the verified optimal route."
            )

        else:

            st.error(
                "The heuristic found a shorter "
                "distance than the reported optimal "
                "solution. Check algorithm correctness."
            )

    if speedup is not None:

        st.info(
            f"{fastest} recorded a "
            f"{speedup:.2f}× speedup compared "
            "with Brute Force in this run."
        )

    st.caption(
        "These observations describe the current "
        "city configuration and measured execution. "
        "They are not universal performance guarantees."
    )

    st.divider()

    # ======================================
    # COMPLETE PERFORMANCE SUMMARY
    # ======================================

    st.markdown("### ▤ Complete Performance Summary")

    styled_summary = (
        performance_df.style
        .format({
            "Route Distance": "{:.0f}",
            "Execution Time (ms)": "{:.4f}",
            "Optimality Gap (%)": "{:.2f}%"
        }, na_rep="N/A")
        .set_properties(**{
            "background-color": "#FFFFFF",
            "color": "#30272B"
        })
    )

    st.dataframe(
        styled_summary,
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        label="⬇ Download Performance Report (CSV)",
        data=performance_df.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="tsp_performance_report.csv",
        mime="text/csv",
        use_container_width=True,
        key="download_performance_report"
    )
