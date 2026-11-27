from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
COLORS = {"Aktif": "#6A56B8", "Pasif": "#D49432"}
CARD_ICONS = {
    "loyalty": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="6.5"/><path d="m8.2 13.1-1.7 8 5.5-3 5.5 3-1.7-8"/><path d="m12 4.8 1 2 2.2.3-1.6 1.6.4 2.2-2-1-2 1 .4-2.2-1.6-1.6 2.2-.3z"/></svg>',
    "reactivation": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9"/><path d="M10 21h4"/><path d="M19 3.5 21 2M5 3.5 3 2"/></svg>',
}
KPI_ICONS = {
    "customers": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "clusters": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="m10 10-3.5-3.5M14 10l3.5-3.5M10 14l-3.5 3.5M14 14l3.5 3.5"/></svg>',
    "score": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/></svg>',
    "period": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/></svg>',
    "medoid": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 8 4.5v9L12 20l-8-4.5v-9L12 2Z"/><circle cx="12" cy="11" r="2.5"/><path d="M12 13.5v4"/></svg>',
    "difference": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h15l-3-3M20 17H5l3 3"/><path d="M4 7v4M20 13v4"/></svg>',
    "agreement": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4L19 6"/><path d="M21 12a9 9 0 1 1-2.6-6.4"/></svg>',
}
PAGES = [
    "Overview",
    "Customer Segmentation",
    "Segment Insights & Business Recommendations",
    "Model Comparison",
]

REQUIRED_COLUMNS = {
    "rfm_customers.csv": {
        "customer_id", "Recency", "Frequency", "Monetary", "cluster_kmeans",
        "segmen_kmeans", "cluster_kmedoids", "segmen_kmedoids",
    },
    "profil_segmen_kmeans.csv": {
        "segmen_kmeans", "jumlah_nasabah", "mean_recency", "median_recency",
        "mean_frequency", "median_frequency", "mean_monetary", "median_monetary",
        "persen_nasabah",
    },
    "evaluasi_model.csv": {
        "algoritma", "jumlah_cluster", "jumlah_data_training",
        "jumlah_data_silhouette", "silhouette_score", "runtime_detik", "pusat_klaster",
    },
    "distribusi_cluster.csv": {
        "algoritma", "cluster", "jumlah_nasabah", "segmen", "persen_nasabah",
    },
}


st.set_page_config(
    page_title="Segmentasi Nasabah Bank | Analisis RFM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root { --ink:#24213D; --navy:#302A51; --muted:#65617A; --teal:#6A56B8; --line:#E5E1F0; --paper:#F4F2FA; --amber:#D49432; --violet:#6A56B8; }
    html, body, [class*="css"] { font-family:Arial, Helvetica, sans-serif; color:var(--ink); }
    .stApp { background:#F4F2FA; }
    [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"],
    section.main .block-container [data-testid="stVerticalBlock"] { gap:1.1rem !important; }
    [data-testid="stPlotlyChart"] { margin-block:.2rem .45rem; }
    [data-testid="stDataFrame"] { margin-block:.2rem .45rem; }
    [data-testid="stAlert"] { margin-block:.2rem .45rem; }
    [data-testid="stSidebar"] { background:#FFFFFF; border-right:1px solid #E7E2F1; }
    [data-testid="stSidebar"] p
    [data-testid="stSidebar"] label
    [data-testid="stSidebar"] h1
    [data-testid="stSidebar"] h2
    [data-testid="stSidebar"] h3
    [data-testid="stSidebar"] div:not([data-testid="stSidebarCollapseButton"]):not([data-testid="stSidebarHeader"]) {
        color:#302A45 !important;
        font-family:Arial, Helvetica, sans-serif;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label { padding:9px 11px; border-radius:9px; transition:background-color .18s ease,color .18s ease; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background:#F0EDFA; }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked),
    [data-testid="stSidebar"] [role="radiogroup"] label:has([aria-checked="true"]) { background:#6A56B8 !important; box-shadow:0 3px 8px rgba(65,48,135,.18); }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) *,
    [data-testid="stSidebar"] [role="radiogroup"] label:has([aria-checked="true"]) * { color:#FFFFFF !important; }
    h1,h2,h3 { font-family:Arial, Helvetica, sans-serif; color:var(--ink); letter-spacing:-.02em; }
    h1 { font-size:2.15rem !important; line-height:1.14 !important; font-weight:700 !important; }
    h2 { font-size:1.48rem !important; font-weight:700 !important; }
    h3 { font-size:1.13rem !important; font-weight:700 !important; }
    .eyebrow { color:var(--teal); text-transform:uppercase; font-size:.75rem; font-weight:700; letter-spacing:.12em; }
    .hero { padding:24px 28px; border:1px solid #E5E0F0; border-radius:17px; background:#EEEBFA; margin:8px 0 22px; border-left:4px solid var(--teal); }
    .hero h1 { margin:5px 0 8px; }
    .hero p { color:var(--muted); max-width:880px; margin:0; }
    h4 { color:var(--ink); font-size:1.02rem !important; font-weight:700 !important; margin:0 0 .15rem !important; }
    div[data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--line); padding:17px 18px; border-radius:14px; box-shadow:0 3px 12px rgba(44,36,84,.045); border-top:3px solid var(--teal); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    div[data-testid="stMetric"]:hover { background:#F7F4FF; border-color:#C7BDE9; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.10); }
    div[data-testid="stMetricLabel"] { color:var(--muted); }
    div[data-testid="stMetricValue"] { color:var(--ink); font-family:Arial, Helvetica, sans-serif; font-weight:700; }
    .overview-kpi { display:grid; grid-template-columns:40px minmax(0,1fr); grid-template-rows:auto auto; grid-template-areas:"icon label" "icon value"; align-items:center; column-gap:12px; min-height:91px; padding:15px; background:#FFFFFF !important; color:#24213D !important; border:1px solid #E5E1F0; border-top:3px solid var(--accent); border-radius:13px; box-shadow:0 3px 12px rgba(44,36,84,.045); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .overview-kpi:hover { background:#F6F3FF !important; border-color:#C7BDE9; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.10); }
    .overview-kpi-icon { grid-area:icon; display:flex; align-items:center; justify-content:center; width:38px; height:38px; border-radius:11px; background:var(--icon-bg); color:var(--accent); }
    .overview-kpi-icon svg { width:22px; height:22px; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; }
    .overview-kpi-label { grid-area:label; color:#65617A !important; font-size:.78rem; line-height:1.3; }
    .overview-kpi-value { grid-area:value; color:#24213D !important; font-size:1.48rem; font-weight:700; line-height:1.15; overflow-wrap:anywhere; }
    .panel { background:white; border:1px solid var(--line); padding:18px 20px; border-radius:14px; }
    .muted { color:var(--muted); font-size:.9rem; }
    .segment-card { border:1px solid var(--line); background:#FFFFFF; border-radius:15px; padding:20px; height:100%; box-shadow:0 3px 12px rgba(44,36,84,.04); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .segment-card:hover { background:#FAF9FE; border-color:#C7BDE9; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.09); }
    .segment-card h3 { margin:3px 0 8px; }
    .segment-dot { display:inline-block; width:9px; height:9px; border-radius:50%; margin-right:7px; }
    .insight-top { display:flex; align-items:center; gap:13px; margin-bottom:10px; }
    .insight-icon { display:flex; align-items:center; justify-content:center; flex:0 0 44px; width:44px; height:44px; border-radius:13px; font-size:1.35rem; }
    .insight-icon svg { width:24px; height:24px; display:block; fill:none; stroke:currentColor; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round; }
    .insight-card-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); align-items:stretch; gap:20px; }
    .insight-card-content { height:100%; box-sizing:border-box; background:var(--card-bg); border:1px solid var(--card-edge); border-radius:13px; padding:17px; color:#302A45 !important; box-shadow:0 2px 8px rgba(44,36,84,.035); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .insight-card-content:hover { background:#F5F1FF !important; border-color:#BDB1E5; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.10); }
    .insight-cluster { color:#65617A !important; font-size:.83rem; font-weight:700; letter-spacing:.04em; text-transform:uppercase; }
    .insight-title { color:var(--ink); font-size:1.16rem; line-height:1.35; font-weight:700; margin-top:2px; }
    .insight-strategy { color:#464158; background:#F2F0FA; border-left:3px solid #6A56B8; border-radius:7px; padding:11px 13px; margin:13px 0 14px; line-height:1.5; }
    .insight-metrics { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; margin:13px 0 15px; }
    .insight-metric { min-width:0; border:1px solid #E2DEEC; background:#FFFFFF; border-radius:9px; padding:10px; }
    .insight-metric-label { color:#65617A !important; font-size:.73rem; line-height:1.3; }
    .insight-metric-value { color:#302A45 !important; font-size:1.03rem; line-height:1.3; font-weight:700; overflow-wrap:anywhere; margin-top:3px; }
    .insight-context { color:#464158 !important; font-size:.9rem; line-height:1.55; padding:11px 13px; background:rgba(255,255,255,.82); border-radius:9px; margin-bottom:14px; }
    .recommendation-list { padding-left:1.25rem; margin:8px 0 3px; }
    .recommendation-list li { color:#38344A !important; padding-left:3px; margin:0 0 9px; line-height:1.5; }
    .card-section-title { color:#302A45 !important; font-size:.98rem; font-weight:700; margin-top:12px; }
    .stButton > button { border-radius:9px; transition:background-color .18s ease,border-color .18s ease,transform .18s ease; }
    .stButton > button:hover { background:#F0EDFA; border-color:#BDB1E5; color:#55449F; }
    @media (max-width: 800px) { .insight-card-grid { grid-template-columns:1fr; gap:14px; } }
    @media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition:none !important; transform:none !important; } }
    hr { border-color:var(--line); }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Membaca data penelitian…")
def load_csv(filename: str) -> pd.DataFrame:
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"File `{path.relative_to(ROOT)}` tidak ditemukan.")
    return pd.read_csv(path)


def read_data():
    data = {}
    issues = []
    for filename, required in REQUIRED_COLUMNS.items():
        try:
            frame = load_csv(filename)
        except (FileNotFoundError, pd.errors.ParserError, UnicodeDecodeError) as exc:
            issues.append(str(exc))
            continue
        missing_cols = sorted(required - set(frame.columns))
        if missing_cols:
            issues.append(f"`{filename}` tidak memiliki kolom wajib: {', '.join(missing_cols)}.")
        else:
            data[filename] = frame
    return data, issues


def format_int(value) -> str:
    return f"{int(round(float(value))):,}".replace(",", ".")


def format_decimal(value, digits=2) -> str:
    formatted = f"{float(value):,.{digits}f}"
    return formatted.replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_money(value) -> str:
    return format_decimal(value, 2)


def render_icon_metric(container, label, value, icon, accent, icon_bg):
    with container:
        st.markdown(
            f'<div class="overview-kpi" style="--accent:{accent};--icon-bg:{icon_bg}">'
            f'<div class="overview-kpi-icon">{KPI_ICONS[icon]}</div>'
            f'<div class="overview-kpi-label">{label}</div>'
            f'<div class="overview-kpi-value">{value}</div></div>',
            unsafe_allow_html=True,
        )


def page_header(eyebrow: str, title: str, description: str):
    st.markdown(
        f'<div class="hero"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{description}</p></div>',
        unsafe_allow_html=True,
    )


def kmeans_distribution(distribution: pd.DataFrame) -> pd.DataFrame:
    return distribution[distribution["algoritma"].str.strip().str.casefold() == "k-means"].copy()


def validate_consistency(rfm, profiles, evaluation, distribution):
    notes = []
    total = len(rfm)
    if rfm["customer_id"].nunique(dropna=False) != total:
        notes.append("`customer_id` pada data individual tidak seluruhnya unik.")
    kmeans = kmeans_distribution(distribution)
    if int(pd.to_numeric(kmeans["jumlah_nasabah"], errors="coerce").sum()) != total:
        notes.append("Jumlah distribusi K-Means tidak sama dengan jumlah baris data individual.")
    if int(pd.to_numeric(profiles["jumlah_nasabah"], errors="coerce").sum()) != total:
        notes.append("Jumlah profil segmen K-Means tidak sama dengan jumlah baris data individual.")
    for _, row in profiles.iterrows():
        segment = row["segmen_kmeans"]
        actual = int((rfm["segmen_kmeans"] == segment).sum())
        if actual != int(row["jumlah_nasabah"]):
            notes.append(f"Jumlah segmen {segment} pada profil berbeda dari data individual.")
    for _, row in kmeans.iterrows():
        actual = int(((rfm["cluster_kmeans"].astype(str) == str(row["cluster"])) &
                      (rfm["segmen_kmeans"] == row["segmen"])).sum())
        if actual != int(row["jumlah_nasabah"]):
            notes.append(f"Distribusi K-Means cluster {row['cluster']} berbeda dari data individual.")
    for filename, frame in [("rfm_customers.csv", rfm), ("profil_segmen_kmeans.csv", profiles),
                             ("evaluasi_model.csv", evaluation), ("distribusi_cluster.csv", distribution)]:
        missing = int(frame.isna().sum().sum())
        allowed = 1 if filename == "evaluasi_model.csv" else 0
        if missing > allowed:
            notes.append(f"`{filename}` memiliki {missing} nilai kosong.")
    return notes


def plot_distribution(frame: pd.DataFrame, title: str):
    frame = frame.sort_values("cluster")
    fig = px.bar(
        frame, x="segmen", y="jumlah_nasabah", color="segmen", text="jumlah_nasabah",
        color_discrete_map=COLORS, category_orders={"segmen": ["Aktif", "Pasif"]},
        hover_data={"persen_nasabah": ":.2f", "jumlah_nasabah": ":,", "segmen": False},
    )
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
    fig.update_layout(title=title, showlegend=False, yaxis_title="Jumlah nasabah", xaxis_title="",
                      margin=dict(l=10, r=10, t=50, b=5), plot_bgcolor="white", paper_bgcolor="white",
                      yaxis=dict(gridcolor="#EAF0F2", rangemode="tozero"), uniformtext_minsize=10,
                      font=dict(family="Arial, sans-serif", color="#102344"))
    return fig


def plot_profile(profile: pd.DataFrame, mean_col: str, median_col: str, title: str, unit: str, money=False):
    labels = profile["segmen_kmeans"].tolist()
    means, medians = profile[mean_col].astype(float), profile[median_col].astype(float)
    fig = go.Figure()
    for segment, mean, median in zip(labels, means, medians):
        color = COLORS.get(segment, "#6A56B8")
        fig.add_trace(go.Bar(name=f"{segment} · Rata-rata", x=[segment], y=[mean], marker_color=color,
                             opacity=.55, legendgroup=segment, showlegend=True,
                             hovertemplate=f"{segment}<br>Rata-rata: %{{y:,.2f}} {unit}<extra></extra>"))
        fig.add_trace(go.Bar(name=f"{segment} · Median", x=[segment], y=[median], marker_color=color,
                             legendgroup=segment, showlegend=True,
                             hovertemplate=f"{segment}<br>Median: %{{y:,.2f}} {unit}<extra></extra>"))
    fig.update_layout(title=title, barmode="group", yaxis_title=unit, xaxis_title="",
                      margin=dict(l=8, r=8, t=48, b=5), plot_bgcolor="white", paper_bgcolor="white",
                      yaxis=dict(gridcolor="#EAF0F2", rangemode="tozero"), legend_title="Ukuran profil",
                      font=dict(family="Arial, sans-serif", color="#102344"))
    return fig


def render_overview(rfm, profiles, evaluation, distribution):
    page_header("Dashboard penelitian · Analisis RFM", "Overview",
                "Ringkasan hasil segmentasi nasabah bank berdasarkan analisis RFM. K-Means digunakan sebagai algoritma utama dashboard.")
    km_eval = evaluation[evaluation["algoritma"].str.casefold() == "k-means"].iloc[0]
    kdist = kmeans_distribution(distribution)
    st.markdown("#### Hasil utama K-Means")
    kpi_items = [
        ("Jumlah nasabah", format_int(len(rfm)), "customers", "#6A56B8", "#F0EDFA"),
        ("Jumlah cluster", format_int(km_eval["jumlah_cluster"]), "clusters", "#D49432", "#FBF3E6"),
        ("Silhouette K-Means", format_decimal(km_eval["silhouette_score"], 4), "score", "#8775D0", "#F2F0FB"),
        ("Periode penelitian", "2022–2023", "period", "#8775D0", "#F2F0FB"),
    ]
    for col, (label, value, icon, accent, icon_bg) in zip(st.columns(4, gap="small"), kpi_items):
        render_icon_metric(col, label, value, icon, accent, icon_bg)

    left, right = st.columns([1.1, .9], gap="large")
    with left:
        st.plotly_chart(plot_distribution(kdist, "Distribusi segmen K-Means"), use_container_width=True)
        st.caption("Jumlah dan persentase berdasarkan hasil final K-Means.")
    with right:
        st.markdown("#### Profil segmen")
        for _, row in profiles.iterrows():
            name = row["segmen_kmeans"]
            st.markdown(
                f'<div class="segment-card"><div class="eyebrow"><span class="segment-dot" style="background:{COLORS.get(name, "#6A56B8")}"></span>Segmen K-Means</div>'
                f'<h3>{name}</h3><div><b>{format_int(row["jumlah_nasabah"])}</b> nasabah · {format_decimal(row["persen_nasabah"])}%</div>'
                f'<p class="muted">Rata-rata RFM: Recency {format_decimal(row["mean_recency"])} hari · '
                f'Frequency {format_decimal(row["mean_frequency"])} · Monetary {fmt_money(row["mean_monetary"])}</p></div>',
                unsafe_allow_html=True,
            )
            st.write("")
    st.info("Periode analisis: 1 Januari 2022 sampai 31 Desember 2023. Snapshot Recency: 1 Januari 2024.")


def render_segmentation(rfm, profiles, distribution):
    page_header("Eksplorasi hasil", "Customer Segmentation",
                "Tinjau distribusi dan karakteristik RFM setiap segmen berdasarkan hasil final K-Means.")
    segments = ["Semua segmen"] + profiles["segmen_kmeans"].tolist()
    selected = st.selectbox("Pilih segmen", segments)
    profile = profiles if selected == "Semua segmen" else profiles[profiles["segmen_kmeans"] == selected]
    kdist = kmeans_distribution(distribution)
    if selected != "Semua segmen":
        kdist = kdist[kdist["segmen"] == selected]
    a, b = st.columns([.85, 1.15], gap="large")
    with a:
        st.plotly_chart(plot_distribution(kdist, "Anggota segmen terpilih"), use_container_width=True)
    with b:
        st.markdown("#### Ringkasan RFM")
        table = profile[["segmen_kmeans", "jumlah_nasabah", "persen_nasabah", "mean_recency", "median_recency",
                         "mean_frequency", "median_frequency", "mean_monetary", "median_monetary"]].rename(columns={
            "segmen_kmeans": "Segmen", "jumlah_nasabah": "Nasabah", "persen_nasabah": "Nasabah (%)",
            "mean_recency": "Recency · rata-rata (hari)", "median_recency": "Recency · median (hari)",
            "mean_frequency": "Frequency · rata-rata", "median_frequency": "Frequency · median",
            "mean_monetary": "Monetary · rata-rata", "median_monetary": "Monetary · median",
        })
        st.dataframe(table, hide_index=True, use_container_width=True,
                     column_config={"Nasabah": st.column_config.NumberColumn(format="localized"),
                                    "Nasabah (%)": st.column_config.NumberColumn(format="%.2f%%")})

    st.markdown("#### Perbandingan mean dan median")
    st.caption("Setiap grafik memakai skala sendiri karena satuan RFM berbeda. Monetary dapat memiliki rentang nilai yang lebar.")
    cols = st.columns(3, gap="medium")
    specs = [("mean_recency", "median_recency", "Recency", "hari"),
             ("mean_frequency", "median_frequency", "Frequency", "transaksi"),
             ("mean_monetary", "median_monetary", "Monetary", "satuan nominal data")]
    for col, (mean, median, title, unit) in zip(cols, specs):
        with col:
            st.plotly_chart(plot_profile(profile, mean, median, title, unit), use_container_width=True)

    st.markdown("#### Eksplorasi data individual")
    st.caption("Nilai berasal langsung dari CSV final. ID nasabah disembunyikan secara default.")
    data_seg = rfm if selected == "Semua segmen" else rfm[rfm["segmen_kmeans"] == selected]
    filt1, filt2, filt3 = st.columns([1, 1, 1.2])
    with filt1:
        max_rows = st.selectbox("Maksimum baris", [100, 500, 1000, 5000], index=1)
    with filt2:
        show_id = st.checkbox("Tampilkan ID nasabah", value=False)
    with filt3:
        query = st.text_input("Cari nilai pada ID (opsional)", disabled=not show_id)
    if show_id and query.strip():
        data_seg = data_seg[data_seg["customer_id"].astype(str).str.contains(query.strip(), regex=False)]
    sample = data_seg.sample(n=min(int(max_rows), len(data_seg)), random_state=42) if len(data_seg) > max_rows else data_seg
    columns = ["Recency", "Frequency", "Monetary", "cluster_kmeans", "segmen_kmeans"]
    if show_id:
        columns = ["customer_id"] + columns
    styled_sample = (sample[columns].reset_index(drop=True).style
                     .set_table_styles([
                         {"selector": "th.col_heading", "props": [
                             ("background-color", "#6A56B8"), ("color", "#FFFFFF"),
                             ("font-weight", "700"), ("border-color", "#6A56B8"),
                             ("padding", "10px 12px"),
                         ]},
                         {"selector": "td", "props": [
                             ("background-color", "#FFFFFF"), ("color", "#26364C"),
                             ("border-color", "#E1E7EF"), ("padding", "8px 12px"),
                         ]},
                     ], overwrite=False))
    st.dataframe(styled_sample, hide_index=True, use_container_width=True,
                 height=320, column_config={"Monetary": st.column_config.NumberColumn(format="%.2f")})
    if len(data_seg) > len(sample):
        st.caption(f"Menampilkan sampel {format_int(len(sample))} dari {format_int(len(data_seg))} baris yang sesuai filter (seed tetap untuk eksplorasi yang konsisten).")


def render_insights(profiles, rfm):
    page_header("Makna profil", "Segment Insights & Business Recommendations",
                "Karakteristik tiap segmen dan rekomendasi bisnis yang dirumuskan dalam penelitian berdasarkan hasil segmentasi K-Means.")

    # Read the cluster-to-segment mapping from the final K-Means labels in the CSV.
    mapping_rows = rfm[["cluster_kmeans", "segmen_kmeans"]].drop_duplicates()
    if mapping_rows["cluster_kmeans"].duplicated().any():
        st.error("Pemetaan cluster ke nama segmen pada data K-Means tidak konsisten.")
        return
    cluster_to_segment = {
        int(float(row["cluster_kmeans"])): row["segmen_kmeans"]
        for _, row in mapping_rows.iterrows()
    }
    recommendations = {
        0: {
            "icon": "loyalty",
            "strategy": "Meningkatkan strategi retensi dan peningkatan loyalitas, dengan:",
            "items": [
                "Memberikan poin atau reward berdasarkan frekuensi transaksi.",
                "Memberikan promosi berdasarkan kategori transaksi yang sering digunakan, seperti Retail, Food & Drink, dan E-Commerce.",
                "Memberikan penawaran khusus atau program apresiasi yang meningkatkan keterlibatan untuk mempertahankan aktivitas transaksi.",
                "Menawarkan produk atau layanan perbankan tambahan yang relevan dengan kebutuhan nasabah (cross-selling).",
            ],
        },
        1: {
            "icon": "reactivation",
            "strategy": "Menerapkan strategi reaktivasi dan peningkatan aktivitas, dengan:",
            "items": [
                "Mengirimkan notifikasi atau penawaran khusus untuk mendorong nasabah kembali bertransaksi.",
                "Memberikan cashback atau potongan biaya untuk mendorong transaksi berikutnya.",
                "Mempermudah transaksi melalui Mobile App dan Web.",
                "Memberikan pengingat atau penawaran personal berdasarkan riwayat transaksi sebelumnya.",
            ],
        },
    }
    if any(cluster_id not in cluster_to_segment for cluster_id in recommendations):
        st.error("CSV K-Means belum menyediakan pemetaan untuk Cluster 0 dan Cluster 1.")
        return

    profiles = profiles.copy()
    for metric in ["median_recency", "median_frequency", "median_monetary"]:
        profiles[metric] = pd.to_numeric(profiles[metric], errors="coerce")
    profiles_by_segment = profiles.set_index("segmen_kmeans", drop=False)
    card_html_list = []

    for cluster_id in (0, 1):
        segment = cluster_to_segment[cluster_id]
        if segment not in profiles_by_segment.index:
            card_html_list.append(
                f'<div class="insight-card-content" style="--card-bg:#F8FAFD;--card-edge:#D9E0EA">'
                f'<b>Profil untuk segmen {segment} tidak ditemukan.</b></div>'
            )
            continue

        row = profiles_by_segment.loc[segment]
        strategy = recommendations[cluster_id]
        color = COLORS.get(segment, "#6A56B8")
        other_profiles = profiles[profiles["segmen_kmeans"] != segment]
        comparisons = []
        if not other_profiles.empty:
            other = other_profiles.iloc[0]
            for metric, label in [("median_recency", "Recency"),
                                  ("median_frequency", "Frequency"),
                                  ("median_monetary", "Monetary")]:
                value, other_value = float(row[metric]), float(other[metric])
                direction = "lebih rendah" if value < other_value else "lebih tinggi" if value > other_value else "setara"
                comparisons.append(f"median {label} {direction} daripada segmen {other['segmen_kmeans']}")
        context = (
            f"Profil median: Recency {format_decimal(row['median_recency'], 0)} hari, "
            f"Frequency {format_decimal(row['median_frequency'], 0)} transaksi, "
            f"dan Monetary {fmt_money(row['median_monetary'])}. "
            + ("; ".join(comparisons).capitalize() + "." if comparisons else "")
        )
        bullet_html = "".join(f"<li>{item}</li>" for item in strategy["items"])
        icon_bg = "#EEF2F8" if cluster_id == 0 else "#FFF5E3"
        card_bg = "#F0F5FC" if cluster_id == 0 else "#FFF8EC"
        card_edge = "#DCE6F3" if cluster_id == 0 else "#F1E2C5"
        icon_html = CARD_ICONS[strategy["icon"]]
        card_html = (
            f'<div class="insight-card-content" style="--card-bg:{card_bg};--card-edge:{card_edge}">'
            f'<div class="insight-top"><div class="insight-icon" style="color:{color};background:{icon_bg}">{icon_html}</div>'
            f'<div><div class="insight-cluster">Cluster {cluster_id} · Segmen K-Means</div>'
            f'<div class="insight-title"><span style="color:{color}">{segment}</span></div></div></div>'
            f'<div><b>{format_int(row["jumlah_nasabah"])}</b> nasabah · {format_decimal(row["persen_nasabah"])}% dari dataset</div>'
            f'<div class="insight-strategy">{strategy["strategy"]}</div>'
            f'<div class="insight-metrics">'
            f'<div class="insight-metric"><div class="insight-metric-label">Recency · median</div><div class="insight-metric-value">{format_decimal(row["median_recency"], 0)} hari</div></div>'
            f'<div class="insight-metric"><div class="insight-metric-label">Frequency · median</div><div class="insight-metric-value">{format_decimal(row["median_frequency"], 0)} transaksi</div></div>'
            f'<div class="insight-metric"><div class="insight-metric-label">Monetary · median</div><div class="insight-metric-value">{fmt_money(row["median_monetary"])}</div></div>'
            f'</div><div class="card-section-title">Karakteristik berdasarkan profil RFM</div>'
            f'<div class="insight-context">{context}</div>'
            f'<div class="card-section-title">Rekomendasi bisnis</div><ul class="recommendation-list">{bullet_html}</ul></div>'
        )
        card_html_list.append(card_html)

    st.markdown(
        f'<div class="insight-card-grid">{"".join(card_html_list)}</div>',
        unsafe_allow_html=True,
    )

    st.info("Rekomendasi merupakan implikasi bisnis berdasarkan pola pada hasil penelitian; efektivitasnya perlu diuji sebelum diterapkan.")


def render_comparison(evaluation, distribution, rfm):
    page_header("Evaluasi algoritma", "Model Comparison",
                "Perbandingan metrik penelitian. K-Means tetap menjadi sumber segmentasi utama pada tiga halaman sebelumnya.")
    evaluation = evaluation.copy()
    evaluation["algoritma"] = evaluation["algoritma"].astype(str)
    kmeans = evaluation[evaluation["algoritma"].str.casefold() == "k-means"]
    kmedoids = evaluation[evaluation["algoritma"].str.casefold() == "k-medoids"]
    if len(kmeans) != 1 or len(kmedoids) != 1:
        st.error("CSV evaluasi harus berisi tepat satu baris untuk K-Means dan satu baris untuk K-Medoids.")
        return
    km, med = kmeans.iloc[0], kmedoids.iloc[0]
    delta = abs(float(km["silhouette_score"]) - float(med["silhouette_score"]))
    metric_cards = [
        ("Silhouette · K-Means", format_decimal(km["silhouette_score"], 4), "score", "#6A56B8", "#F0EDFA"),
        ("Silhouette · K-Medoids", format_decimal(med["silhouette_score"], 4), "medoid", "#D49432", "#FBF3E6"),
        ("Selisih absolut", format_decimal(delta, 4), "difference", "#8775D0", "#F2F0FB"),
    ]
    for col, (label, value, icon, accent, icon_bg) in zip(st.columns(3, gap="small"), metric_cards):
        render_icon_metric(col, label, value, icon, accent, icon_bg)

    plot_data = evaluation.copy()
    plot_data["silhouette_score"] = pd.to_numeric(plot_data["silhouette_score"], errors="coerce")
    fig = px.bar(plot_data, x="algoritma", y="silhouette_score", color="algoritma",
                 color_discrete_map={"K-Means": "#6A56B8", "K-Medoids": "#D49432"}, text="silhouette_score")
    fig.update_traces(texttemplate="%{text:.4f}", textposition="outside", cliponaxis=False)
    fig.update_layout(title="Silhouette Score pada subset evaluasi yang sama", showlegend=False,
                      xaxis_title="", yaxis_title="Silhouette Score", yaxis=dict(range=[0, max(.4, float(plot_data["silhouette_score"].max()) * 1.2)], gridcolor="#EAF0F2"),
                      plot_bgcolor="white", paper_bgcolor="white", margin=dict(l=10, r=10, t=55, b=5),
                      font=dict(family="Arial, sans-serif", color="#102344"))
    st.plotly_chart(fig, use_container_width=True)
    st.warning(f"Selisih Silhouette {format_decimal(delta, 4)} sangat kecil. Nilai ini tidak cukup untuk menyatakan keunggulan substantif salah satu algoritma.")

    rows = []
    for _, row in evaluation.iterrows():
        runtime = "Tidak tercatat" if pd.isna(row["runtime_detik"]) else f'{format_decimal(row["runtime_detik"])} detik'
        rows.append({"Aspek": row["algoritma"], "Jumlah cluster": format_int(row["jumlah_cluster"]),
                     "Data training": format_int(row["jumlah_data_training"]),
                     "Data evaluasi Silhouette": format_int(row["jumlah_data_silhouette"]),
                     "Silhouette": format_decimal(row["silhouette_score"], 4),
                     "Runtime fit": runtime, "Pusat cluster": row["pusat_klaster"]})
    st.markdown("#### Ringkasan perbandingan")
    st.dataframe(pd.DataFrame(rows).set_index("Aspek").T, use_container_width=True)
    st.caption("Centroid adalah titik rata-rata anggota cluster. Medoid adalah salah satu nasabah aktual yang mewakili cluster.")
    st.info("K-Means dilatih menggunakan seluruh 65.333 nasabah, sedangkan K-Medoids dilatih pada sampel 5.000 nasabah. Silhouette untuk keduanya dihitung pada subset 5.000 nasabah yang sama. Runtime K-Means tidak tercatat; runtime K-Medoids adalah hasil fit pada sampel tersebut.")

    st.markdown("#### Distribusi label pada dataset")
    st.caption("Label K-Medoids tersedia untuk seluruh data setelah penugasan/pemetaan dalam prosedur notebook; model fit menggunakan sampel 5.000. Distribusi ini bukan ukuran data training.")
    selected_alg = st.radio("Algoritma distribusi", ["K-Means", "K-Medoids"], horizontal=True)
    dist = distribution[distribution["algoritma"].str.casefold() == selected_alg.casefold()]
    if not dist.empty:
        st.plotly_chart(plot_distribution(dist, f"Distribusi label {selected_alg} pada {format_int(len(rfm))} baris"), use_container_width=True)
        st.dataframe(dist[["cluster", "segmen", "jumlah_nasabah", "persen_nasabah"]].rename(columns={
            "cluster": "Cluster", "segmen": "Segmen", "jumlah_nasabah": "Nasabah", "persen_nasabah": "Nasabah (%)"
        }), hide_index=True, use_container_width=True)
    else:
        st.warning(f"Distribusi untuk {selected_alg} tidak tersedia pada CSV.")

    # Label final pada CSV telah diselaraskan dalam notebook; agreement dihitung dari label tersebut.
    matches = (rfm["cluster_kmeans"].astype(str) == rfm["cluster_kmedoids"].astype(str)).mean() * 100
    st.markdown("#### Agreement label")
    render_icon_metric(st.columns(3, gap="small")[0], "Nasabah dengan label cluster sama", f"{format_decimal(matches)}%",
                       "agreement", "#6A56B8", "#F0EDFA")
    st.caption("Dihitung dari label K-Means dan K-Medoids yang sudah diselaraskan dalam prosedur notebook; angka ini bukan ukuran kesetaraan kualitas model.")


data, load_issues = read_data()
if load_issues:
    st.error("Data belum dapat dimuat dengan lengkap. Periksa file dan skema CSV berikut:")
    for issue in load_issues:
        st.write(f"- {issue}")
    st.stop()

rfm = data["rfm_customers.csv"]
profiles = data["profil_segmen_kmeans.csv"]
evaluation = data["evaluasi_model.csv"]
distribution = data["distribusi_cluster.csv"]

consistency_issues = validate_consistency(rfm, profiles, evaluation, distribution)
with st.sidebar:
    st.markdown("<div class='eyebrow'>Dashboard penelitian</div>", unsafe_allow_html=True)
    st.markdown("## Analisis RFM")
    st.caption("Perbandingan K-Means dan K-Medoids")
    page = st.radio("Navigasi halaman", PAGES, label_visibility="collapsed")
    st.markdown("---")
    st.caption("Sumber utama segmentasi: K-Means")
    st.caption(f"Data final · {format_int(len(rfm))} nasabah")

if consistency_issues:
    with st.expander("Peringatan validasi data", expanded=True):
        for issue in consistency_issues:
            st.warning(issue)

if page == "Overview":
    render_overview(rfm, profiles, evaluation, distribution)
elif page == "Customer Segmentation":
    render_segmentation(rfm, profiles, distribution)
elif page == "Segment Insights & Business Recommendations":
    render_insights(profiles, rfm)
else:
    render_comparison(evaluation, distribution, rfm)

st.markdown("---")
st.caption("Sumber: CSV final penelitian · Recency dihitung terhadap snapshot 1 Januari 2024 · Semua nilai ditampilkan tanpa melatih ulang model.")
