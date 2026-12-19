import random
import time

import numpy as np
import streamlit as st

st.set_page_config(page_title="Blackout Room | Team ARTHA", page_icon="📦", layout="wide")

NAVY, TEAL, LIGHT, PALE = "#0F2B46", "#1C9AA3", "#8FCFD5", "#EAF5F6"
RED, PALE_RED, AMBER, PALE_AMB, GREY = "#D64545", "#FBEDEC", "#E3A33B", "#FBF1DE", "#D5DDE3"


def html(s):
    """Render HTML. Lines are joined so Markdown never treats indentation as code."""
    st.markdown(" ".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)


html(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600;700&display=swap');
.stApp {{ background:#FFFFFF; }}
html, body, p, li, label, span, div {{ font-family:'Open Sans',sans-serif; color:#000000; }}
.block-container {{ padding-top:1rem; max-width:1300px; }}
header[data-testid="stHeader"] {{ background:#FFFFFF; }}
.topbar {{ background:{NAVY}; border-radius:16px; padding:16px 26px; margin-bottom:10px; display:flex; justify-content:space-between; align-items:center; }}
.brand {{ font-family:'Montserrat'; font-weight:800; font-size:28px; color:#FFFFFF; letter-spacing:1px; }}
.brand span {{ color:{LIGHT}; }}
.tsub {{ color:#DCEFF1; font-size:14px; }}
.tpill {{ background:{TEAL}; color:#FFFFFF; padding:7px 16px; border-radius:20px; font-weight:700; font-size:13px; }}
div[data-testid="stVerticalBlockBorderWrapper"] {{ border:1.5px solid {LIGHT} !important; border-radius:16px !important; box-shadow:0 4px 14px rgba(15,43,70,.07); }}
.stButton > button {{ border-radius:12px; border:2px solid {TEAL}; color:{NAVY}; font-weight:700; background:#FFFFFF; }}
.stButton > button:hover {{ background:{TEAL}; color:#FFFFFF; }}
.stButton > button[kind="primary"] {{ background:{TEAL}; color:#FFFFFF; font-size:17px; padding:.6rem 1.2rem; }}
.stTabs [data-baseweb="tab"] {{ font-family:'Montserrat'; font-weight:700; font-size:17px; padding:10px 22px; background:{PALE}; border-radius:12px 12px 0 0; }}
.stTabs [aria-selected="true"] {{ background:{NAVY} !important; }}
.stTabs [aria-selected="true"] p {{ color:#FFFFFF !important; }}
.h {{ font-family:'Montserrat'; font-weight:800; font-size:19px; color:{NAVY}; margin:2px 0 8px 0; }}
.mut {{ color:#4A5A68; font-size:14px; }}
.big {{ font-family:'Montserrat'; font-weight:800; font-size:34px; color:{NAVY}; line-height:1.1; }}
.kpi {{ background:{PALE}; border-radius:14px; padding:12px 16px; text-align:center; }}
.kpi .lab {{ font-size:13px; font-weight:700; color:{NAVY}; }}
.steps {{ display:flex; gap:8px; margin:6px 0 12px 0; }}
.stp {{ flex:1; border-radius:12px; padding:9px 10px; text-align:center; font-weight:700; font-size:14px; background:#F3F6F8; color:#8A97A3; border:2px solid #F3F6F8; }}
.stp.done {{ background:{PALE}; color:{NAVY}; border-color:{LIGHT}; }}
.stp.now {{ background:{TEAL}; color:#FFFFFF; border-color:{TEAL}; }}
.file {{ border-radius:14px; padding:14px 8px; text-align:center; background:{NAVY}; }}
.file b {{ font-family:'Montserrat'; font-size:20px; color:#FFFFFF; }}
.file div {{ color:#CFE6E9; font-size:13px; }}
.cartons {{ display:grid; grid-template-columns:repeat(5,1fr); gap:10px; }}
.carton {{ border:2px solid {GREY}; border-radius:12px; padding:8px 8px 10px 8px; background:#FFFFFF; }}
.carton .ct {{ display:flex; justify-content:space-between; font-size:13px; font-weight:700; color:{NAVY}; margin-bottom:6px; }}
.pips {{ display:grid; grid-template-columns:repeat(10,1fr); gap:3px; }}
.pip {{ height:14px; border-radius:3px; background:{GREY}; }}
.road {{ position:relative; height:150px; margin:6px 10px 0 10px; }}
.rline {{ position:absolute; top:62px; left:3%; right:3%; height:10px; border-radius:6px; background:{LIGHT}; }}
.stop {{ position:absolute; top:46px; transform:translateX(-50%); text-align:center; width:96px; }}
.dot {{ width:40px; height:40px; border-radius:50%; margin:0 auto; background:#FFFFFF; border:3px solid {NAVY}; font-size:20px; line-height:34px; }}
.stop .nm {{ font-weight:700; font-size:13px; color:{NAVY}; margin-top:4px; }}
.stop .tm {{ font-size:12px; color:#4A5A68; }}
.halt {{ position:absolute; top:4px; transform:translateX(-50%); text-align:center; width:110px; }}
.halt .tag {{ display:inline-block; border-radius:10px; padding:3px 8px; font-size:12px; font-weight:700; }}
.verdict {{ border-radius:18px; padding:18px 22px; display:flex; gap:18px; align-items:center; }}
.verdict .ic {{ font-size:54px; }}
.verdict .vt {{ font-family:'Montserrat'; font-weight:800; font-size:28px; }}
.mx {{ display:grid; grid-template-columns:1.2fr 1fr 1fr; gap:6px; font-size:13px; }}
.mx div {{ border-radius:8px; padding:7px 8px; }}
.mh {{ background:{PALE}; font-weight:700; color:{NAVY}; text-align:center; }}
.mr {{ font-weight:700; color:{NAVY}; }}
.mc {{ border:2px solid {GREY}; color:#9AA6B1; }}
.store {{ border:2px solid {LIGHT}; border-radius:14px; padding:10px 12px; background:#FFFFFF; }}
.store .sn {{ display:flex; justify-content:space-between; font-weight:700; color:{NAVY}; font-size:14px; }}
.shelf {{ display:grid; grid-template-columns:repeat(15,1fr); gap:2px; margin:8px 0 6px 0; min-height:38px; align-content:start; }}
.ph {{ height:11px; border-radius:2px; background:{TEAL}; }}
.lost {{ display:flex; flex-wrap:wrap; gap:2px; min-height:12px; }}
.lp {{ width:9px; height:9px; border-radius:50%; background:{RED}; }}
.badge {{ display:inline-block; border-radius:10px; padding:2px 8px; font-size:12px; font-weight:700; }}
.lane {{ position:relative; height:170px; }}
.lroad {{ position:absolute; top:40px; left:4%; right:4%; height:14px; border-radius:7px; background:#E3E8EC; }}
.lnode {{ position:absolute; top:70px; transform:translateX(-50%); width:150px; border-radius:12px; padding:7px 6px; text-align:center; font-size:13px; border:2px solid {GREY}; background:#FFFFFF; }}
.lnode b {{ font-family:'Montserrat'; font-size:13px; color:{NAVY}; }}
.truck {{ position:absolute; top:4px; transform:translateX(-50%); font-size:38px; }}
.bar {{ height:34px; border-radius:10px; display:flex; align-items:center; padding-left:12px; color:#FFFFFF; font-weight:800; font-family:'Montserrat'; }}
</style>
""")

html(f"""
<div class="topbar"><div><div class="brand">BLACKOUT <span>ROOM</span></div>
<div class="tsub">Nexora launch day · 500 phones on paper, 450 on the dock · 60 minutes to act</div></div>
<div class="tpill">Team ARTHA · Supply Chain Showdown</div></div>
""")

# ------------------------------------------------------------------ the five hidden stories
HELD = 6  # carton B07, the batch the supplier says it held back
STORIES = {
    "never": dict(name="Never loaded", icon="🏭", pattern="held", halt="before", row=0, col=None, tone="ok",
                  where="The supplier kept carton B07 at the factory for packaging.",
                  proof="Supplier's batch-hold record", catch=0),
    "halt": dict(name="Taken at the halt", icon="🛑", pattern="other", halt="before", row=1, col=0, tone="bad",
                 where="A full carton left the truck during the 40-min off-route stop.",
                 proof="Truck seals and the gate log of that warehouse", catch=1),
    "dock": dict(name="Short-loaded at the dock", icon="📦", pattern="other", halt="after", row=1, col=1, tone="mid",
                 where="Only 9 cartons went on the truck. The halt came later, so it is cleared.",
                 proof="Loading tally and dock CCTV", catch=0),
    "road": dict(name="Opened on the road", icon="✂️", pattern="spread", halt="before", row=2, col=0, tone="bad",
                 where="A few phones were taken from every carton before the checkpoint.",
                 proof="Seals and box tape checked on arrival", catch=1),
    "dockopen": dict(name="Opened at the dock", icon="✂️", pattern="spread", halt="after", row=2, col=1, tone="mid",
                     where="A few phones were taken from every carton before loading.",
                     proof="Dock CCTV and the loading crew roster", catch=0),
}
TONE = {"ok": (TEAL, PALE), "bad": (RED, PALE_RED), "mid": (AMBER, PALE_AMB)}
FILES = ["A", "B", "C", "D", "E"]


def new_deal():
    keys = list(STORIES)
    random.shuffle(keys)
    st.session_state.deal = dict(zip(FILES, keys))
    st.session_state.file = None
    st.session_state.stage = 0


if "deal" not in st.session_state:
    new_deal()


def missing_set(key, seed):
    rng = random.Random(seed)
    p = STORIES[key]["pattern"]
    if p == "held":
        return set(range(HELD * 50, HELD * 50 + 50))
    if p == "other":
        b = rng.choice([i for i in range(10) if i != HELD])
        return set(range(b * 50, b * 50 + 50))
    out = set()
    for b in range(10):
        out |= set(rng.sample(range(b * 50, b * 50 + 50), 5))
    return out


def cartons_html(miss, scanned):
    out = '<div class="cartons">'
    for b in range(10):
        ids = range(b * 50, b * 50 + 50)
        gone = sum(1 for i in ids if i in miss)
        if not scanned:
            border, head = GREY, '<span style="color:#9AA6B1">?</span>'
        elif gone == 0:
            border, head = TEAL, f'<span style="color:{TEAL}">50/50 ✓</span>'
        elif gone == 50:
            border, head = RED, f'<span style="color:{RED}">all 50 missing</span>'
        else:
            border, head = AMBER, f'<span style="color:{AMBER}">{50 - gone}/50</span>'
        label = f"B{b + 1:02d}" + (" ⚑" if b == HELD else "")
        pips = "".join(
            f'<div class="pip" style="background:{(RED if i in miss else TEAL) if scanned else GREY}"></div>' for i in ids)
        out += f'<div class="carton" style="border-color:{border}"><div class="ct"><span>{label}</span>{head}</div><div class="pips">{pips}</div></div>'
    return out + "</div>"


STOPS = [(3, "🏭", "Factory", "10:00 PM"), (24, "💳", "Toll 1", "11:36 PM"), (50, "🚧", "Checkpoint", "1:24 AM · 450"),
         (73, "💳", "Toll 2", "3:00 AM"), (93, "🏬", "Warehouse", "5:12 AM · 450")]


def road_html(halt, shown):
    out = '<div class="road"><div class="rline"></div>'
    for x, ic, nm, tm in STOPS:
        out += f'<div class="stop" style="left:{x}%"><div class="dot">{ic}</div><div class="nm">{nm}</div><div class="tm">{tm}</div></div>'
    if shown:
        x, t = (37, "12:30 AM") if halt == "before" else (62, "2:15 AM")
        out += f'<div class="halt" style="left:{x}%"><span class="tag" style="background:{RED};color:#FFFFFF">🛑 halt {t}</span></div>'
    else:
        for x in (37, 62):
            out += f'<div class="halt" style="left:{x}%"><span class="tag" style="border:2px dashed {RED};color:{RED}">halt here?</span></div>'
    return out + "</div>"


def matrix_html(story):
    cells = [["Never loaded", "Never loaded"], ["Taken at the halt", "Short-loaded at the dock"],
             ["Opened on the road", "Opened at the dock"]]
    rows = ["The held carton is missing", "Another full carton is missing", "A few from every carton"]
    out = '<div class="mx"><div></div><div class="mh">Halt before checkpoint</div><div class="mh">Halt after checkpoint</div>'
    for r in range(3):
        out += f'<div class="mr">{rows[r]}</div>'
        for c in range(2):
            lit = story is not None and story["row"] == r and (story["col"] is None or story["col"] == c)
            if lit:
                col, bg = TONE[story["tone"]]
                out += f'<div class="mc" style="border:3px solid {col};background:{bg};color:#000;font-weight:700">{cells[r][c]}</div>'
            else:
                out += f'<div class="mc">{cells[r][c]}</div>'
    return out + "</div>"


def kpi(label, value, color=NAVY):
    return f'<div class="kpi"><div class="lab">{label}</div><div class="big" style="color:{color}">{value}</div></div>'


t1, t2, t3 = st.tabs(["🔍  Find the 50", "🏬  Save the launch", "🚚  Stop a repeat"])

# ================================================================== TAB 1
with t1:
    fcols = st.columns(6)
    for i, f in enumerate(FILES):
        with fcols[i]:
            on = st.session_state.file == f
            html(f'<div class="file" style="background:{TEAL if on else NAVY}"><b>📁 FILE {f}</b><div>{"open" if on else "sealed"}</div></div>')
            if st.button(f"Open {f}", key=f"file{f}", width="stretch"):
                st.session_state.file, st.session_state.stage = f, 0
                st.session_state.seed = random.randint(1, 99999)
                st.rerun()
    with fcols[5]:
        html(f'<div class="file" style="background:#FFFFFF;border:2px dashed {LIGHT}"><b style="color:{NAVY}">🔀 NEW</b><div style="color:{NAVY}">shuffle files</div></div>')
        if st.button("Shuffle", key="shuffle", width="stretch"):
            new_deal()
            st.rerun()

    f = st.session_state.file
    if f is None:
        html(f"""<div style="text-align:center;padding:40px 10px">
        <div style="font-size:56px">📁</div>
        <div class="h" style="font-size:24px">Each sealed file hides a different true story of the missing 50</div>
        <div class="mut" style="font-size:16px">All five start the same way: 500 on paper, 450 on the dock. Pick one, run our two tests, and see if they find the truth.</div>
        </div>""")
    else:
        story = STORIES[st.session_state.deal[f]]
        stage = st.session_state.stage
        miss = missing_set(st.session_state.deal[f], st.session_state.seed)
        names = ["① Scan the 450 boxes", "② Check the halt time", "③ Verdict"]
        html('<div class="steps">' + "".join(
            f'<div class="stp {"done" if i < stage else ("now" if i == stage else "")}">{n}</div>' for i, n in enumerate(names)) + "</div>")

        k = st.columns(4)
        clock = ["8:15", "8:25", "8:35", "8:50"][stage]
        with k[0]:
            html(kpi("CEO clock", f"{clock} AM"))
        with k[1]:
            html(kpi("On paper / on the dock", "500 / 450"))
        with k[2]:
            html(kpi("Phones found missing", "?" if stage == 0 else str(len(miss)), RED if stage else NAVY))
        with k[3]:
            html(kpi("People accused", "0", TEAL))

        a, b = st.columns([1.25, 1])
        with a:
            with st.container(border=True):
                html('<div class="h">📦 The 10 cartons, 50 phones each</div>')
                html(cartons_html(miss, stage >= 1))
                if stage == 0:
                    html('<div class="mut" style="margin-top:8px">⚑ = the carton the supplier says it held back. Grey = not checked yet. The scan compares each box\'s IMEI with the factory\'s list of 500.</div>')
                else:
                    bs = sorted({i // 50 for i in miss})
                    if len(bs) == 1 and bs[0] == HELD:
                        msg = "The missing 50 are exactly carton B07, the one the supplier said it held back."
                    elif len(bs) == 1:
                        msg = f"A full carton, B{bs[0] + 1:02d}, is missing. That is not the carton the supplier named."
                    else:
                        msg = "5 phones are missing from every carton. Someone opened the boxes."
                    html(f'<div style="margin-top:10px;font-weight:700;color:{NAVY}">🔎 {msg}</div>')
        with b:
            with st.container(border=True):
                html('<div class="h">🛣️ The night route</div>')
                html(road_html(story["halt"], stage >= 2))
                if stage < 2:
                    html('<div class="mut">The 40-min halt is on GPS, but when? FASTag toll times on the bank statement tell us.</div>')
                else:
                    w = "before" if story["halt"] == "before" else "after"
                    extra = "So the halt could explain the gap." if w == "before" else "The checkpoint already counted 450, so the halt can't explain the gap."
                    html(f'<div style="font-weight:700;color:{NAVY}">🕒 The halt came {w} the checkpoint. {extra}</div>')

        btn = {0: "▶  Scan the 450 boxes", 1: "▶  Pull FASTag and GPS times", 2: "▶  Read the verdict"}
        if stage < 3:
            if st.button(btn[stage], type="primary", key="next"):
                if stage == 0:
                    bar = st.progress(0, text="Scanning boxes…")
                    for p in range(0, 101, 10):
                        time.sleep(0.05)
                        bar.progress(p, text=f"Scanned {int(p * 4.5)} of 450 boxes")
                st.session_state.stage += 1
                st.rerun()
        else:
            col, bg = TONE[story["tone"]]
            v, m = st.columns([1.3, 1])
            with v:
                html(f"""<div class="verdict" style="background:{bg};border:3px solid {col}">
                <div class="ic">{story['icon']}</div><div>
                <div class="mut">Verdict by 8:50 AM</div>
                <div class="vt" style="color:{col}">{story['name']}</div>
                <div style="margin:4px 0">{story['where']}</div>
                <div>Proof to request: <b>{story['proof']}</b></div></div></div>""")
            with m:
                with st.container(border=True):
                    html('<div class="h" style="font-size:15px">How the two results combine</div>')
                    html(matrix_html(story))
            html(f'<div style="margin-top:10px;text-align:center;font-weight:700;color:{TEAL}">✅ File {f} truth: {story["name"]}. Found from records alone, nobody questioned. Try another file.</div>')

# ================================================================== TAB 2
HOURS = list(range(8, 21))
SHAPE = np.array([1.6, 1.3, 1.0, 0.9, 0.9, 0.8, 0.7, 0.7, 0.8, 0.9, 1.1, 1.2, 1.0])
SHAPE = SHAPE / SHAPE.sum()
MORNING = SHAPE[:5].sum()  # 8 AM to 1 PM


def run_day(seed, plan):
    """Simulate one launch day for 9 stores. Returns hourly snapshots and total demand."""
    rng = np.random.default_rng(seed)
    means = rng.gamma(9, 500 / 81, size=9)  # store sizes differ, about 500 buyers in all
    demand = np.array([rng.poisson(m * SHAPE) for m in means])
    stock = np.full(9, 50.0 if plan == "all" else 40.0)
    reserve = 0 if plan == "all" else 90
    sold, lost, wave2 = np.zeros(9), np.zeros(9), np.zeros(9)
    snaps = []
    for h_i, h in enumerate(HOURS):
        if plan == "waves" and h == 13:
            seen = sold + lost  # buyers who walked in by 1 PM
            need = np.maximum(seen * (1 - MORNING) / MORNING - stock, 0) + 0.01
            wave2 = np.floor(reserve * need / need.sum())
            for j in np.argsort(-need)[: int(reserve - wave2.sum())]:
                wave2[j] += 1
            stock += wave2
            reserve = 0
        d = demand[:, h_i]
        s = np.minimum(stock, d)
        sold += s
        stock -= s
        lost += d - s
        snaps.append(dict(hour=h, stock=stock.copy(), lost=lost.copy(), sold=sold.copy(), reserve=reserve, wave2=wave2.copy()))
    return snaps, demand.sum()


def stores_html(snap, plan):
    out = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px">'
    for j in range(9):
        on, lo = int(snap["stock"][j]), int(snap["lost"][j])
        badge = ""
        if plan == "waves" and snap["hour"] >= 13 and snap["wave2"][j] > 0:
            badge = f'<span class="badge" style="background:{PALE};color:{TEAL}">+{int(snap["wave2"][j])} wave 2</span>'
        border = RED if on == 0 and lo > 0 else LIGHT
        phones = "".join('<div class="ph"></div>' for _ in range(on))
        lost = "".join('<div class="lp"></div>' for _ in range(min(lo, 40)))
        out += f"""<div class="store" style="border-color:{border}"><div class="sn"><span>🏬 Store {j + 1}</span>{badge}</div>
        <div class="shelf">{phones}</div>
        <div style="display:flex;justify-content:space-between;font-size:12px"><span>📱 {on} on shelf</span>
        <span style="color:{RED};font-weight:700">{"😞 " + str(lo) + " left empty-handed" if lo else ""}</span></div>
        <div class="lost">{lost}</div></div>"""
    return out + "</div>"


def hlabel(h):
    return f"{(h % 12) or 12}:00 {'AM' if h < 12 else 'PM'}"


with t2:
    if "dayseed" not in st.session_state:
        st.session_state.dayseed = 44
    c1, c2, c3 = st.columns([1.4, 1.6, 1])
    with c1:
        plan_lab = st.radio("Plan", ["All 450 at 8 AM", "Our plan: 360 at 8 AM + 90 at 1 PM"], index=1,
                            key="plan", label_visibility="collapsed")
    plan = "all" if plan_lab.startswith("All") else "waves"
    with c2:
        hour = st.select_slider("Time of day", options=HOURS, value=20, format_func=hlabel, key="hour")
    with c3:
        play = st.button("▶  Play the day", type="primary", width="stretch", key="play")
        if st.button("🎲  New day", width="stretch", key="newday"):
            st.session_state.dayseed = random.randint(1, 99999)
            st.rerun()

    snaps, total_demand = run_day(st.session_state.dayseed, plan)
    lost_all = int(run_day(st.session_state.dayseed, "all")[0][-1]["lost"].sum())
    lost_wav = int(run_day(st.session_state.dayseed, "waves")[0][-1]["lost"].sum())
    cmp1, cmp2, cmp3 = st.columns([1, 1, 1])
    sel_all, sel_w = plan == "all", plan == "waves"
    with cmp1:
        html(f'<div class="kpi" style="background:#FFFFFF;border:2px solid {LIGHT}"><div class="lab">🛒 Buyers who came today</div><div class="big">{int(total_demand)}</div><div class="mut">we have 450 phones</div></div>')
    with cmp2:
        html(f'<div class="kpi" style="border:3px solid {"#9AA6B1" if sel_all else "transparent"}"><div class="lab">All 450 at 8 AM: left empty-handed</div><div class="big" style="color:{RED}">{lost_all}</div></div>')
    with cmp3:
        html(f'<div class="kpi" style="border:3px solid {TEAL if sel_w else "transparent"}"><div class="lab">Two waves: left empty-handed</div><div class="big" style="color:{TEAL}">{lost_wav}</div><div class="mut">{lost_all - lost_wav} more buyers served</div></div>')
    html('<div style="height:10px"></div>')
    view = st.empty()

    def draw(h):
        s = snaps[HOURS.index(h)]
        with view.container():
            k = st.columns(4)
            with k[0]:
                html(kpi("🕒 Time", hlabel(h)))
            with k[1]:
                html(kpi("🏭 Held at the DC", str(int(s["reserve"])) if plan == "waves" else "none"))
            with k[2]:
                html(kpi("📱 Sold so far", str(int(s["sold"].sum())), TEAL))
            with k[3]:
                html(kpi("😞 Left empty-handed", str(int(s["lost"].sum())), RED))
            html(stores_html(s, plan))

    if play:
        for h in HOURS:
            draw(h)
            time.sleep(0.45)
    else:
        draw(hour)

    with st.container(border=True):
        html('<div class="h">Is it luck? The same test over 200 launch days</div>')
        if "mc2" not in st.session_state:
            A, B, U = [], [], []
            for s in range(200):
                a, dem = run_day(5000 + s, "all")
                bb, _ = run_day(5000 + s, "waves")
                A.append(a[-1]["lost"].sum())
                B.append(bb[-1]["lost"].sum())
                U.append(max(0, dem - 450))
            st.session_state.mc2 = (np.array(A), np.array(B), np.array(U))
        A, B, U = st.session_state.mc2
        wa, wb = (A - U).mean(), (B - U).mean()
        mx = max(wa, wb)
        x1, x2 = st.columns([1.6, 1])
        with x1:
            html(f"""<div class="mut" style="margin-bottom:6px">Buyers turned away only because phones were sitting in the wrong store (average per day)</div>
            <div class="bar" style="width:{wa / mx * 100:.0f}%;background:#9AA6B1">All at 8 AM · {wa:.0f}</div>
            <div style="height:8px"></div>
            <div class="bar" style="width:{max(wb / mx * 100, 18):.0f}%;background:{TEAL}">Two waves · {wb:.0f}</div>""")
        with x2:
            html(kpi("Fewer buyers lost to wrong placement", f"{(1 - wb / wa) * 100:.0f}%", TEAL))
            html(f'<div class="mut" style="text-align:center;margin-top:6px">Waves did as well or better on {(B <= A).mean() * 100:.0f}% of days. Some loss is unavoidable, since buyers want about 500 and we have 450.</div>')

    with st.container(border=True):
        html('<div class="h">The noon call: where the missing 50 come from, cheapest first</div>')
        n1, n2 = st.columns([1, 2])
        with n1:
            short = st.slider("Confirmed orders still short at noon", 0, 50, 25, key="short")
            held = st.toggle("Supplier releases carton B07 today", value=False, key="held")
        rem = short
        h_ = rem if held else 0
        rem -= h_
        d_ = min(rem, 15)
        rem -= d_
        p_ = rem
        with n2:
            q = st.columns(3)
            for col, (ic, nm, n, cost) in zip(q, [("🏭", "Held carton", h_, "free"), ("🏬", "Nearby DC (15 spare)", d_, "freight only"),
                                                    ("💰", "Premium stock", p_, f"₹{p_ * 1000:,}")]):
                with col:
                    html(f'<div class="kpi"><div style="font-size:28px">{ic}</div><div class="lab">{nm}</div><div class="big">{n}</div><div class="mut">{cost}</div></div>')
            used = p_ * 1000 / 50000
            html(f"""<div class="mut" style="margin-top:10px">Premium spend against the ₹50,000 cap (₹1,000 a phone at most)</div>
            <div style="background:#EEF2F5;border-radius:10px;height:22px"><div style="width:{used * 100:.0f}%;min-width:2%;height:22px;border-radius:10px;background:{RED if used > .7 else TEAL}"></div></div>""")

# ================================================================== TAB 3
NODES = [(8, "Factory dock", "10:00 PM"), (29, "Checkpoint", "1:24 AM"), (50, "Warehouse door", "5:12 AM"),
         (71, "Stock system", "6:00 AM"), (92, "Launch", "8:00 AM")]

with t3:
    fkey = st.session_state.deal.get(st.session_state.file) if st.session_state.file else "dock"
    sto = STORIES[fkey]
    ci = sto["catch"]
    src = f", from file {st.session_state.file}" if st.session_state.file else ""
    html(f'<div class="mut" style="font-size:15px">Same truck, same missing 50 ({sto["name"].lower()}{src}). Two ways of running the night.</div>')
    go_btn = st.button("▶  Replay the night", type="primary", key="replay")
    box = st.empty()

    def lane(step, ours):
        truck_x = NODES[min(step, 4)][0]
        out = f'<div class="lane"><div class="lroad"></div><div class="truck" style="left:{truck_x}%">🚚</div>'
        for i, (nx, nm, tm) in enumerate(NODES):
            if i > step:
                body, bc, bg = '<span style="color:#9AA6B1">waiting</span>', GREY, "#FFFFFF"
            elif not ours:
                body, bc, bg = [("Manifest says 500<br>(copied from plan)", GREY, "#FFFFFF"),
                                ("Counted 450<br>nobody compares", GREY, "#FFFFFF"),
                                ("Counted 450<br>nobody compares", GREY, "#FFFFFF"),
                                ("Says 500<br>(auto-received)", GREY, "#FFFFFF"),
                                ("🚨 <b>50 phones short</b><br>found at launch", RED, PALE_RED)][i]
            elif i < ci:
                body, bc, bg = "✅ Count matches<br>two signatures", TEAL, PALE
            elif i == ci:
                body, bc, bg = "🚨 <b>450 ≠ 500</b><br>load can't close", RED, PALE_RED
            elif i == 4:
                body, bc, bg = "✅ <b>Launch on 450</b><br>stores told early", TEAL, PALE
            else:
                body, bc, bg = "👤 Owner already<br>tracing the 50", AMBER, PALE_AMB
            out += f'<div class="lnode" style="left:{nx}%;border-color:{bc};background:{bg}"><b>{nm}</b><div class="mut">{tm}</div>{body}</div>'
        return out + "</div>"

    def draw3(step):
        with box.container():
            with st.container(border=True):
                html('<div class="h">😓 Today: each document copies the one before</div>')
                html(lane(step, False))
            with st.container(border=True):
                html('<div class="h">💡 Our design: the count writes the document</div>')
                html(lane(step, True))
            if step >= 4:
                k = st.columns(3)
                hrs = "about 10 hours" if ci == 0 else "about 6.5 hours"
                with k[0]:
                    html(kpi("Gap found today", "8:00 AM", RED))
                with k[1]:
                    html(kpi(f"With our controls ({hrs} earlier)", NODES[ci][2], TEAL))
                with k[2]:
                    html(kpi("Named owner alerted within", "15 min", NAVY))

    if go_btn:
        for s in range(5):
            draw3(s)
            time.sleep(1.0)
    else:
        draw3(4)

html('<div class="mut" style="text-align:center;margin-top:14px">Team ARTHA · Sri Venkateswara College, University of Delhi · Demo uses simulated stores, demand, IMEIs and toll times.</div>')
