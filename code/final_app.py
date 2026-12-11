from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from scipy.stats import spearmanr

st.set_page_config(page_title="Quiet seat finder", layout="wide")

DATA_FILE = Path(__file__).resolve().parent.parent / "processed_data" / "observations_clean.csv"

COLORS = {
    "Daley 2nd Floor": "#D55E00",
    "Daley 4th Floor": "#0072B2",
    "Student Center Lounge": "#E69F00",
    "CS Office Hours": "#009E73",
    "CS Lounge": "#CC79A7",
}
ALL_SPACES = list(COLORS)
ALL_DAYS = ["Tuesday", "Thursday", "Friday"]
ALL_BLOCKS = ["Morning", "Midday", "Afternoon"]


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    data["when"] = data["day_of_week"].str[:3] + " " + data["time"]
    data["jitter_x"] = [np.random.RandomState(i).uniform(-0.12, 0.12) for i in data["obs_id"]]
    data["jitter_y"] = [np.random.RandomState(i + 99).uniform(-0.12, 0.12) for i in data["obs_id"]]
    for col in ["noise_level", "occupancy_level"]:
        data[col + "_c"] = data[col] - data.groupby("location")[col].transform("mean")
    return data


def selected_ids(event, point_lookup):
    ids = set()
    if event is None or not event.selection:
        return ids
    for p in event.selection.points:
        ids.add(point_lookup.get((p["curve_number"], p["point_index"])))
    ids.discard(None)
    return ids


data = load_data()

if "clear_count" not in st.session_state:
    st.session_state.clear_count = 0

st.title("Where is a good bet for a quiet seat?")
st.caption(
    "30 visits to 5 study spaces on campus. Drag a box on the dot chart to select visits. "
    "The bars, the time chart and the table all follow your selection."
)

with st.sidebar:
    st.header("Filters")
    spaces = st.multiselect("Spaces", ALL_SPACES, default=ALL_SPACES)
    days = st.multiselect("Days", ALL_DAYS, default=ALL_DAYS)
    blocks = st.multiselect("Time of day", ALL_BLOCKS, default=ALL_BLOCKS)

    st.header("What counts as a good bet?")
    noise_limit = st.slider("Most noise I'll put up with", 1, 5, 2)
    crowd_limit = st.slider("Most crowding I'll put up with", 1, 5, 3)

    st.header("View")
    within = st.toggle(
        "Compare within each space",
        help="Subtracts each space's own average from noise and crowding, "
        "so you only see how visits differ from that space's usual.",
    )
    measure = st.radio("Crowd measure on the time chart", ["Occupancy rating", "Head count"])
    if st.button("Clear selection"):
        st.session_state.clear_count += 1
        st.rerun()

view = data[
    data["location"].isin(spaces) & data["day_of_week"].isin(days) & data["time_block"].isin(blocks)
].copy()
if view.empty:
    st.warning("No visits match these filters.")
    st.stop()

view["good"] = (view["noise_level"] <= noise_limit) & (view["occupancy_level"] <= crowd_limit)
shown = [s for s in ALL_SPACES if s in set(view["location"])]
chart_key = st.session_state.clear_count
selected = set()

left, right = st.columns([3, 2])

with left:
    st.subheader("Every visit")

    if within:
        x_col, y_col = "noise_level_c", "occupancy_level_c"
    else:
        x_col, y_col = "noise_level", "occupancy_level"

    dots = go.Figure()
    point_lookup = {}
    for n, space in enumerate(shown):
        rows = view[view["location"] == space]
        for k, obs_id in enumerate(rows["obs_id"]):
            point_lookup[(n, k)] = obs_id
        dots.add_trace(
            go.Scatter(
                x=rows[x_col] + rows["jitter_x"],
                y=rows[y_col] + rows["jitter_y"],
                mode="markers",
                name=space,
                marker=dict(
                    color=COLORS[space],
                    size=np.sqrt(rows["head_count_mid"]) * 2.2 + 6,
                    opacity=0.9,
                    line=dict(color="white", width=1),
                ),
                customdata=np.stack(
                    [rows["when"], rows["head_count_min"], rows["head_count_max"], rows["noise_notes"], rows["occupancy_notes"]],
                    axis=-1,
                ),
                hovertemplate=(
                    "<b>%{fullData.name}</b><br>%{customdata[0]}<br>"
                    "People: %{customdata[1]} to %{customdata[2]}<br>"
                    "Noise: %{customdata[3]}<br>Crowd: %{customdata[4]}<extra></extra>"
                ),
            )
        )

    if within:
        dots.add_hline(y=0, line_color="#bbbbbb", line_width=1)
        dots.add_vline(x=0, line_color="#bbbbbb", line_width=1)
        dots.update_xaxes(title="Noise compared with that space's average", zeroline=False)
        dots.update_yaxes(title="Crowding compared with that space's average", zeroline=False)
    else:
        dots.add_shape(
            type="rect",
            x0=0.5, x1=noise_limit + 0.5, y0=0.5, y1=crowd_limit + 0.5,
            fillcolor="rgba(120,120,120,0.12)",
            line=dict(color="#777777", dash="dash", width=1),
            layer="below",
        )
        dots.add_annotation(
            x=0.55, y=crowd_limit + 0.45, text="good bet", showarrow=False,
            xanchor="left", yanchor="top", font=dict(size=11, color="#555555"),
        )
        dots.update_xaxes(title="Noise level (1 silent, 5 very loud)", range=[0.4, 5.6], dtick=1)
        dots.update_yaxes(title="Occupancy (1 mostly empty, 5 full)", range=[0.4, 5.6], dtick=1)

    dots.update_layout(
        height=430,
        margin=dict(l=10, r=10, t=10, b=10),
        dragmode="select",
        legend=dict(orientation="h", y=-0.2),
        template="simple_white",
    )
    event = st.plotly_chart(
        dots,
        key=f"dots_{chart_key}",
        on_select="rerun",
        selection_mode=["points", "box", "lasso"],
        width="stretch",
    )
    selected = selected_ids(event, point_lookup)

    st.caption("Dot size is the head count.")
    if within and len(view) >= 6:
        rho, _ = spearmanr(view["noise_level_c"], view["occupancy_level_c"])
        st.caption(f"Within a space, noise and crowding go together: rank correlation {rho:.2f} (n = {len(view)}).")

with right:
    st.subheader("Good bet visits")

    totals = view.groupby("location").agg(total=("good", "size"), good=("good", "sum")).reindex(shown)
    from_selection = view[view["obs_id"].isin(selected)].groupby("location")["good"].sum().reindex(shown).fillna(0)
    bar_colors = [COLORS[s] for s in shown]

    bars = go.Figure()
    bars.add_trace(
        go.Bar(
            y=shown,
            x=totals["good"],
            orientation="h",
            name="All visits shown",
            marker_color=bar_colors,
            opacity=0.45 if selected else 1.0,
            text=[f"{int(g)} of {int(t)}" for g, t in zip(totals["good"], totals["total"])],
            textposition="outside",
        )
    )
    if selected:
        bars.add_trace(
            go.Bar(
                y=shown,
                x=from_selection,
                orientation="h",
                name="Selected visits",
                marker_color=bar_colors,
                marker_line=dict(color="black", width=1.5),
                text=[f"{int(c)}" if c else "" for c in from_selection],
                textposition="inside",
            )
        )
    bars.update_layout(
        height=430,
        margin=dict(l=10, r=40, t=10, b=10),
        template="simple_white",
        barmode="overlay",
        xaxis=dict(
            title=f"Visits with noise ≤ {noise_limit} and crowding ≤ {crowd_limit}",
            dtick=1,
            range=[0, totals["total"].max() + 1.2],
        ),
        yaxis=dict(autorange="reversed"),
        legend=dict(orientation="h", y=-0.2),
    )
    st.plotly_chart(bars, width="stretch")

st.subheader("Across the day")

crowd_col = "occupancy_level" if measure == "Occupancy rating" else "head_count_mid"

timeline = go.Figure()
for space in shown:
    rows = view[view["location"] == space].sort_values("round")
    faded = [1.0 if i in selected else 0.2 for i in rows["obs_id"]] if selected else 0.9
    timeline.add_trace(
        go.Scatter(
            x=rows["round"],
            y=rows[crowd_col],
            mode="lines+markers",
            name=space,
            line=dict(color=COLORS[space], width=2),
            marker=dict(color=COLORS[space], size=11, opacity=faded, line=dict(color="white", width=1)),
            customdata=np.stack([rows["when"], rows["head_count_min"], rows["head_count_max"]], axis=-1),
            hovertemplate="<b>%{fullData.name}</b><br>%{customdata[0]}<br>People: %{customdata[1]} to %{customdata[2]}<extra></extra>",
        )
    )

rounds = sorted(view["round"].unique())
tick_text = []
for r in rounds:
    first = view[view["round"] == r].iloc[0]
    tick_text.append(f"Round {r}<br>{first['day_of_week'][:3]} {first['time_block'].lower()}")

timeline.update_xaxes(tickvals=rounds, ticktext=tick_text, title="Visit round (same visit time of day across spaces)")
timeline.update_yaxes(title=measure + (" (1 to 5)" if crowd_col == "occupancy_level" else ""))
timeline.update_layout(
    height=380,
    margin=dict(l=10, r=10, t=10, b=10),
    template="simple_white",
    legend=dict(orientation="h", y=-0.35),
)
st.plotly_chart(timeline, width="stretch")

if selected:
    st.subheader("Selected visits")
    table = view[view["obs_id"].isin(selected)].sort_values(["location", "round"])
    table = table[
        ["location", "when", "noise_level", "occupancy_level", "head_count_min", "head_count_max",
         "noise_notes", "occupancy_notes", "group_solo_notes"]
    ].rename(
        columns={
            "location": "Space", "when": "When", "noise_level": "Noise", "occupancy_level": "Occupancy",
            "head_count_min": "People min", "head_count_max": "People max",
            "noise_notes": "Noise notes", "occupancy_notes": "Crowd notes", "group_solo_notes": "Group notes",
        }
    )
    st.dataframe(table, hide_index=True, width="stretch")
else:
    st.subheader("Selected visits (none yet)")
    st.caption("Select dots with the box tool to read the notes I wrote at each visit.")
