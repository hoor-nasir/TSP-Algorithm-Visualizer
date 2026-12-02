
import streamlit as st
import numpy as np
import streamlit.components.v1 as components

from utils.distance import calculate_distance_matrix

from algorithms.brute_force import brute_force
from algorithms.nearest_neighbor import nearest_neighbor
from algorithms.held_karp import held_karp
from algorithms.branch_bound import branch_bound
from visualizations.route_plot import create_route_plot
from visualizations.matrix_view import (
    show_city_coordinates,
    show_distance_matrix,
    show_route_breakdown
)

from visualizations.comparison_view import show_algorithm_comparison
from visualizations.performance_view import show_performance_analysis
from visualizations.experiment_view import show_experiment_lab

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TSP Algorithm Visualizer",
    page_icon="◎",
    layout="wide"
)


# ==========================================
# DASHBOARD THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F4EF;
    color: #30272B;
}

[data-testid="stSidebar"] {
    background-color: #EFE8DF;
    border-right: 1px solid #DDD3CD;
}



h1 {
    color: #802F45 !important;
    text-shadow: 0 0 18px rgba(128,47,69,0.15);
}

h2, h3 {
    color: #802F45 !important;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DDD3CD;
    border-radius: 14px;
    padding: 16px;
    box-shadow: 0 0 14px rgba(128,47,69,0.08);
}

[data-testid="stMetricValue"] {
    color: #802F45;
    font-size: 25px;
}

[data-testid="stMetricLabel"] {
    color: #51464A;
}

.stButton > button {
    background-color: #FFFFFF;
    color: #802F45;
    border: 1px solid #802F45;
    border-radius: 10px;
    transition: 0.2s;
}

.stButton > button:hover {
    color: #FFFFFF;
    border-color: #802F45;
    box-shadow: 0 0 18px rgba(128,47,69,0.15);
}

[data-baseweb="tab-list"] { gap: 8px; flex-wrap: wrap; }
[data-baseweb="tab"] { background: #FFFFFF; border-radius: 9px; padding: 12px 18px; color: #51464A; }
[data-baseweb="tab"][aria-selected="true"] { color: #802F45; background: #F2DFE5; }
[data-baseweb="tab-highlight"] { background-color: #802F45; }

/* ==========================================
   PREMIUM NAVIGATION TABS
   ========================================== */

[data-testid="stTabs"] [role="tablist"] {
    gap: 12px;
    background: transparent;
    border-bottom: none !important;
    padding: 12px 0 20px 0;
    flex-wrap: wrap;
}

[data-testid="stTabs"] [role="tab"] {
    background: #FFFFFF;
    border: 1px solid #DDD3CD;
    border-radius: 12px;
    padding: 14px 24px;
    height: auto;
    min-height: 52px;
    color: #51464A !important;
    font-size: 16px;
    font-weight: 600;
    transition: all 0.25s ease;
}

[data-testid="stTabs"] [role="tab"]:hover {
    background: #F8EDF0;
    border-color: #802F45;
    color: #802F45 !important;
    box-shadow: 0 0 15px rgba(128,47,69,0.15);
}

[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: linear-gradient(
        135deg,
        #F2DFE5,
        #F8EDF0
    );
    border: 1px solid #802F45;
    color: #802F45 !important;
    box-shadow: 0 0 18px rgba(128,47,69,0.15);
}

[data-testid="stTabs"] [role="tab"] p {
    font-size: 16px;
    font-weight: 600;
    color: inherit !important;
}

[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none !important;
}

[data-testid="stTabs"] [data-baseweb="tab-border"] {
    display: none !important;
}

[data-testid="stTabs"] [role="tabpanel"] {
    padding-top: 16px;
}




/* Ivory & Burgundy refinements */
[data-testid="stMainBlockContainer"] h1 {
    color: #802F45 !important;
    font-size: clamp(32px, 4vw, 48px) !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
    line-height: 1.2 !important;
    text-shadow: 0 0 18px rgba(128,47,69,0.18) !important;
}
[data-testid="stMainBlockContainer"] h3 { font-weight: 600; }
.tsp-subtitle { color: #946C43; font-size: 26px; font-weight: 600; margin-bottom: 16px; }

[data-testid="stMetric"] { box-shadow: 0 3px 12px rgba(48,39,43,0.06); }
.stButton > button:hover, [data-testid="stDownloadButton"] button:hover {
    background: #F2DFE5; color: #802F45 !important;
    box-shadow: 0 3px 10px rgba(128,47,69,0.12);
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    box-shadow: 0 3px 10px rgba(128,47,69,0.10);
}
[data-testid="stTabs"] [role="tab"]:hover { box-shadow: 0 2px 8px rgba(128,47,69,0.10); }
[data-testid="stExpander"] { background: #FFFFFF; border-radius: 10px; }


/* Ivory & Burgundy refinements */
[data-testid="stMainBlockContainer"] h1 {
    color: #802F45 !important;
    font-size: clamp(32px, 4vw, 48px) !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
    line-height: 1.2 !important;
    text-shadow: 0 0 18px rgba(128,47,69,0.18) !important;
}
[data-testid="stMainBlockContainer"] h3 { font-weight: 600; }
.tsp-subtitle { color: #946C43; font-size: 26px; font-weight: 600; margin-bottom: 16px; }

[data-testid="stMetric"] { box-shadow: 0 3px 12px rgba(48,39,43,0.06); }
.stButton > button:hover, [data-testid="stDownloadButton"] button:hover {
    background: #F2DFE5; color: #802F45 !important;
    box-shadow: 0 3px 10px rgba(128,47,69,0.12);
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    box-shadow: 0 3px 10px rgba(128,47,69,0.10);
}
[data-testid="stTabs"] [role="tab"]:hover { box-shadow: 0 2px 8px rgba(128,47,69,0.10); }
[data-testid="stExpander"] { background: #FFFFFF; border-radius: 10px; }


/* LUXURY CORPORATE V3 */
.stApp {background:#F7F4EF; color:#30272B;}
[data-testid="stHeader"] {background:#F7F4EF;}
[data-testid="stMainBlockContainer"] {padding-top:2.5rem; padding-bottom:2rem;}
[data-testid="stMainBlockContainer"] h1 {font-size:clamp(30px,3.5vw,48px)!important;font-weight:800!important;letter-spacing:-.7px;color:#802F45!important;text-shadow:none!important;}
h2,h3 {color:#802F45!important;font-weight:700!important;}
[data-testid="stCaptionContainer"] {color:#695B60;}
[data-testid="stSidebar"] {background:linear-gradient(160deg,#652438,#421525)!important;border-right:0!important;}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] label,[data-testid="stSidebar"] label p,[data-testid="stSidebar"] [data-testid="stCaptionContainer"],[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:#FFF5F1!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] {color:#F5D5AE!important;}
[data-testid="stSidebar"] [role="slider"] {background:#D4B48B!important;}
[data-testid="stSidebar"] [data-baseweb="select"] > div {background:#FFFFFF!important;color:#30272B!important;}
[data-testid="stSidebar"] [data-baseweb="select"] svg {color:#652438!important;}
[data-testid="stSidebar"] button {color:#652438!important;background:#FFFFFF!important;border:1px solid #EAD1D8!important;font-weight:700!important;}
[data-testid="stSidebar"] button:hover {background:#F2DFE5!important;}
[data-testid="stSidebar"] button:disabled {opacity:.5;}
[data-testid="stMetric"] {background:#FFFFFF!important;border:1px solid #DDD3CD!important;border-top:4px solid #802F45!important;border-radius:14px!important;padding:18px!important;box-shadow:0 5px 18px #30272B0D!important;min-height:112px;}
[data-testid="stMetricValue"] {color:#802F45!important;font-weight:750!important;font-size:clamp(18px,1.65vw,28px)!important;}
[data-testid="stMetricValue"] > div {white-space:normal!important;overflow-wrap:anywhere;}
[data-testid="stMetricLabel"] {color:#695B60!important;font-weight:600!important;}
.stButton > button,[data-testid="stDownloadButton"] button {background:#802F45!important;color:#FFFFFF!important;border:1px solid #802F45!important;border-radius:9px!important;font-weight:650!important;min-height:42px;box-shadow:0 3px 8px #802F4518!important;}
.stButton > button:hover,[data-testid="stDownloadButton"] button:hover {background:#652438!important;color:#FFFFFF!important;}
[data-testid="stTabs"] [role="tablist"] {gap:10px!important;padding:8px 0 16px!important;flex-wrap:wrap;}
[data-testid="stTabs"] [role="tab"] {background:#FFFFFF!important;color:#30272B!important;border:1px solid #DDD3CD!important;border-radius:10px!important;padding:12px 20px!important;min-height:48px!important;box-shadow:none!important;}
[data-testid="stTabs"] [role="tab"]:hover {background:#F2DFE5!important;color:#802F45!important;}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {background:#802F45!important;color:#FFFFFF!important;border-color:#802F45!important;box-shadow:0 4px 12px #802F4526!important;}
[data-testid="stTabs"] [role="tab"] p {color:inherit!important;font-weight:650!important;}
[data-testid="stTabs"] [data-baseweb="tab-highlight"],[data-testid="stTabs"] [data-baseweb="tab-border"] {display:none!important;}
[data-testid="stPlotlyChart"],[data-testid="stExpander"],[data-testid="stVerticalBlockBorderWrapper"] {background:#FFFFFF;border:1px solid #DDD3CD;border-radius:14px;box-shadow:0 4px 14px #30272B09;}
[data-testid="stPlotlyChart"] {padding:8px;}
[data-testid="stTable"] table {background:#FFFFFF;border-radius:10px;overflow:hidden;}
[data-testid="stTable"] th {background:#802F45!important;color:#FFFFFF!important;font-weight:650;}
[data-testid="stTable"] tbody tr:nth-child(even) {background:#F7F0ED;}
[data-testid="stDataFrame"] {border:1px solid #DDD3CD;border-radius:10px;overflow:hidden;}
hr {border-color:#DDD3CD!important;margin:1.4rem 0!important;}
/* END LUXURY CORPORATE V3 */
/* FINAL UI V4 */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:#F1DDE3!important;opacity:1!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stThumbValue"], [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stTickBarMin"], [data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stTickBarMax"] {color:#F5D5AE!important;}
[data-testid="stSidebar"] [role="slider"] {background:#E3C39B!important;border:2px solid white!important;box-shadow:0 0 0 3px #E3C39B33!important;}
[data-testid="stSidebar"] [data-baseweb="slider"] > div > div {background:linear-gradient(90deg,#E3C39B,#99707B)!important;}
[data-testid="stSidebar"] .stButton button[kind="primary"] {background:#FFF!important;color:#652438!important;border:1px solid white!important;}
[data-testid="stSidebar"] .stButton button:not([kind="primary"]) {background:transparent!important;color:#F5D5AE!important;border:1px solid #E3C39B!important;}
[data-testid="stSidebar"] .stButton button p {color:inherit!important;}
[data-testid="stSidebar"] .stButton button:hover {filter:brightness(1.12);}
[data-testid="stSidebar"] .stButton button:disabled {opacity:.45!important;}
[data-testid="stMainBlockContainer"] [data-testid="stCaptionContainer"] p {color:#695B60!important;opacity:1!important;}
[data-testid="stMetric"] {position:relative;padding:20px!important;min-height:112px;box-shadow:0 6px 20px #65243812!important;}
[data-testid="stMetricLabel"] p {font-size:12px!important;letter-spacing:.7px;text-transform:uppercase;font-weight:650!important;}
[data-testid="stMetricValue"] {font-variant-numeric:tabular-nums;font-weight:800!important;}
[data-testid="stMetric"]:after {content:"";position:absolute;right:16px;top:15px;width:8px;height:8px;border-radius:50%;background:#C7A477;}
[data-testid="stPlotlyChart"], [data-testid="stIFrame"] {border:1px solid #DDD3CD;border-radius:14px;overflow:hidden;background:white;}
[data-testid="stTabs"] [role="tab"] {min-height:46px!important;}
[data-testid="stMainBlockContainer"] hr {margin:1rem 0!important;}
.tsp-objective {background:white;border:1px solid #DDD3CD;border-radius:12px;padding:18px;min-height:145px;box-shadow:0 4px 14px #6524380C;}
.tsp-objective strong {display:block;color:#802F45;font-size:17px;margin:10px 0 7px;}
.tsp-objective span {color:#51464A;font-size:14px;}
.tsp-objective svg {width:28px;height:28px;stroke:#802F45;fill:none;stroke-width:1.7;}
/* END FINAL UI V4 */
/* V4.1 ICON AND SLIDER FIX */
[data-testid="stSidebar"] [data-testid="stSlider"] {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] * {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"],
[data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderThumb"] {background-color:#E3C39B!important;border:2px solid #FFF5E7!important;box-shadow:0 0 0 3px #E3C39B33!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] div:has(> [role="slider"]) {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] > div > div {background:#A98B83!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] > div > div > div:first-child:not([role="slider"]) {background:#E3C39B!important;}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"], [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {color:#F1DDE3!important;opacity:1!important;}
.tsp-objective {box-sizing:border-box;min-height:200px!important;height:200px!important;}
.tsp-objective svg {width:32px!important;height:32px!important;stroke-linecap:round;stroke-linejoin:round;}
[data-testid="stTabs"] [role="tab"] {display:flex!important;align-items:center!important;gap:8px!important;}
[data-testid="stTabs"] [role="tab"]::before {content:"";display:inline-block;width:19px;height:19px;flex:0 0 19px;background:#802F45;mask-size:contain;mask-repeat:no-repeat;mask-position:center;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;}
[data-testid="stTabs"] [role="tab"][aria-selected="true"]::before {background:#FFFFFF;}
[data-testid="stTabs"] [role="tab"]:nth-of-type(1)::before {mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M3%2010%20L12%203%20L21%2010%20V21%20H15%20V14%20H9%20V21%20H3%20Z%22%2F%3E%3C%2Fsvg%3E);-webkit-mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M3%2010%20L12%203%20L21%2010%20V21%20H15%20V14%20H9%20V21%20H3%20Z%22%2F%3E%3C%2Fsvg%3E);}
[data-testid="stTabs"] [role="tab"]:nth-of-type(2)::before {mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M4%2018%20L10%206%20L19%2015%20M4%2018%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%20M10%206%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%20M19%2015%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%22%2F%3E%3C%2Fsvg%3E);-webkit-mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M4%2018%20L10%206%20L19%2015%20M4%2018%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%20M10%206%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%20M19%2015%20m-2%200%20a2%202%200%201%200%204%200%20a2%202%200%201%200%20-4%200%22%2F%3E%3C%2Fsvg%3E);}
[data-testid="stTabs"] [role="tab"]:nth-of-type(3)::before {mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M4%207%20H20%20L16%203%20M20%2017%20H4%20L8%2021%20M20%207%20L16%2011%20M4%2017%20L8%2013%22%2F%3E%3C%2Fsvg%3E);-webkit-mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M4%207%20H20%20L16%203%20M20%2017%20H4%20L8%2021%20M20%207%20L16%2011%20M4%2017%20L8%2013%22%2F%3E%3C%2Fsvg%3E);}
[data-testid="stTabs"] [role="tab"]:nth-of-type(4)::before {mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M3%203%20V21%20H22%20M7%2017%20V12%20M12%2017%20V8%20M17%2017%20V4%22%2F%3E%3C%2Fsvg%3E);-webkit-mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M3%203%20V21%20H22%20M7%2017%20V12%20M12%2017%20V8%20M17%2017%20V4%22%2F%3E%3C%2Fsvg%3E);}
[data-testid="stTabs"] [role="tab"]:nth-of-type(5)::before {mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M9%203%20H15%20M10%203%20V10%20L4%2019%20Q3%2021%206%2021%20H18%20Q21%2021%2020%2019%20L14%2010%20V3%20M7%2015%20H17%22%2F%3E%3C%2Fsvg%3E);-webkit-mask-image:url(data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22black%22%20stroke-width%3D%221.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M9%203%20H15%20M10%203%20V10%20L4%2019%20Q3%2021%206%2021%20H18%20Q21%2021%2020%2019%20L14%2010%20V3%20M7%2015%20H17%22%2F%3E%3C%2Fsvg%3E);}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("◎ TSP ALGORITHM VISUALIZER")

st.caption(
    "Interactive Route Optimization & Performance Analysis Lab"
)

st.divider()


# ==========================================
# ALGORITHM CONFIGURATION
# ==========================================

algorithms = {
    "Brute Force": brute_force,
    "Nearest Neighbor": nearest_neighbor,
    "Held-Karp": held_karp,
    "Branch & Bound": branch_bound
}

algorithm_colors = {
    "Brute Force": "#802F45",
    "Nearest Neighbor": "#946C43",
    "Held-Karp": "#397B69",
    "Branch & Bound": "#625B9B"
}

approaches = {
    "Brute Force": "Exhaustive Search",
    "Nearest Neighbor": "Greedy",
    "Held-Karp": "Dynamic Programming",
    "Branch & Bound": "Search + Pruning"
}

effort_labels = {
    "Brute Force": "Complete routes checked",
    "Nearest Neighbor": "Candidate cities checked",
    "Held-Karp": "Unique DP states computed",
    "Branch & Bound": "Search nodes visited"
}


# ==========================================
# SIDEBAR CONTROLS
# ==========================================

st.sidebar.header("⚙︎ CONTROL PANEL")
st.sidebar.caption("Controls for Visualizer and Comparison. Experiments use separate cities.")

num_cities = st.sidebar.slider(
    "Number of Cities",
    min_value=4,
    max_value=15,
    value=6
)

algorithm = st.sidebar.selectbox(
    "Select Algorithm",
    list(algorithms.keys())
)

st.sidebar.caption(approaches[algorithm])



# ==========================================
# CITY GENERATION
# ==========================================

def generate_cities(num_cities):
    rng = np.random.default_rng()

    positions = rng.choice(
        91 * 91,
        size=num_cities,
        replace=False
    )

    x = positions % 91 + 5
    y = positions // 91 + 5

    return np.column_stack((x, y))


if (
    "cities" not in st.session_state
    or len(st.session_state.cities) != num_cities
    or not np.issubdtype(
        st.session_state.cities.dtype, np.integer
    )
):
    st.session_state.cities = generate_cities(num_cities)
    st.session_state.results = {}
    st.session_state.pop("comparison_results", None)
    st.session_state.pop("comparison_skipped", None)

if "results" not in st.session_state:
    st.session_state.results = {}

if st.sidebar.button(
    "↻ Generate New Cities",
    use_container_width=True
):
    st.session_state.cities = generate_cities(num_cities)
    st.session_state.results = {}
    st.session_state.pop("comparison_results", None)
    st.session_state.pop("comparison_skipped", None)

cities = st.session_state.cities

distance_matrix = calculate_distance_matrix(cities)


# ==========================================
# EXECUTE SELECTED ALGORITHM
# ==========================================

brute_force_limit = (
    algorithm in ("Brute Force", "Branch & Bound")
    and num_cities > 10
)

if brute_force_limit:
    st.sidebar.warning(
        f"{algorithm} is limited to 10 cities in this dashboard."
    )

run = st.sidebar.button(
    "▶ Run Algorithm",
    type="primary",
    use_container_width=True,
    disabled=brute_force_limit
)

if run:
    with st.spinner(f"Running {algorithm}..."):
        result = algorithms[algorithm](distance_matrix)

        st.session_state.results[algorithm] = result

result = st.session_state.results.get(algorithm)


# ==========================================
# DASHBOARD NAVIGATION
# ==========================================
overview_tab, visualizer_tab, comparison_tab, performance_tab, experiment_tab = st.tabs([
    "Overview", "Visualizer", "Comparison",
    "Performance", "Experiment Lab"
])

with overview_tab:
    st.header("Travelling Salesman Problem (TSP)")
    st.write("Find a minimum-distance route that visits every city exactly once and returns to the starting city.")
    a, b, c = st.columns(3)
    a.metric("Algorithms", "4")
    b.metric("City Range", "4–15")
    c.metric("Analysis", "Live")
    st.subheader("Project Objectives")
    _v4_columns = st.columns(3)
    for _v4_col, (_v4_title, _v4_desc, _v4_path) in zip(_v4_columns, [
        ("Route Visualization", "Visualize TSP routes and pairwise distances.", "M4 18 L10 6 L19 15 M4 18 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 M10 6 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 M19 15 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0"),
        ("Algorithm Comparison", "Compare four algorithmic approaches on identical inputs.", "M4 7 H20 L16 3 M20 17 H4 L8 21 M20 7 L16 11 M4 17 L8 13"),
        ("Performance Analysis", "Analyze execution time, solution quality and scalability.", "M3 3 V21 H22 M7 17 V12 M12 17 V8 M17 17 V4"),
    ]):
        _v4_col.markdown(f'<div class="tsp-objective"><svg viewBox="0 0 24 24"><path d="{_v4_path}"/></svg><strong>{_v4_title}</strong><span>{_v4_desc}</span></div>', unsafe_allow_html=True)

    st.subheader("Algorithmic Approaches")
    st.table([
        {"Algorithm": "Brute Force", "Approach": "Exhaustive Search", "Optimality": "Guaranteed"},
        {"Algorithm": "Nearest Neighbor", "Approach": "Greedy", "Optimality": "Not guaranteed"},
        {"Algorithm": "Held-Karp", "Approach": "Dynamic Programming", "Optimality": "Guaranteed"},
        {"Algorithm": "Branch & Bound", "Approach": "Search + Pruning", "Optimality": "Guaranteed"},
    ])
    st.caption("Exact algorithms guarantee optimality when correctly implemented and allowed to finish. Dashboard execution limits apply.")
    st.info("Start with Visualizer, run all algorithms in Comparison, then explore Performance and Experiment Lab.")

with visualizer_tab:
    # ==========================================
    # DASHBOARD METRICS
    # ==========================================

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Total Cities", num_cities)

    m2.metric("Selected Algorithm", algorithm)

    m3.metric(
        "Route Distance",
        f"{result['distance']:.0f} units"
        if result else "Not calculated"
    )

    m4.metric(
        "Execution Time",
        f"{result['execution_time'] * 1000:.4f} ms"
        if result else "Not measured"
    )

    st.divider()



    # ==========================================
    # INTERACTIVE ROUTE VISUALIZATION
    # ==========================================

    fig = create_route_plot(
        cities=cities,
        distance_matrix=distance_matrix,
        result=result,
        route_color=algorithm_colors[algorithm],
        animate=True
    )

    components.html(
        fig.to_html(
            full_html=True,
            include_plotlyjs=True,
            auto_play=False,
            config={
                "responsive": True,
                "displaylogo": False
            }
        ),
        height=690,
        scrolling=False
    )


    # ==========================================
    # ALGORITHM RESULTS
    # ==========================================

    if result:

        st.subheader("Algorithm Results")

        r1, r2, r3 = st.columns(3)

        r1.metric(
            "Search Effort",
            f"{result['explored_states']:,}"
        )

        r2.metric(
            "Algorithm Approach",
            approaches[algorithm]
        )

        r3.metric(
            "Optimality",
            "Guaranteed"
            if result["optimal"]
            else "Not guaranteed"
        )

        st.caption(effort_labels[algorithm])

        route_text = " → ".join(
            f"City {city + 1}"
            for city in result["route"]
        )

        st.markdown("### Final Route")

        st.code(route_text, language=None)

        if "pruned_states" in result:
            st.metric(
                "Pruned Search Nodes",
                result["pruned_states"]
            )

        if result["optimal"]:
            st.success(
                "Optimal route calculated successfully."
            )
        else:
            st.info(
                "Greedy route calculated successfully. "
                "Optimality is not guaranteed."
            )

    else:
        st.info(
            "Select an algorithm and click Run Algorithm "
            "to calculate and visualize the route."
        )


    # ==========================================
    # CITY DATA & ROUTE ANALYSIS
    # ==========================================

    st.divider()

    st.subheader("▥ City Data & Route Analysis")


    # City coordinates
    with st.expander(
        "📍 City Coordinates",
        expanded=False
    ):

        st.caption(
            "Automatically generated integer "
            "coordinates for all cities."
        )

        show_city_coordinates(cities)


    # Complete distance matrix
    with st.expander(
        "🔢 Complete Distance Matrix",
        expanded=True
    ):

        st.caption(
            "All possible city-to-city distances "
            "calculated using the Euclidean "
            "distance formula and rounded "
            "to whole numbers."
        )

        st.latex(
            r"d_{ij} = \sqrt{"
            r"(x_j-x_i)^2+(y_j-y_i)^2}"
        )

        show_distance_matrix(
            distance_matrix,
            result
        )


    # Selected route breakdown
    with st.expander(
        "🛣️ Selected Route Breakdown",
        expanded=True
    ):

        st.caption(
            "Step-by-step distance analysis "
            "of the selected algorithm's route."
        )

        show_route_breakdown(
            result,
            distance_matrix
        )

with comparison_tab:
    st.header("Algorithm Comparison")
    show_algorithm_comparison(cities, distance_matrix, algorithms)

with performance_tab:
    st.header("Performance & Complexity Analysis")
    performance_results = st.session_state.get("comparison_results", {})
    show_performance_analysis(performance_results)

with experiment_tab:
    show_experiment_lab(algorithms)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "TSP Algorithm Visualizer & Performance Analyzer"
    " | Design & Analysis of Algorithms"
)

