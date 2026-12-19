import random
import time

import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Blackout Room | Team ARTHA", page_icon="📦", layout="wide")

NAVY = "#0F2B46"
TEAL = "#1C9AA3"
LIGHT = "#8FCFD5"
PALE = "#EAF5F6"
RED = "#D64545"
AMBER = "#E3A33B"
GREY = "#C9D3DB"
INK = "#000000"

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600;700&display=swap');
html, body, [class*="css"], .stApp, .stMarkdown, p, li, label, span, div {{
    font-family: 'Open Sans', sans-serif;
    color: {INK};
}}
.stApp {{ background-color: #FFFFFF; }}
h1, h2, h3, h4 {{ font-family: 'Montserrat', sans-serif !important; color: {NAVY} !important; }}
header[data-testid="stHeader"] {{ background: #FFFFFF; }}
.block-container {{ padding-top: 1.2rem; max-width: 1350px; }}
.topbar {{
    background: {NAVY}; border-radius: 14px; padding: 16px 24px; margin-bottom: 14px;
    display: flex; justify-content: space-between; align-items: center;
}}
.topbar .brand {{ font-family: 'Montserrat'; font-weight: 800; font-size: 26px; color: #FFFFFF; letter-spacing: 1px; }}
.topbar .brand span {{ color: {LIGHT}; }}
.topbar .sub {{ color: #DCEFF1; font-size: 14px; }}
.topbar .pill {{ background: {TEAL}; color: #FFFFFF; padding: 6px 14px; border-radius: 20px; font-weight: 700; font-size: 13px; }}
div[data-testid="stVerticalBlockBorderWrapper"] {{
    border: 1.5px solid {LIGHT} !important; border-radius: 14px !important;
    box-shadow: 0 3px 10px rgba(15, 43, 70, 0.08); background: #FFFFFF;
}}
div[data-testid="stMetric"] {{ background: {PALE}; border-radius: 12px; padding: 10px 14px; }}
div[data-testid="stMetricValue"] {{ font-family: 'Montserrat'; font-weight: 800; color: {NAVY}; }}
div[data-testid="stMetricLabel"] p {{ font-weight: 700; color: {NAVY}; }}
.stButton > button {{
    border-radius: 10px; border: 2px solid {TEAL}; color: {NAVY}; font-weight: 700;
    background: #FFFFFF; padding: 0.45rem 1rem;
}}
.stButton > button:hover {{ background: {TEAL}; color: #FFFFFF; border-color: {TEAL}; }}
.stButton > button[kind="primary"] {{ background: {TEAL}; color: #FFFFFF; }}
.stTabs [data-baseweb="tab-list"] {{ gap: 8px; }}
.stTabs [data-baseweb="tab"] {{
    font-family: 'Montserrat'; font-weight: 700; font-size: 16px; color: {NAVY};
    background: {PALE}; border-radius: 10px 10px 0 0; padding: 10px 20px;
}}
.stTabs [aria-selected="true"] {{ background: {NAVY} !important; color: #FFFFFF !important; }}
.stTabs [aria-selected="true"] p {{ color: #FFFFFF !important; }}
.h {{ font-family: 'Montserrat'; font-weight: 800; font-size: 18px; color: {NAVY}; margin: 0 0 6px 0; }}
.mut {{ color: #4A5A68; font-size: 14px; }}
.card {{ border-radius: 12px; padding: 12px 14px; height: 100%; }}
.sealed {{ background: {NAVY}; color: #FFFFFF; text-align: center; border-radius: 12px; padding: 18px 8px; }}
.sealed b {{ color: #FFFFFF; font-family: 'Montserrat'; font-size: 20px; }}
.sealed div {{ color: #DCEFF1; }}
.cell {{ border-radius: 10px; padding: 10px 12px; border: 2px solid {GREY}; color: #8A97A3; min-height: 74px; }}
.cell b {{ color: inherit; font-family: 'Montserrat'; }}
.cell.on {{ border-width: 3px; color: {INK}; box-shadow: 0 0 0 4px rgba(28,154,163,0.18); }}
.rowlab {{ font-weight: 700; color: {NAVY}; padding-top: 18px; }}
.colhead {{ background: {PALE}; color: {NAVY}; font-weight: 700; text-align: center; border-radius: 8px; padding: 6px; }}
.step {{ display: inline-block; background: {TEAL}; color: #FFFFFF; border-radius: 50%; width: 26px; height: 26px;
        text-align: center; line-height: 26px; font-weight: 800; margin-right: 6px; }}
.lane {{ border-radius: 12px; padding: 10px 12px; }}
.node {{ border-radius: 10px; padding: 8px 6px; text-align: center; font-size: 13px; border: 2px solid {GREY}; background: #FFFFFF; }}
.node b {{ font-family: 'Montserrat'; font-size: 14px; }}
.alert {{ background: #FBEDEC; border: 2px solid {RED}; border-radius: 12px; padding: 10px 14px; color: {INK}; }}
.ok {{ background: {PALE}; border: 2px solid {TEAL}; border-radius: 12px; padding: 10px 14px; color: {INK}; }}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="topbar">
  <div>
    <div class="brand">BLACKOUT <span>ROOM</span></div>
    <div class="sub">Nexora launch response desk · 500 phones dispatched, 450 counted</div>
  </div>
  <div class="pill">Team ARTHA · Supply Chain Showdown</div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- scenarios
HELD = 6  # batch index 0-9, shown as B07, the batch the supplier says it held back
SCEN = {
    "never": dict(name="Never loaded", pattern="held", halt="before",
                  record="Supplier's batch-hold record", where="Factory: batch kept back for packaging",
                  row=0, col=0, catch="dock"),
    "halt": dict(name="Lifted at the halt", pattern="other", halt="before",
                 record="Truck seals and the halt site's gate log", where="Off-route warehouse during the 40-min stop",
                 row=1, col=0, catch="checkpoint"),
    "dock": dict(name="Short-loaded at the dock", pattern="other", halt="after",
                 record="Loading tally and dock CCTV", where="Factory dock, before the truck left",
                 row=1, col=1, catch="dock"),
    "transit": dict(name="Opened in transit", pattern="spread", halt="before",
                    record="Seals and box tape checked on arrival", where="On the road, boxes opened",
                    row=2, col=0, catch="checkpoint"),
    "dockopen": dict(name="Opened at the dock", pattern="spread", halt="after",
                     record="Dock CCTV and crew roster", where="Factory dock, boxes opened",
                     row=2, col=1, catch="dock"),
}
CARDS = ["A", "B", "C", "D", "E"]


def init_state():
    if "deal" not in st.session_state:
        keys = list(SCEN.keys())
        random.shuffle(keys)
        st.session_state.deal = dict(zip(CARDS, keys))
        st.session_state.card = None
        st.session_state.stage = 0
        st.session_state.seed = random.randint(1, 10_000)


init_state()


def missing_ids(key, seed):
    rng = random.Random(seed)
    pattern = SCEN[key]["pattern"]
    if pattern == "held":
        return set(range(HELD * 50, HELD * 50 + 50))
    if pattern == "other":
        b = rng.choice([i for i in range(10) if i != HELD])
        return set(range(b * 50, b * 50 + 50))
    ids = set()
    for b in range(10):
        ids |= set(rng.sample(range(b * 50, b * 50 + 50), 5))
    return ids


def phone_wall(miss, scanned):
    xs, ys, cols, txt = [], [], [], []
    for i in range(500):
        b, k = divmod(i, 50)
        xs.append(b * 6 + (k % 5))
        ys.append(-(k // 5))
        if not scanned:
            cols.append(GREY)
        else:
            cols.append(RED if i in miss else TEAL)
        txt.append(f"B{b + 1:02d} · IMEI …{35791000 + i * 7}")
    fig = go.Figure(go.Scatter(x=xs, y=ys, mode="markers", text=txt, hoverinfo="text",
                               marker=dict(symbol="square", size=9, color=cols, line=dict(width=0))))
    for b in range(10):
        held = b == HELD
        fig.add_annotation(x=b * 6 + 2, y=1.4, text=f"<b>B{b + 1:02d}</b>" + (" held?" if held else ""),
                           showarrow=False, font=dict(size=12, color=AMBER if held else NAVY))
    fig.update_layout(height=340, margin=dict(l=5, r=5, t=10, b=5), plot_bgcolor="#FFFFFF",
                      paper_bgcolor="#FFFFFF", xaxis=dict(visible=False), yaxis=dict(visible=False, range=[-10, 2.2]),
                      showlegend=False)
    return fig


def route(halt_pos, revealed):
    # hours after 10 PM
    pts = [(0, "Factory<br>10:00 PM", NAVY), (1.6, "Toll 1<br>11:36 PM", TEAL), (3.4, "Checkpoint<br>1:24 AM", NAVY),
           (5.0, "Toll 2<br>3:00 AM", TEAL), (7.2, "Warehouse<br>5:12 AM", NAVY)]
    fig = go.Figure()
    fig.add_shape(type="line", x0=0, x1=7.2, y0=0, y1=0, line=dict(color=LIGHT, width=8))
    for x, lab, c in pts:
        fig.add_trace(go.Scatter(x=[x], y=[0], mode="markers", marker=dict(size=20, color=c, line=dict(color="#FFFFFF", width=3)),
                                 hoverinfo="skip"))
        fig.add_annotation(x=x, y=-0.55, text=lab, showarrow=False, font=dict(size=12, color=INK))
    if revealed:
        hx = 2.5 if halt_pos == "before" else 4.2
        h0 = 22 + hx
        hh, mm = int(h0) % 24, int(round((h0 % 1) * 60))
        lab = f"<b>40-min halt</b><br>{(hh % 12) or 12}:{mm:02d} {'AM' if hh < 12 else 'PM'}"
        fig.add_shape(type="rect", x0=hx - 0.33, x1=hx + 0.33, y0=-0.18, y1=0.18, fillcolor=RED, line=dict(width=0))
        fig.add_annotation(x=hx, y=0.6, text=lab, showarrow=False, font=dict(size=13, color=RED))
    else:
        for hx in (2.5, 4.2):
            fig.add_shape(type="rect", x0=hx - 0.33, x1=hx + 0.33, y0=-0.18, y1=0.18, line=dict(color=RED, dash="dash", width=2))
            fig.add_annotation(x=hx, y=0.55, text="halt here?", showarrow=False, font=dict(size=12, color=RED))
    fig.update_layout(height=200, margin=dict(l=20, r=20, t=10, b=10), plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                      xaxis=dict(visible=False, range=[-0.6, 7.8]), yaxis=dict(visible=False, range=[-1, 1]), showlegend=False)
    return fig


# ---------------------------------------------------------------- tabs
t1, t2, t3 = st.tabs(["① Find the 50", "② Save the launch", "③ Replay with our controls"])

# ================================================================= TAB 1
with t1:
    stage = st.session_state.stage
    card = st.session_state.card

    with st.container(border=True):
        st.markdown('<div class="h">Pick a sealed case file</div><div class="mut">Each card hides one true story of what happened to the 50. Nobody here knows which.</div>', unsafe_allow_html=True)
        cc = st.columns(6)
        for i, c in enumerate(CARDS):
            with cc[i]:
                picked = card == c
                st.markdown(f'<div class="sealed" style="background:{TEAL if picked else NAVY}"><b>FILE {c}</b><div>{"opened" if picked else "sealed"}</div></div>', unsafe_allow_html=True)
                if st.button(f"Open file {c}", key=f"card{c}", width="stretch"):
                    st.session_state.card = c
                    st.session_state.stage = 0
                    st.session_state.seed = random.randint(1, 10_000)
                    st.rerun()
        with cc[5]:
            st.markdown('<div class="sealed" style="background:#FFFFFF;border:2px dashed #8FCFD5"><b style="color:#0F2B46">NEW</b><div style="color:#0F2B46">deal</div></div>', unsafe_allow_html=True)
            if st.button("Reshuffle", key="reshuffle", width="stretch"):
                del st.session_state["deal"]
                init_state()
                st.rerun()

    if card is None:
        st.info("Open any file to start the investigation.")
    else:
        key = st.session_state.deal[card]
        sc = SCEN[key]
        miss = missing_ids(key, st.session_state.seed)
        clock = [15, 23, 35, 50][stage]

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("CEO clock", f"8:{clock:02d} AM", f"{60 - clock} min left")
        m2.metric("Phones on the shelf", "450", "-50 vs manifest", delta_color="inverse")
        m3.metric("Tests run", f"{min(stage, 2)} of 2")
        m4.metric("People accused", "0")

        left, right = st.columns([1.35, 1])
        with left:
            with st.container(border=True):
                st.markdown('<div class="h"><span class="step">1</span>IMEI match: 500 IDs on the factory list, 450 boxes on the dock</div>', unsafe_allow_html=True)
                st.plotly_chart(phone_wall(miss, stage >= 1), width="stretch", config={"displayModeBar": False})
                if stage == 0:
                    if st.button("Scan the 450 boxes", type="primary", key="scan"):
                        bar = st.progress(0, text="Scanning boxes against the factory list…")
                        for p in range(0, 101, 5):
                            time.sleep(0.04)
                            bar.progress(p, text=f"Scanned {int(p * 4.5)} of 450")
                        st.session_state.stage = 1
                        st.rerun()
                else:
                    batches = sorted({i // 50 for i in miss})
                    if len(batches) == 1:
                        b = batches[0]
                        tag = "the batch the supplier says it held" if b == HELD else "a different batch from the one the supplier named"
                        st.markdown(f'<div class="ok"><b>Missing: all 50 IDs of B{b + 1:02d}</b>, {tag}.</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="alert"><b>Missing: 5 IDs from each of 10 batches.</b> The gaps are spread across the load, so boxes were opened.</div>', unsafe_allow_html=True)
        with right:
            with st.container(border=True):
                st.markdown('<div class="h"><span class="step">2</span>Halt timing: GPS stop vs FASTag tolls</div>', unsafe_allow_html=True)
                st.plotly_chart(route(sc["halt"], stage >= 2), width="stretch", config={"displayModeBar": False})
                if stage == 1:
                    if st.button("Pull FASTag statement and GPS log", type="primary", key="fastag"):
                        with st.spinner("Matching toll plaza times with the GPS halt…"):
                            time.sleep(0.8)
                        st.session_state.stage = 2
                        st.rerun()
                elif stage >= 2:
                    word = "before" if sc["halt"] == "before" else "after"
                    st.markdown(f'<div class="ok"><b>The halt came {word} the checkpoint.</b> The checkpoint had counted 450 at 1:24 AM.</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="mut">Unlocks after the scan.</div>', unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="h"><span class="step">3</span>Reading both results together</div>', unsafe_allow_html=True)
            rows = ["The held batch is missing", "Another whole batch is missing", "Gaps across many batches"]
            grid = [
                [("Never loaded", "Hold record should confirm it", TEAL), ("Never loaded", "The halt is cleared", TEAL)],
                [("Lifted at the halt", "Seals and that site's gate log", RED), ("Short-loaded at the dock", "Loading tally and dock CCTV", AMBER)],
                [("Opened in transit", "Seals and box tape on arrival", RED), ("Opened at the dock", "Dock CCTV and crew roster", AMBER)],
            ]
            hc = st.columns([1, 1.5, 1.5])
            hc[1].markdown('<div class="colhead">Halt before the checkpoint</div>', unsafe_allow_html=True)
            hc[2].markdown('<div class="colhead">Halt after the checkpoint</div>', unsafe_allow_html=True)
            for r in range(3):
                rc = st.columns([1, 1.5, 1.5])
                rc[0].markdown(f'<div class="rowlab">{rows[r]}</div>', unsafe_allow_html=True)
                for c in range(2):
                    t, sub, col = grid[r][c]
                    on = stage >= 3 and sc["row"] == r and (sc["col"] == c or (r == 0))
                    style = f'border-color:{col};background:{col}22;' if on else ""
                    rc[c + 1].markdown(f'<div class="cell {"on" if on else ""}" style="{style}"><b>{t}</b><br>{sub}</div>', unsafe_allow_html=True)
            if stage == 2:
                if st.button("Read the verdict", type="primary", key="verdict"):
                    st.session_state.stage = 3
                    st.rerun()

        if stage >= 3:
            v1, v2 = st.columns([1.4, 1])
            with v1:
                st.markdown(f'<div class="ok" style="font-size:17px"><b>Verdict by 8:50 AM: {sc["name"]}.</b><br>Where: {sc["where"]}.<br>Record that confirms it: <b>{sc["record"]}</b>.</div>', unsafe_allow_html=True)
            with v2:
                with st.expander(f"Open the sealed truth of file {card}"):
                    st.markdown(f"**The hidden story was: {sc['name']}.** The two tests found it without questioning a single person.")

# ================================================================= TAB 2
DAY_HOURS = list(range(8, 21))  # 8 AM to 8 PM
# share of the day's demand that arrives in each hour, peaks at opening and after office hours
SHAPE = np.array([1.6, 1.3, 1.0, 0.9, 0.9, 0.8, 0.7, 0.7, 0.8, 0.9, 1.1, 1.2, 1.0])
SHAPE = SHAPE / SHAPE.sum()
STORES = [f"S{i}" for i in range(1, 10)]


def simulate(seed, plan, premium=False):
    rng = np.random.default_rng(seed)
    # store sizes differ and nobody knows by how much on launch day
    means = rng.gamma(9, 500 / 9 / 9, size=9)  # about 55 a store on average, total about 500
    demand_h = np.array([rng.poisson(m * SHAPE) for m in means])  # 9 x 13
    stock = np.zeros(9)
    if plan == "all":
        stock[:] = 50
    else:
        stock[:] = 40
    reserve = 0 if plan == "all" else 90
    lost = np.zeros(9)
    sold = np.zeros(9)
    frames = []
    for h_i, h in enumerate(DAY_HOURS):
        if plan == "waves" and h == 13:
            seen = sold + lost  # buyers who walked in by 1 PM
            f = SHAPE[:5].sum()
            need = np.maximum(seen * (1 - f) / f - stock, 0) + 0.01
            alloc = np.floor(reserve * need / need.sum())
            left = int(reserve - alloc.sum())
            for j in np.argsort(-need)[:left]:
                alloc[j] += 1
            stock += alloc
            reserve = 0
        d = demand_h[:, h_i]
        s = np.minimum(stock, d)
        sold += s
        stock -= s
        lost += d - s
        frames.append((h, stock.copy(), lost.copy()))
    return frames, sold.sum(), lost.sum(), demand_h.sum()


def shelf_fig(stock, lost, hour, plan):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=STORES, y=stock, name="Phones on the shelf", marker_color=TEAL,
                         text=[int(v) for v in stock], textposition="outside"))
    fig.add_trace(go.Bar(x=STORES, y=lost, name="Buyers turned away", marker_color=RED,
                         text=[int(v) if v else "" for v in lost], textposition="outside"))
    label = f"{(hour % 12) or 12}:00 {'AM' if hour < 12 else 'PM'}"
    if plan == "waves" and hour >= 13:
        label += " · wave 2 delivered"
    fig.update_layout(barmode="group", height=330, margin=dict(l=10, r=10, t=40, b=10),
                      title=dict(text=f"<b>{label}</b>", font=dict(color=NAVY, size=16)),
                      plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", yaxis=dict(range=[0, 75], gridcolor="#EEF2F5"),
                      legend=dict(orientation="h", y=-0.15), font=dict(color=INK))
    return fig


with t2:
    if "dayseed" not in st.session_state:
        st.session_state.dayseed = 7
    top = st.columns([1, 1, 1, 1.2])
    top[0].metric("Phones we have", "450")
    top[1].metric("Launch stores", "9", "assumed")
    top[2].metric("Held back for 1 PM", "90", "one in five")
    with top[3]:
        if st.button("New launch day (new demand)", key="newday", width="stretch"):
            st.session_state.dayseed = random.randint(1, 100_000)
            st.rerun()

    ca, cb = st.columns(2)
    for col, plan, title in [(ca, "all", "Push all 450 at 8 AM (50 a store)"), (cb, "waves", "Our plan: 360 at 8 AM, 90 at 1 PM")]:
        with col:
            with st.container(border=True):
                st.markdown(f'<div class="h">{title}</div>', unsafe_allow_html=True)
                frames, sold, lost, dem = simulate(st.session_state.dayseed, plan)
                ph = st.empty()
                ph.plotly_chart(shelf_fig(frames[-1][1], frames[-1][2], 20, plan), width="stretch",
                                config={"displayModeBar": False}, key=f"final_{plan}")
                k1, k2 = st.columns(2)
                k1.metric("Phones sold", int(sold))
                k2.metric("Buyers turned away", int(lost))
                if st.button("▶ Play the day", key=f"play_{plan}", width="stretch"):
                    for i, (h, s, l) in enumerate(frames):
                        ph.plotly_chart(shelf_fig(s, l, h, plan), width="stretch",
                                        config={"displayModeBar": False}, key=f"f_{plan}_{i}")
                        time.sleep(0.35)

    with st.container(border=True):
        st.markdown('<div class="h">Is it luck? Run 200 launch days with different demand</div>', unsafe_allow_html=True)
        if st.button("Run 200 launch days", type="primary", key="mc"):
            ra, rb, ru = [], [], []
            for s in range(200):
                a = simulate(1000 + s, "all")
                ra.append(a[2])
                rb.append(simulate(1000 + s, "waves")[2])
                ru.append(max(0, a[3] - 450))
            st.session_state.mc_res = (np.array(ra), np.array(rb), np.array(ru))
        if "mc_res" in st.session_state:
            ra, rb, ru = st.session_state.mc_res
            g1, g2 = st.columns([1.6, 1])
            with g1:
                fig = go.Figure()
                fig.add_trace(go.Histogram(x=ra, name="All at 8 AM", marker_color=GREY, opacity=0.9, xbins=dict(size=5)))
                fig.add_trace(go.Histogram(x=rb, name="Two waves", marker_color=TEAL, opacity=0.85, xbins=dict(size=5)))
                fig.update_layout(barmode="overlay", height=280, margin=dict(l=10, r=10, t=10, b=10),
                                  xaxis_title="Buyers turned away in a day", yaxis_title="Days",
                                  plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", legend=dict(orientation="h", y=1.12))
                st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
            with g2:
                st.metric("Average turned away, all at 8 AM", f"{ra.mean():.0f}")
                st.metric("Average turned away, two waves", f"{rb.mean():.0f}", f"{rb.mean() - ra.mean():.0f} buyers", delta_color="inverse")
                wa, wb = (ra - ru).mean(), (rb - ru).mean()
                st.metric("Lost only because phones sat in the wrong store", f"{wa:.0f} → {wb:.0f}",
                          f"{(1 - wb / wa) * 100:.0f}% fewer", delta_color="normal")
                st.metric("Days the waves did better or equal", f"{(rb <= ra).mean() * 100:.0f}%")

    with st.container(border=True):
        st.markdown('<div class="h">Where the 50 come from, cheapest first</div>', unsafe_allow_html=True)
        short = st.slider("Confirmed orders still short at the noon call", 0, 50, 20, key="short")
        held = st.toggle("Supplier releases the held batch today", value=False, key="heldrel")
        dc = st.slider("Phones a nearby DC can spare", 0, 50, 15, key="dc")
        rem = short
        from_held = rem if held else 0
        rem -= from_held
        from_dc = min(rem, dc)
        rem -= from_dc
        prem = rem
        cost = prem * 1000
        l1, l2, l3, l4 = st.columns(4)
        l1.metric("Held batch", from_held, "no premium", delta_color="off")
        l2.metric("Nearby DC", from_dc, "freight only", delta_color="off")
        l3.metric("Premium stock", prem, "up to ₹1,000 each", delta_color="off")
        l4.metric("Premium spend", f"₹{cost:,}", "cap ₹50,000", delta_color="off")
        st.progress(min(cost / 50000, 1.0), text=f"Share of the ₹50,000 cap used: {cost / 500:.0f}%")

# ================================================================= TAB 3
STOPS = [("Factory dock", "10:00 PM"), ("Checkpoint", "1:24 AM"), ("Warehouse door", "5:12 AM"), ("Stock system", "6:00 AM"), ("Launch", "8:00 AM")]

with t3:
    file_key = st.session_state.deal.get(st.session_state.card) if st.session_state.card else "never"
    sc3 = SCEN[file_key]
    catch_i = 0 if sc3["catch"] == "dock" else 1
    st.markdown(f'<div class="mut">Replaying the night of file <b>{st.session_state.card or "A"}</b> ({sc3["name"].lower() if st.session_state.card else "example"}). Same truck, same gap, two ways of working.</div>', unsafe_allow_html=True)

    speed = st.button("▶ Replay the night", type="primary", key="replay")
    lanes = st.empty()

    def draw(step):
        with lanes.container():
            for lane in ("today", "ours"):
                with st.container(border=True):
                    if lane == "today":
                        st.markdown('<div class="h">Today: each document copies the one before</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="h">Our design: the count writes the document, two signatures, four-way match</div>', unsafe_allow_html=True)
                    cols = st.columns(5)
                    for i, (stop, tm) in enumerate(STOPS):
                        reached = i <= step
                        if lane == "today":
                            if i == 4 and reached:
                                body, bc, bg = "<b>Gap found</b><br>50 phones short", RED, "#FBEDEC"
                            elif i == 0:
                                body, bc, bg = "Manifest <b>500</b><br>copied from plan", GREY, "#FFFFFF"
                            elif i == 1:
                                body, bc, bg = "Count <b>450</b><br>not compared", GREY, "#FFFFFF"
                            elif i == 2:
                                body, bc, bg = "Sheet <b>450</b><br>not compared", GREY, "#FFFFFF"
                            elif i == 3:
                                body, bc, bg = "System <b>500</b><br>auto-received", GREY, "#FFFFFF"
                            else:
                                body, bc, bg = "…", GREY, "#FFFFFF"
                        else:
                            if i < catch_i:
                                body, bc, bg = "Scan matches<br>plan · signed ✓", TEAL, PALE
                            elif i == catch_i:
                                what = "Dock scan <b>450</b> vs plan 500" if catch_i == 0 else "Seal and count <b>450</b> vs manifest 500"
                                body, bc, bg = f"{what}<br><b>Load can't close</b>", RED, "#FBEDEC"
                            elif i == 4:
                                body, bc, bg = "<b>Launch on 450</b><br>stores told early", TEAL, PALE
                            else:
                                body, bc, bg = "Owner already<br>tracing the 50", AMBER, "#FBF1DE"
                        if not reached:
                            bc, bg, body = GREY, "#FFFFFF", "<span style='color:#9AA6B1'>waiting</span>"
                        cols[i].markdown(f'<div class="node" style="border-color:{bc};background:{bg}"><b>{stop}</b><br><span class="mut">{tm}</span><br>{body}</div>', unsafe_allow_html=True)
            r1, r2, r3 = st.columns(3)
            if step >= 4:
                caught = STOPS[catch_i][1]
                hrs = "about 10 hours" if catch_i == 0 else "about 6.5 hours"
                r1.metric("Gap found today", "8:00 AM", "launch morning", delta_color="off")
                r2.metric("Gap found with our controls", caught, f"{hrs} earlier")
                r3.metric("Named owner alerted within", "15 min", "four-way match", delta_color="off")
            elif step >= catch_i:
                st.markdown(f'<div class="alert"><b>Alert {STOPS[catch_i][1]}:</b> load does not match. Named owner paged, truck and dock records kept as they are.</div>', unsafe_allow_html=True)

    if speed:
        for s in range(5):
            draw(s)
            time.sleep(0.9)
    else:
        draw(4)

st.markdown('<div class="mut" style="text-align:center;margin-top:12px">Team ARTHA · Sri Venkateswara College, University of Delhi · Demo with simulated data. Stores, demand and IMEIs are made up for the demo.</div>', unsafe_allow_html=True)
