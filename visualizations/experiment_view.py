
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

from datetime import datetime
from utils.distance import calculate_distance_matrix


# ==========================================
# ALGORITHM CONFIGURATION
# ==========================================

COLORS = {
    "Brute Force": "#802F45",
    "Nearest Neighbor": "#946C43",
    "Held-Karp": "#397B69",
    "Branch & Bound": "#625B9B"
}

LIMITS = {
    "Brute Force": 10,
    "Nearest Neighbor": 15,
    "Held-Karp": 15,
    "Branch & Bound": 10
}


# ==========================================
# SCALABILITY GRAPH
# ==========================================

def create_scalability_chart(summary, log_scale):

    fig = go.Figure()

    for name, color in COLORS.items():

        data = summary[
            summary["Algorithm"] == name
        ].sort_values("Cities")

        if data.empty:
            continue

        x = data["Cities"].tolist()
        y = data["Average Time (ms)"].tolist()

        # Neon glow
        for width, opacity in [(12, 0.0), (7, 0.04)]:

            fig.add_trace(go.Scatter(
                x=x,
                y=y,
                mode="lines",
                line=dict(
                    color=color,
                    width=width
                ),
                opacity=opacity,
                showlegend=False,
                hoverinfo="skip"
            ))

        # Main performance line
        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="lines+markers",
            name=name,
            line=dict(
                color=color,
                width=3
            ),
            marker=dict(
                size=10,
                color=color,
                line=dict(
                    color="#FFFFFF",
                    width=1
                )
            ),
            hovertemplate=(
                "Cities: %{x}<br>"
                "Average Time: %{y:.4f} ms"
                "<extra>%{fullData.name}</extra>"
            )
        ))

    fig.update_layout(
        title=dict(
            text="Execution Time vs Number of Cities",
            font=dict(
                size=23,
                color="#802F45"
            )
        ),
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FCFAF7",
        font=dict(
            color="#30272B",
            size=14
        ),
        height=550,
        xaxis=dict(
            title="Number of Cities",
            dtick=1,
            gridcolor="#E9E2DC"
        ),
        yaxis=dict(
            title="Average Execution Time (ms)",
            type="log" if log_scale else "linear",
            gridcolor="#E9E2DC"
        ),
        legend=dict(
            orientation="h",
            y=-0.22,
            x=0.5,
            xanchor="center"
        ),
        margin=dict(
            l=70,
            r=30,
            t=80,
            b=110
        ),
        hovermode="closest"
    )

    # V4 chart polish
    fig.update_layout(paper_bgcolor="#FFFFFF", plot_bgcolor="#FCFAF7", font_family="Arial, sans-serif", title_font_color="#802F45", title_font_size=22)
    fig.update_xaxes(gridcolor="#E5DDD6", zeroline=False)
    fig.update_yaxes(gridcolor="#E5DDD6", zeroline=False)
    return fig

# ==========================================
# EXPERIMENT LAB
# ==========================================

def show_experiment_lab(algorithms):

    st.subheader("◈ TSP Experiment Lab")

    st.caption(
        "Empirical Analysis & Algorithm "
        "Scalability Testing"
    )

    st.write(
        "Investigate how algorithm execution "
        "time changes as the number of cities "
        "increases."
    )

    # ======================================
    # EXPERIMENT CONFIGURATION
    # ======================================

    # V4 experiment panel
    with st.container(border=True):
        st.markdown("### ⚙︎ Experiment Configuration")

        c1, c2 = st.columns(2)

        with c1:

            city_sizes = st.multiselect(
                "Select Input Sizes",
                options=[4, 5, 6, 7, 8, 9, 10,
                         11, 12, 13, 14, 15],
                default=[4, 6, 8, 10],
                format_func=lambda n: f"{n} Cities",
                key="experiment_city_sizes"
            )

        with c2:

            trials = st.selectbox(
                "Trials per Input Size",
                options=[1, 3, 5],
                index=1,
                key="experiment_trials"
            )

        selected_algorithms = st.multiselect(
            "Select Algorithms",
            options=list(algorithms.keys()),
            default=list(algorithms.keys()),
            key="experiment_algorithms"
        )

        seed = 42

        # ======================================
        # SMART EXECUTION LIMITS
        # ======================================


        total_runs = sum(
            trials
            for n in city_sizes
            for name in selected_algorithms
            if n <= LIMITS.get(name, 15)
        )

        st.info(
            f"Planned algorithm executions: "
            f"{total_runs}"
        )

        # ======================================
        # RUN EXPERIMENT
        # ======================================

    if st.button(
        "▶ Run Scalability Experiment",
        use_container_width=True,
        key="run_scalability_experiment"
    ):

        if not city_sizes:

            st.warning(
                "Select at least one input size."
            )

            return

        if not selected_algorithms:

            st.warning(
                "Select at least one algorithm."
            )

            return

        if total_runs == 0:

            st.warning(
                "No selected algorithm supports "
                "the selected input sizes."
            )

            return

        records = []
        completed = 0

        progress = st.progress(0)
        status = st.empty()

        rng = np.random.default_rng(int(seed))

        for n in sorted(city_sizes):

            for trial in range(1, trials + 1):

                # Generate one shared city configuration
                cities = rng.integers(
                    5,
                    96,
                    size=(n, 2)
                )

                distance_matrix = (
                    calculate_distance_matrix(cities)
                )

                for name in selected_algorithms:

                    if n > LIMITS.get(name, 15):

                        records.append({
                            "Cities": n,
                            "Trial": trial,
                            "Algorithm": name,
                            "Execution Time (ms)": None,
                            "Route Distance": None,
                            "Search Effort": None,
                            "Status": "Skipped: City limit"
                        })

                        continue

                    status.info(
                        f"Running {name} | "
                        f"{n} Cities | "
                        f"Trial {trial}/{trials}"
                    )

                    try:

                        result = algorithms[name](
                            distance_matrix.copy()
                        )

                        records.append({
                            "Cities": n,
                            "Trial": trial,
                            "Algorithm": name,
                            "Execution Time (ms)":
                                result["execution_time"]
                                * 1000,
                            "Route Distance":
                                result["distance"],
                            "Search Effort":
                                result.get(
                                    "explored_states",
                                    None
                                ),
                            "Status": "Completed"
                        })

                    except Exception as error:

                        records.append({
                            "Cities": n,
                            "Trial": trial,
                            "Algorithm": name,
                            "Execution Time (ms)": None,
                            "Route Distance": None,
                            "Search Effort": None,
                            "Status": f"Error: {error}"
                        })

                    completed += 1

                    progress.progress(
                        completed / total_runs
                    )

        progress.empty()
        status.empty()

        experiment_df = pd.DataFrame(records)

        st.session_state.experiment_results = (
            experiment_df
        )

        st.session_state.experiment_config = {
            "City Sizes": sorted(city_sizes),
            "Trials": trials,
            "Algorithms": selected_algorithms.copy(),
            "Seed": int(seed),
            "Date": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        st.success(
            "Experiment execution finished."
        )

    # ======================================
    # LOAD EXPERIMENT RESULTS
    # ======================================

    if "experiment_results" not in st.session_state:

        st.info(
            "Configure and run an experiment "
            "to generate scalability results."
        )

        return

    results = st.session_state.experiment_results

    config = st.session_state.experiment_config

    successful = results[
        results["Status"] == "Completed"
    ].copy()

    skipped = results[
        results["Status"].str.startswith("Skipped")
    ]

    failed = results[
        results["Status"].str.startswith("Error")
    ]

    st.divider()

    # ======================================
    # EXPERIMENT SUMMARY
    # ======================================

    st.markdown("### ▥ Experiment Summary")

    st.caption(
        f"Last experiment: {config['Date']} | "
        f"Trials per size: {config['Trials']}"
    )

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Input Sizes Tested",
        successful["Cities"].nunique()
    )

    m2.metric(
        "Successful Runs",
        len(successful)
    )

    m3.metric(
        "Skipped Runs",
        len(skipped)
    )

    m4.metric(
        "Failed Runs",
        len(failed)
    )

    if successful.empty:

        st.error(
            "No successful executions were recorded."
        )

        st.dataframe(
            results,
            hide_index=True,
            use_container_width=True
        )

        return

    # ======================================
    # AVERAGE EXECUTION TIME
    # ======================================

    summary = successful.groupby(
        ["Cities", "Algorithm"],
        as_index=False
    ).agg(**{
        "Average Time (ms)": (
            "Execution Time (ms)", "mean"
        ),
        "Minimum Time (ms)": (
            "Execution Time (ms)", "min"
        ),
        "Maximum Time (ms)": (
            "Execution Time (ms)", "max"
        ),
        "Successful Trials": (
            "Execution Time (ms)", "count"
        )
    })

    st.divider()

    # ======================================
    # SCALABILITY ANALYSIS
    # ======================================

    st.markdown("### ↗ Scalability Analysis")

    log_scale = st.toggle(
        "Use Logarithmic Scale",
        value=True,
        key="experiment_log_scale"
    )

    chart = create_scalability_chart(
        summary,
        log_scale
    )

    st.plotly_chart(
        chart,
        use_container_width=True,
        theme=None,
        key="experiment_scalability_chart"
    )

    st.caption(
        "Each point represents the average "
        "execution time across successful trials "
        "for that algorithm and input size. "
        "Skipped executions are not plotted."
    )

    if log_scale:

        st.caption(
            "Logarithmic scale helps visualize "
            "algorithms with very different "
            "execution times."
        )

    st.divider()

    # ======================================
    # AVERAGE PERFORMANCE TABLE
    # ======================================

    st.markdown("### ▤ Average Performance Results")

    styled_summary = summary.style.format({
        "Average Time (ms)": "{:.4f}",
        "Minimum Time (ms)": "{:.4f}",
        "Maximum Time (ms)": "{:.4f}"
    }).set_properties(**{
        "background-color": "#FFFFFF",
        "color": "#30272B"
    })

    st.dataframe(
        styled_summary,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # AUTOMATIC SCALABILITY INSIGHTS
    # ======================================

    st.markdown("### ◇ Scalability Insights")

    for name in config["Algorithms"]:

        data = summary[
            summary["Algorithm"] == name
        ].sort_values("Cities")

        if len(data) < 2:

            continue

        first = data.iloc[0]
        last = data.iloc[-1]

        first_time = first["Average Time (ms)"]
        last_time = last["Average Time (ms)"]

        if first_time > 0:

            growth = last_time / first_time

            st.markdown(f"**{name}**")

            st.write(
                f"From {int(first['Cities'])} to "
                f"{int(last['Cities'])} cities, "
                f"the average execution time "
                f"changed from {first_time:.4f} ms "
                f"to {last_time:.4f} ms "
                f"({growth:.2f}× the initial time)."
            )

    st.caption(
        "Measured runtime growth depends on "
        "city configurations, implementation "
        "and system conditions. These results "
        "illustrate empirical performance rather "
        "than prove theoretical complexity."
    )

    st.divider()

        # ======================================
    # CSV EXPORT
    # ======================================

    st.markdown("### ↓ Export Experiment Results")

    st.download_button(
        "Download Experiment Report (CSV)",
        data=summary.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="tsp_scalability_report.csv",
        mime="text/csv",
        use_container_width=True,
        key="download_experiment_summary"
    )
