# V4 monochrome

import streamlit as st

from visualizations.route_plot import create_route_plot


ALGORITHM_COLORS = {
    "Brute Force": "#802F45",
    "Nearest Neighbor": "#946C43",
    "Held-Karp": "#397B69",
    "Branch & Bound": "#625B9B"
}


ALGORITHM_APPROACHES = {
    "Brute Force": "Exhaustive Search",
    "Nearest Neighbor": "Greedy Approach",
    "Held-Karp": "Dynamic Programming",
    "Branch & Bound": "Search and Pruning"
}


def show_algorithm_comparison(
    cities,
    distance_matrix,
    algorithms
):

    st.subheader("ϟ Side-by-Side Algorithm Comparison")

    st.caption(
        "Compare all four algorithms using "
        "the same cities and distance matrix."
    )

    n = len(cities)

    # Identify the current city configuration
    city_key = (
        cities.shape,
        cities.tobytes(),
        distance_matrix.tobytes()
    )

    # Clear old results when cities change
    if st.session_state.get(
        "comparison_city_key"
    ) != city_key:

        st.session_state.comparison_results = {}
        st.session_state.comparison_skipped = {}
        st.session_state.comparison_city_key = city_key

    # Algorithm execution limits
    limits = {
        "Brute Force": 10,
        "Nearest Neighbor": 15,
        "Held-Karp": 15,
        "Branch & Bound": 10
    }

    # ======================================
    # RUN ALL ALGORITHMS
    # ======================================

    if st.button(
        "▶ Run All Algorithms",
        key="run_all_algorithms",
        use_container_width=True
    ):

        results = {}
        skipped = {}

        progress = st.progress(0)

        status = st.empty()

        for index, (name, solver) in enumerate(
            algorithms.items()
        ):

            if n > limits.get(name, 15):

                skipped[name] = (
                    f"Limited to {limits[name]} "
                    "cities in comparison mode."
                )

            else:

                status.info(
                    f"Executing {name}..."
                )

                try:

                    results[name] = solver(
                        distance_matrix.copy()
                    )

                except Exception as error:

                    skipped[name] = str(error)

            progress.progress(
                (index + 1) / len(algorithms)
            )

        st.session_state.comparison_results = results
        st.session_state.comparison_skipped = skipped

        progress.empty()
        status.empty()

    results = st.session_state.get(
        "comparison_results", {}
    )

    skipped = st.session_state.get(
        "comparison_skipped", {}
    )

    if not results and not skipped:

        st.info(
            "Click Run All Algorithms to "
            "generate the comparison."
        )

        return

    # ======================================
    # COMPARISON GRAPHS
    # ======================================

    st.divider()

    names = list(algorithms.keys())

    for row_start in range(0, len(names), 2):

        columns = st.columns(2)

        for column, name in zip(
            columns,
            names[row_start:row_start + 2]
        ):

            color = ALGORITHM_COLORS.get(
                name, "#802F45"
            )

            with column:

                with st.container(border=True):

                    st.markdown(
                        f'<h3 style="color:{color}">'
                        f'{name}</h3>',
                        unsafe_allow_html=True
                    )

                    st.caption(
                        ALGORITHM_APPROACHES.get(
                            name, ""
                        )
                    )

                    if name not in results:

                        st.warning(
                            skipped.get(
                                name,
                                "No result available."
                            )
                        )

                        continue

                    result = results[name]

                    fig = create_route_plot(
                        cities=cities,
                        distance_matrix=distance_matrix,
                        result=result,
                        route_color=color,
                        title=name,
                        animate=False,
                        height=440
                    )

                    fig.update_layout(
                        showlegend=False,
                        margin=dict(
                            l=35,
                            r=25,
                            t=50,
                            b=45
                        )
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                        theme=None,
                        key=f"comparison_plot_{name}"
                    )

                    # Performance metrics
                    m1, m2 = st.columns(2)

                    m1.metric(
                        "Route Distance",
                        f"{result['distance']:.0f} units"
                    )

                    m2.metric(
                        "Execution Time",
                        f"{result['execution_time'] * 1000:.4f} ms"
                    )

                    # Optimality status
                    if result.get("optimal", False):

                        st.success(
                            "Optimal Solution"
                        )

                    else:

                        st.info(
                            "Heuristic Solution — "
                            "Optimality Not Guaranteed"
                        )

                    # Visiting sequence
                    sequence = " → ".join(
                        str(city + 1)
                        for city in result["route"]
                    )

                    st.caption(
                        f"Route: {sequence}"
                    )

    # ======================================
    # EXECUTION SUMMARY
    # ======================================

    st.divider()

    if len(results) == len(algorithms):

        st.success(
            "All four algorithms executed "
            "successfully on identical city data."
        )

    else:

        st.warning(
            f"{len(results)} of "
            f"{len(algorithms)} algorithms completed."
        )

    if results:

        fastest = min(
            results,
            key=lambda name:
                results[name]["execution_time"]
        )

        shortest = min(
            result["distance"]
            for result in results.values()
        )

        best_algorithms = [
            name
            for name, result in results.items()
            if result["distance"] == shortest
        ]

        c1, c2 = st.columns(2)

        c1.metric(
            "Fastest Algorithm",
            fastest
        )

        c2.metric(
            "Shortest Distance Found",
            f"{shortest:.0f} units"
        )

        st.caption(
            "Algorithms achieving the shortest "
            "distance: "
            + ", ".join(best_algorithms)
        )
