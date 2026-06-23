import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# =====================================================================
# KONFIGURASI HALAMAN
# =====================================================================
st.set_page_config(
    page_title="Profit Policy Simulator",
    layout="wide",
    initial_sidebar_state="auto",
)

# =====================================================================
# CUSTOM CSS — tipografi & palet warna yang rapi, tanpa ikon emoji
# =====================================================================
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

        :root {
            --primary: #00288e;
            --primary-soft: #eaedfa;
            --on-primary: #ffffff;
            --background: #f7f8fc;
            --surface: #ffffff;
            --on-surface: #14213d;
            --on-surface-muted: #5b6472;
            --outline: #e1e4ea;
            --success: #1a7f4f;
            --success-soft: #e7f5ee;
            --danger: #ba1a1a;
            --warning-text: #8a6100;
            --warning-bg: #fff7e2;
            --warning-border: #f3dca0;
        }

        /* Sembunyikan tombol collapse bawaan tapi tetap bisa diklik JS */
        [data-testid="stSidebarCollapseButton"] {
            opacity: 0 !important;
            pointer-events: none !important;
            position: fixed !important;
            width: 0 !important;
            height: 0 !important;
            overflow: hidden !important;
        }
        #MainMenu, footer, header { display: none !important; }

        /* Hapus semua padding/margin wrapper Streamlit di area utama */
        .main .block-container {
            padding-top: 1.5rem !important;
            padding-bottom: 1rem !important;
        }
        /* Streamlit v1.3x+ inject margin-top di elemen stMainBlockContainer */
        [data-testid="stMainBlockContainer"],
        .st-emotion-cache-zy6yx3 {
            padding-top: 1.5rem !important;
        }

        /* ================= SIDEBAR ================= */
        section[data-testid="stSidebar"] {
            background-color: var(--surface);
            border-right: 1px solid var(--outline);
        }
        section[data-testid="stSidebar"] .block-container { padding-top: 1.75rem; }

        .brand {
            font-size: 13px;
            font-weight: 700;
            color: var(--on-surface);
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }
        .sidebar-divider {
            border: none;
            border-top: 1px solid var(--outline);
            margin: 16px 0 20px 0;
        }
        .panel-eyebrow {
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            color: var(--on-surface);
            margin-bottom: 2px;
        }
        .panel-caption {
            font-size: 12.5px;
            color: var(--on-surface-muted);
            margin-bottom: 20px;
        }

        section[data-testid="stSidebar"] .stSlider label p {
            color: var(--on-surface-muted) !important;
            font-weight: 600;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        /* Knop (thumb) slider */
        div[role="slider"] {
            background-color: var(--surface) !important;
            border: 2px solid var(--primary) !important;
        }
        /* Track terisi (progress) pada slider — selector presisi:
           hanya elemen dgn inline background-color di dalam komponen
           slider, sehingga label min/maks tidak ikut tertimpa. */
        div[data-baseweb="slider"] div[style*="background-color"] {
            background-color: var(--primary) !important;
        }
        /* Label angka MIN & MAKS pada slider */
        div[data-testid="stSliderTickBarMin"],
        div[data-testid="stSliderTickBarMax"],
        div[data-testid^="stTickBar"] {
            background-color: var(--primary-soft) !important;
            color: var(--on-surface) !important;
            font-weight: 600;
            border-radius: 6px;
            padding: 1px 6px;
        }
        /* Angka yang mengambang di atas knop saat slider digeser */
        div[data-testid="stThumbValue"] {
            background-color: var(--primary-soft) !important;
            color: var(--on-surface) !important;
            font-weight: 700;
            border: 1px solid var(--outline);
        }

        .hint-box {
            font-size: 12.5px;
            line-height: 1.5;
            color: var(--warning-text);
            background-color: var(--warning-bg);
            border-left: 3px solid var(--warning-border);
            border-radius: 6px;
            padding: 9px 12px;
            margin-top: 16px;
        }

        /* ================= TOMBOL ================= */
        .stButton > button {
            background-color: var(--primary);
            color: #ffffff !important;
            border-radius: 8px;
            font-weight: 600;
            font-size: 14px;
            border: none;
            padding: 0.55rem 1rem;
            transition: background-color 0.15s ease;
        }
        .stButton > button:hover {
            background-color: #001f73;
            color: #ffffff !important;
        }
        .stButton > button p,
        .stButton > button span,
        .stButton > button div,
        .stButton > button * {
            font-weight: 600 !important;
            color: #ffffff !important;
        }
        /* Override khusus Streamlit yang kadang inject warna teks gelap pada tombol */
        [data-testid="stSidebar"] .stButton > button,
        [data-testid="stSidebar"] .stButton > button p {
            color: #ffffff !important;
        }
        /* Tombol toggle sidebar — tampil lebih kecil & subtle */
        [data-testid="stMainBlockContainer"] > div:first-child .stButton > button {
            background-color: var(--surface) !important;
            color: var(--on-surface-muted) !important;
            border: 1px solid var(--outline) !important;
            font-size: 12px !important;
            font-weight: 600 !important;
            padding: 0.3rem 0.75rem !important;
        }
        [data-testid="stMainBlockContainer"] > div:first-child .stButton > button *{
            color: var(--on-surface-muted) !important;
        }
        [data-testid="stMainBlockContainer"] > div:first-child .stButton > button:hover {
            background-color: var(--primary-soft) !important;
            color: var(--primary) !important;
            border-color: var(--primary) !important;
        }
        [data-testid="stMainBlockContainer"] > div:first-child .stButton > button:hover * {
            color: var(--primary) !important;
        }

        /* ================= HEADER HALAMAN ================= */
        .page-title {
            font-size: 25px;
            font-weight: 700;
            color: var(--on-surface);
            letter-spacing: -0.01em;
        }
        .page-subtitle {
            font-size: 14px;
            color: var(--on-surface-muted);
            margin-top: 2px;
        }

        /* ================= CARD ================= */
        .panel {
            background-color: var(--surface);
            border: 1px solid var(--outline);
            border-radius: 12px;
            padding: 22px 24px;
        }
        .card-eyebrow {
            font-size: 11.5px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--on-surface-muted);
            margin-bottom: 10px;
        }
        .metric-value {
            font-size: 32px;
            font-weight: 700;
            letter-spacing: -0.01em;
            color: var(--on-surface);
            font-variant-numeric: tabular-nums;
        }
        .metric-delta {
            font-size: 13px;
            font-weight: 600;
            margin-top: 4px;
        }
        .delta-up { color: var(--success); }
        .delta-down { color: var(--danger); }

        .status-row { margin-top: 14px; }
        .status-dot {
            display: inline-block;
            width: 7px;
            height: 7px;
            border-radius: 50%;
            margin-right: 7px;
            vertical-align: middle;
        }
        .dot-active { background-color: var(--success); }
        .dot-pending { background-color: #c98a00; }
        .status-text {
            font-size: 12.5px;
            font-weight: 600;
            vertical-align: middle;
        }
        .status-active { color: var(--success); }
        .status-pending { color: var(--warning-text); }

        .info-panel {
            border-left: 3px solid var(--primary);
            display: flex;
            align-items: center;
        }
        .info-panel p {
            font-size: 14.5px;
            line-height: 1.65;
            color: var(--on-surface-muted);
            margin: 0;
        }
        .info-panel b { color: var(--on-surface); font-weight: 600; }

        /* ================= EXPANDER / TEKS BAWAAN STREAMLIT ================= */
        [data-testid="stExpander"] {
            background-color: var(--surface) !important;
            border: 1px solid var(--outline) !important;
            border-radius: 12px !important;
        }
        [data-testid="stExpander"] summary,
        [data-testid="stExpander"] summary span,
        [data-testid="stExpander"] summary p {
            color: var(--on-surface) !important;
            font-weight: 600 !important;
            font-size: 14px !important;
        }
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] strong,
        [data-testid="stMarkdownContainer"] li {
            color: var(--on-surface) !important;
        }
        [data-testid="stCaptionContainer"] p,
        [data-testid="stCaptionContainer"] span {
            color: #3d5068 !important;
            font-size: 12.5px !important;
        }
        [data-testid="stExpander"] .katex,
        [data-testid="stExpander"] .katex * {
            color: #3d5068 !important;
        }
        .calc-heading {
            font-size: 13px;
            font-weight: 700;
            color: var(--on-surface);
            margin-bottom: 1px;
        }
        .calc-subtext {
            font-size: 12px;
            color: var(--on-surface-muted);
            margin-bottom: 6px;
        }

        /* ================= CHART ================= */
        .chart-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 26px; }
        .chart-title { font-size: 15px; font-weight: 700; color: var(--on-surface); }
        .chart-subtitle { font-size: 12.5px; color: var(--on-surface-muted); margin-top: 1px; }
        .legend-item { display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--on-surface-muted); }
        .legend-dot { width: 9px; height: 9px; border-radius: 2px; }

        .bars-wrap {
            display: flex;
            align-items: flex-end;
            justify-content: center;
            gap: 64px;
            height: 270px;
            padding-bottom: 10px;
            border-bottom: 1px solid var(--outline);
        }
        .bar-col { display: flex; flex-direction: column; align-items: center; }
        .bar {
            width: 84px;
            border-radius: 6px 6px 0 0;
            position: relative;
        }
        .bar-baseline { background-color: #d7dbe6; }
        .bar-intervensi { background-color: var(--primary); }
        .bar-value {
            position: absolute;
            top: -26px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 12px;
            font-weight: 600;
            color: var(--on-surface);
            white-space: nowrap;
        }
        .bar-label { margin-top: 12px; font-size: 12.5px; font-weight: 600; color: var(--on-surface-muted); }
        .bar-label-active { color: var(--primary); }

        .footer-meta {
            text-align: center;
            color: var(--on-surface-muted);
            margin-top: 28px;
            font-size: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================================
# LANGKAH 1: Persiapan Model dan Baseline
# =====================================================================
@st.cache_resource
def train_model():
    # Fitur: [Iklan (Juta), Diskon (%)]
    X_train = np.array([[5, 10], [10, 20], [15, 5], [20, 25], [25, 15]])
    # Target: Keuntungan (Juta)
    y_train = np.array([50, 80, 110, 90, 150])
    return LinearRegression().fit(X_train, y_train)

model = train_model()

# Kondisi saat ini (baseline): Iklan 10 Juta, Diskon 10%
baseline_input = np.array([[10, 10]])
baseline_pred = model.predict(baseline_input)[0]

# =====================================================================
# LANGKAH 2: Logika Simulator (Analisis What-If)
# =====================================================================
def run_simulation(new_iklan, new_diskon):
    intervention_input = np.array([[new_iklan, new_diskon]])
    prediction = model.predict(intervention_input)[0]
    delta_y = prediction - baseline_pred
    return prediction, delta_y

# =====================================================================
# STATE — hasil simulasi hanya diperbarui saat tombol ditekan,
# bukan setiap kali slider digeser
# =====================================================================
if "sim_iklan" not in st.session_state:
    pred0, delta0 = run_simulation(10, 10)
    st.session_state.sim_iklan = 10
    st.session_state.sim_diskon = 10
    st.session_state.sim_pred = pred0
    st.session_state.sim_delta = delta0

if "sidebar_open" not in st.session_state:
    st.session_state.sidebar_open = True

# =====================================================================
# SIDEBAR — Tuas Kebijakan (Intervensi)
# =====================================================================
with st.sidebar:
    st.markdown('<div class="brand">Profit Policy Simulator</div>', unsafe_allow_html=True)
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="panel-eyebrow">Tuas Kebijakan (Intervensi)</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel-caption">Atur parameter, lalu jalankan simulasi.</div>', unsafe_allow_html=True)

    iklan_slider = st.slider("Anggaran Iklan (Juta)", 0, 50, st.session_state.sim_iklan, key="iklan_input")
    diskon_slider = st.slider("Besaran Diskon (%)", 0, 50, st.session_state.sim_diskon, key="diskon_input")

    is_dirty = (iklan_slider != st.session_state.sim_iklan) or (diskon_slider != st.session_state.sim_diskon)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    run_clicked = st.button("Run Simulation", use_container_width=True)

    if run_clicked:
        pred, delta = run_simulation(iklan_slider, diskon_slider)
        st.session_state.sim_iklan = iklan_slider
        st.session_state.sim_diskon = diskon_slider
        st.session_state.sim_pred = pred
        st.session_state.sim_delta = delta
        st.toast("Simulasi berhasil dijalankan.")
        is_dirty = False

    if is_dirty:
        st.markdown(
            '<div class="hint-box">Slider sudah diubah. Tekan <b>Run Simulation</b> untuk memperbarui hasil.</div>',
            unsafe_allow_html=True,
        )

# =====================================================================
# Ambil hasil simulasi terakhir yang sudah dijalankan (dari session_state)
# =====================================================================
hasil_pred = st.session_state.sim_pred
delta = st.session_state.sim_delta
applied_iklan = st.session_state.sim_iklan
applied_diskon = st.session_state.sim_diskon

# =====================================================================
# MAIN — Tombol Toggle Sidebar (via components.html agar tidak ikut re-render)
# =====================================================================
import streamlit.components.v1 as components
components.html(
    """
    <style>
        body { margin: 0; padding: 0; background: transparent; }
        button {
            background: #ffffff;
            color: #5b6472;
            border: 1px solid #e1e4ea;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 600;
            padding: 5px 14px;
            cursor: pointer;
            font-family: 'Inter', sans-serif;
            transition: all 0.15s ease;
        }
        button:hover {
            background: #eaedfa;
            color: #00288e;
            border-color: #00288e;
        }
    </style>
    <button onclick="toggleSidebar()">&#171; Tutup / Buka Panel</button>
    <script>
        function toggleSidebar() {
            const btn = window.parent.document.querySelector('[data-testid="stSidebarCollapseButton"] button');
            if (btn) btn.click();
        }
    </script>
    """,
    height=40,
)

# =====================================================================
# MAIN — Header Halaman
# =====================================================================
st.markdown(
    """
    <div style="margin-bottom:24px;">
        <div class="page-title">Simulator Kebijakan Keuntungan Toko</div>
        <div class="page-subtitle">Atur parameter di sidebar, lalu tekan Run Simulation untuk menguji skenario "what-if".</div>
    </div>
    """,
    unsafe_allow_html=True,
)

delta_class = "delta-up" if delta >= 0 else "delta-down"
delta_sign = "+" if delta >= 0 else ""
dot_class = "dot-pending" if is_dirty else "dot-active"
status_class = "status-pending" if is_dirty else "status-active"
status_text = "Belum Diperbarui" if is_dirty else "Skenario Aktif"

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f"""
        <div class="panel">
            <div class="card-eyebrow">Prediksi Keuntungan</div>
            <div class="metric-value">Rp {hasil_pred:.2f} Jt</div>
            <div class="metric-delta {delta_class}">{delta_sign}{delta:.2f} Jt dibanding baseline</div>
            <div class="status-row">
                <span class="status-dot {dot_class}"></span><span class="status-text {status_class}">{status_text}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"""
        <div class="panel info-panel">
            <p>
                Skenario dengan Iklan <b>Rp{applied_iklan} Jt</b> dan Diskon <b>{applied_diskon}%</b>
                menghasilkan perubahan sebesar <b>{delta:.2f} Juta</b> dibandingkan kondisi baseline
                (Iklan Rp10 Jt, Diskon 10%).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# =====================================================================
# RINCIAN PERHITUNGAN — langkah matematis model regresi
# untuk skenario Baseline maupun Intervensi
# =====================================================================
b0 = model.intercept_
b1, b2 = model.coef_  # b1 = koefisien Iklan, b2 = koefisien Diskon

st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
with st.expander("Rincian Perhitungan (Model Regresi Linear)", expanded=False):
    st.markdown("**Persamaan model hasil training (`LinearRegression`):**")
    st.latex(
        rf"\text{{Keuntungan}} = {b0:.4f} \;+\; ({b1:.4f} \times \text{{Iklan}}) \;+\; ({b2:.4f} \times \text{{Diskon}})"
    )
    st.caption(f"Intercept (b0) = {b0:.4f}   |   Koef. Iklan (b1) = {b1:.4f}   |   Koef. Diskon (b2) = {b2:.4f}")

    st.markdown("---")
    calc_col1, calc_col2 = st.columns(2)

    with calc_col1:
        st.markdown('<div class="calc-heading">Baseline</div>', unsafe_allow_html=True)
        st.markdown('<div class="calc-subtext">Iklan = 10 Jt, Diskon = 10%</div>', unsafe_allow_html=True)
        st.latex(
            rf"""
            \begin{{aligned}}
            \text{{Keuntungan}} &= {b0:.4f} + ({b1:.4f}\times 10) + ({b2:.4f}\times 10) \\
            &= {b0:.4f} + {b1*10:.4f} + {b2*10:.4f} \\
            &= {baseline_pred:.4f} \text{{ Juta}}
            \end{{aligned}}
            """
        )

    with calc_col2:
        st.markdown('<div class="calc-heading">Skenario Saat Ini</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="calc-subtext">Iklan = {applied_iklan} Jt, Diskon = {applied_diskon}%</div>',
            unsafe_allow_html=True,
        )
        st.latex(
            rf"""
            \begin{{aligned}}
            \text{{Keuntungan}} &= {b0:.4f} + ({b1:.4f}\times {applied_iklan}) + ({b2:.4f}\times {applied_diskon}) \\
            &= {b0:.4f} + {b1*applied_iklan:.4f} + {b2*applied_diskon:.4f} \\
            &= {hasil_pred:.4f} \text{{ Juta}}
            \end{{aligned}}
            """
        )

    st.markdown("---")
    st.markdown(
        f"**Selisih:**  {hasil_pred:.4f}  −  {baseline_pred:.4f}  =  **{delta:.4f} Juta**"
    )

# =====================================================================
# VISUALISASI — Perbandingan Baseline vs Intervensi (hasil terakhir)
# =====================================================================
# Tinggi bar dihitung dalam PIKSEL absolut (bukan persen) agar pasti
# punya acuan tinggi yang valid di CSS.
CHART_MAX_PX = 210
max_val = max(baseline_pred, hasil_pred, 1)
scale = CHART_MAX_PX / (max_val * 1.15)
base_height_px = max(16, baseline_pred * scale)
hasil_height_px = max(16, hasil_pred * scale)

st.markdown(
    f"""
    <div class="panel">
        <div class="chart-header">
            <div>
                <div class="chart-title">Perbandingan Keuntungan</div>
                <div class="chart-subtitle">Baseline vs Intervensi — hasil simulasi terakhir</div>
            </div>
            <div style="display:flex;gap:16px;">
                <div class="legend-item"><div class="legend-dot" style="background:#d7dbe6;"></div>Baseline</div>
                <div class="legend-item"><div class="legend-dot" style="background:#00288e;"></div>Intervensi</div>
            </div>
        </div>
        <div class="bars-wrap">
            <div class="bar-col">
                <div class="bar bar-baseline" style="height:{base_height_px:.0f}px;">
                    <div class="bar-value">Rp {baseline_pred:.2f} Jt</div>
                </div>
                <div class="bar-label">Baseline</div>
            </div>
            <div class="bar-col">
                <div class="bar bar-intervensi" style="height:{hasil_height_px:.0f}px;">
                    <div class="bar-value">Rp {hasil_pred:.2f} Jt</div>
                </div>
                <div class="bar-label bar-label-active">Intervensi</div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="footer-meta">Profit Policy Simulator — Executive Insight Dashboard</div>',
    unsafe_allow_html=True,
)
