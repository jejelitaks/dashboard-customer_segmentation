# 1. Import library yang dipakai dashboard
from html import escape
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# 2. Pengaturan project dan nama kolom data
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FILES = {
    "customers": "data_nasabah.csv",
    "profiles": "profil_segmen.csv",
    "distribution": "distribusi_cluster.csv",
    "evaluation": "evaluasi_model.csv",
}
REQUIRED = {
    "customers": {
        "customer_id", "Recency", "Frequency", "Monetary", "cluster_kmeans",
        "segmen_kmeans", "cluster_kmeans_sample", "cluster_kmedoids_sample",
        "segmen_kmeans_sample", "segmen_kmedoids_sample", "is_sample_5000",
    },
    "profiles": {
        "algoritma", "basis_data", "cluster", "segmen", "jumlah_nasabah",
        "mean_recency", "median_recency", "mean_frequency", "median_frequency",
        "mean_monetary", "median_monetary", "persen_nasabah",
    },
    "distribution": {"algoritma", "basis_data", "cluster", "jumlah_nasabah", "segmen", "persen_nasabah"},
    "evaluation": {"algoritma", "jumlah_cluster", "jumlah_data_training", "silhouette_score", "inertia", "runtime_detik", "pusat_klaster", "agreement_persen"},
}
PAGES = [
    "Overview",
    "Customer Segmentation",
    "Segment Insights & Business Recommendations",
    "Model Comparison",
]
SEGMENT_COLORS = {"Aktif": "#6953B8", "Pasif": "#D39235"}
ALGORITHM_COLORS = {"K-Means": "#6953B8", "K-Medoids": "#D39235"}
# Full-data K-Means silhouette from the final notebook, with K=2.
KMEANS_FULL_DATA_SILHOUETTE = 0.364788
# Full-data K-Means inertia from the final notebook, with K=2.
KMEANS_FULL_DATA_INERTIA = 144195.839540
TABLE_PAGE_SIZE = 100

ICONS = {
    "customers": '<svg viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "clusters": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="m10 10-3.5-3.5M14 10l3.5-3.5M10 14l-3.5 3.5M14 14l3.5 3.5"/></svg>',
    "score": '<svg viewBox="0 0 24 24"><path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/></svg>',
    "period": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/></svg>',
    "medoid": '<svg viewBox="0 0 24 24"><path d="m12 2 8 4.5v9L12 20l-8-4.5v-9L12 2Z"/><circle cx="12" cy="11" r="2.5"/><path d="M12 13.5v4"/></svg>',
    "agreement": '<svg viewBox="0 0 24 24"><path d="m5 12 4 4L19 6"/><path d="M21 12a9 9 0 1 1-2.6-6.4"/></svg>',
    "runtime": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
}

# 3. Pengaturan halaman dan tampilan dashboard
st.set_page_config(
    page_title="Segmentasi Nasabah Bank · Analisis RFM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# CSS mengatur warna, jarak antarbagian, kartu, tabel, dan tampilan responsif.
st.markdown(
    """
    <style>
    :root { --ink:#292442; --muted:#6C6880; --purple:#6953B8; --line:#E5E1EF; --canvas:#F4F2FA; }
    html, body, .stApp { font-family:Arial, Helvetica, sans-serif; color:#292442; }
    .stApp { background:#F4F2FA; }
    [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"],
    section.main .block-container [data-testid="stVerticalBlock"] { gap:1.35rem !important; }
    [data-testid="stMainBlockContainer"] { padding-top:2.25rem; padding-bottom:2.5rem; }
    [data-testid="stSidebar"] { background:#FFFFFF; border-right:1px solid #E5E1EF; }
    [data-testid="stSidebar"] * { color:#332E4B !important; }
    [data-testid="stSidebar"] [role="radiogroup"] label { padding:9px 11px; border-radius:9px; transition:background-color .18s ease,color .18s ease; }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover { background:#F0EDFA; }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked),
    [data-testid="stSidebar"] [role="radiogroup"] label:has([aria-checked="true"]) { background:#6953B8 !important; }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) *,
    [data-testid="stSidebar"] [role="radiogroup"] label:has([aria-checked="true"]) * { color:#FFFFFF !important; }
    h1,h2,h3,h4 { color:#292442; font-family:Arial, Helvetica, sans-serif; letter-spacing:-.02em; }
    h1 { font-size:2.05rem !important; line-height:1.15 !important; font-weight:700 !important; }
    h2 { font-size:1.45rem !important; font-weight:700 !important; }
    h3 { font-size:1.12rem !important; font-weight:700 !important; }
    h4 { font-size:1rem !important; font-weight:700 !important; margin:0 0 .35rem !important; }
    .page-head { background:#EEEBF8; border:1px solid #E4DFF0; border-left:4px solid #6953B8; border-radius:15px; padding:22px 26px; margin:10px 0 26px; }
    .page-head .eyebrow { color:#6953B8; text-transform:uppercase; font-size:.72rem; font-weight:700; letter-spacing:.12em; }
    .page-head h1 { margin:5px 0 7px; }
    .page-head p { color:#625D76; margin:0; line-height:1.5; }
    .basis-tag { display:inline-block; border-radius:999px; padding:5px 10px; background:#E9E5F6; color:#55449D; font-size:.78rem; font-weight:700; margin-top:10px; }
    .kpi-card { display:grid; grid-template-columns:minmax(0,1fr); grid-template-rows:36px auto auto; grid-template-areas:"icon" "label" "value"; align-items:start; row-gap:4px; min-height:132px; box-sizing:border-box; padding:15px; background:#FFFFFF; color:#292442; border:1px solid #E5E1EF; border-top:3px solid var(--accent); border-radius:13px; box-shadow:0 3px 12px rgba(50,42,90,.045); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .kpi-card:hover { background:#F7F4FF; border-color:#C6BCE7; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.10); }
    .overview-kpi-grid { display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:14px; width:100%; }
    .overview-kpi-grid .kpi-card { min-height:98px; }
    .kpi-icon { grid-area:icon; display:flex; align-items:center; justify-content:center; width:34px; height:34px; border-radius:10px; background:var(--icon-bg); color:var(--accent); }
    .kpi-icon svg { width:22px; height:22px; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; }
    .kpi-label { grid-area:label; color:#706B82; font-size:.77rem; line-height:1.3; min-height:2.2em; }
    .kpi-value { grid-area:value; color:#292442; font-size:clamp(1.18rem,1.7vw,1.43rem); font-weight:700; line-height:1.18; white-space:nowrap; }
    .segment-summary { padding:17px; margin-bottom:12px; background:#FFFFFF; border:1px solid #E5E1EF; border-radius:13px; transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .segment-summary:hover { background:#FAF9FE; border-color:#C6BCE7; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.08); }
    .segment-summary h3 { margin:4px 0 8px; }
    .eyebrow { color:#6953B8; font-size:.73rem; font-weight:700; text-transform:uppercase; letter-spacing:.1em; }
    .muted { color:#6C6880; font-size:.9rem; line-height:1.5; }
    .insight-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; align-items:stretch; }
    .insight-card { height:100%; box-sizing:border-box; padding:18px; border-radius:13px; border:1px solid var(--card-edge); background:var(--card-bg); color:#302B45 !important; box-shadow:0 2px 8px rgba(50,42,90,.035); transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease; }
    .insight-card:hover { background:#F5F1FF !important; border-color:#BDB1E5; transform:translateY(-2px); box-shadow:0 7px 18px rgba(80,62,150,.10); }
    .insight-top { display:flex; align-items:center; gap:12px; margin-bottom:11px; }
    .insight-icon { display:flex; align-items:center; justify-content:center; flex:0 0 42px; width:42px; height:42px; border-radius:11px; background:var(--icon-bg); color:var(--accent); }
    .insight-icon svg { width:23px; height:23px; fill:none; stroke:currentColor; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round; }
    .insight-kicker { color:#6B6680; font-size:.76rem; font-weight:700; text-transform:uppercase; letter-spacing:.06em; }
    .insight-title { color:var(--accent); font-size:1.12rem; font-weight:700; margin-top:2px; }
    .insight-stats { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; margin:13px 0; }
    .insight-stat { min-width:0; background:rgba(255,255,255,.78); border:1px solid rgba(90,80,130,.12); border-radius:8px; padding:9px; }
    .insight-stat-label { color:#706B82; font-size:.7rem; line-height:1.3; }
    .insight-stat-value { color:#302B45; font-size:.98rem; font-weight:700; line-height:1.3; overflow-wrap:anywhere; margin-top:3px; }
    .section-title { color:#302B45 !important; font-size:.94rem; font-weight:700; margin:13px 0 6px; }
    .recommendation-title { color:var(--accent); font-size:1rem; line-height:1.4; font-weight:700; margin:0 0 7px; }
    .context-box { color:#49445E; background:rgba(255,255,255,.62); border-radius:8px; padding:10px 12px; font-size:.87rem; line-height:1.55; }
    .recommendations { padding-left:1.2rem; margin:6px 0 0; }
    .recommendations li { color:#38344A !important; padding-left:3px; margin-bottom:8px; line-height:1.48; }
    [data-testid="stMetric"] { background:#FFFFFF; border:1px solid #E5E1EF; border-radius:12px; padding:15px; border-top:3px solid #6953B8; box-shadow:0 3px 12px rgba(50,42,90,.045); }
    [data-testid="stMetricLabel"] { color:#6C6880 !important; }
    [data-testid="stMetricValue"] { color:#292442 !important; }
    [data-testid="stHorizontalBlock"] { align-items:stretch; }
    [data-testid="column"] { min-width:0 !important; }
    [data-testid="stPlotlyChart"] { min-width:0; max-width:100%; width:100%; margin-block:.35rem .6rem; }
    [data-testid="stPlotlyChart"] > div { max-width:100%; }
    [data-testid="stDataFrame"] { margin-block:.35rem .6rem; }
    [data-testid="stAlert"] { margin-block:.25rem .5rem; }
    .stButton > button { border-radius:8px; transition:background-color .18s ease,border-color .18s ease; }
    .stButton > button:hover { background:#F0EDFA; border-color:#BDB1E5; color:#55449D; }
    .controls-align-spacer { height:1.55rem; }
    @media (max-width:1050px) { .overview-kpi-grid { grid-template-columns:repeat(3,minmax(0,1fr)); } }
    @media (max-width:850px) { .insight-grid { grid-template-columns:1fr; } }
    @media (max-width:850px) {
        [data-testid="stHorizontalBlock"] { flex-wrap:wrap !important; gap:1rem; }
        [data-testid="stHorizontalBlock"] > [data-testid="column"] {
            flex:1 1 calc(50% - .5rem) !important;
            min-width:calc(50% - .5rem) !important;
        }
    }
    @media (max-width:700px) { .overview-kpi-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } }
    @media (max-width:520px) {
        .overview-kpi-grid { grid-template-columns:1fr; }
        [data-testid="stHorizontalBlock"] > [data-testid="column"] {
            flex:1 1 100% !important;
            min-width:100% !important;
        }
        .insight-stats { grid-template-columns:1fr; }
        .page-head { padding:18px 19px; }
    }
    @media (prefers-reduced-motion:reduce) { *,*::before,*::after { transition:none !important; transform:none !important; } }
    </style>
    """,
    unsafe_allow_html=True,
)


# 4. Memuat data dan memeriksa konsistensinya
@st.cache_data(show_spinner="Memuat hasil penelitian…")
def load_csvs():
    """Membaca file hasil penelitian dari folder data."""
    return {key: pd.read_csv(DATA_DIR / filename) for key, filename in FILES.items()}


# 5. Fungsi bantu untuk format angka dan komponen tampilan
def fmt_int(value):
    """Menampilkan angka bulat dengan pemisah ribuan format Indonesia."""
    return f"{int(round(float(value))):,}".replace(",", ".")


def fmt_num(value, digits=2):
    """Menampilkan angka desimal dengan koma sebagai pemisah desimal."""
    return f"{float(value):,.{digits}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_money(value):
    """Menampilkan nilai Monetary dengan dua angka desimal."""
    return fmt_num(value, 2)


def page_header(eyebrow, title, description, basis=None):
    """Menampilkan judul, deskripsi, dan keterangan basis data halaman."""
    tag = f'<div class="basis-tag">{escape(basis)}</div>' if basis else ""
    st.markdown(
        f'<div class="page-head"><div class="eyebrow">{escape(eyebrow)}</div>'
        f'<h1>{escape(title)}</h1><p>{escape(description)}</p>{tag}</div>',
        unsafe_allow_html=True,
    )


def metric_card(container, label, value, icon, accent="#6953B8", icon_bg="#F0EDFA"):
    """Menampilkan satu kartu metrik Streamlit."""
    with container:
        st.markdown(metric_card_html(label, value, icon, accent, icon_bg), unsafe_allow_html=True)


def metric_card_html(label, value, icon, accent="#6953B8", icon_bg="#F0EDFA"):
    """Membuat isi kartu metrik dalam format HTML."""
    return (
        f'<div class="kpi-card" style="--accent:{accent};--icon-bg:{icon_bg}">'
        f'<div class="kpi-icon">{ICONS[icon]}</div>'
        f'<div class="kpi-label">{escape(str(label))}</div>'
        f'<div class="kpi-value">{escape(str(value))}</div></div>'
    )


def load_and_validate():
    """Memuat data, memeriksa kolom, lalu mencocokkan ringkasan dengan data nasabah."""
    issues = []
    try:
        data = load_csvs()
    except FileNotFoundError as exc:
        return None, [f"File tidak ditemukan: `{exc.filename or exc}`"]
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError) as exc:
        return None, [f"CSV tidak dapat dibaca: {exc}"]

    # Pastikan semua file memiliki kolom yang dibutuhkan dashboard.
    for key, required in REQUIRED.items():
        missing = sorted(required - set(data[key].columns))
        if missing:
            issues.append(f"`{FILES[key]}` tidak memiliki kolom wajib: {', '.join(missing)}.")
    if issues:
        return data, issues

    customers = data["customers"].copy()
    profiles = data["profiles"].copy()
    distribution = data["distribution"].copy()
    evaluation = data["evaluation"].copy()

    # Ubah kolom angka ke tipe numerik agar perhitungan dan grafik berjalan benar.
    numeric_columns = {
        "customers": ["Recency", "Frequency", "Monetary", "cluster_kmeans", "cluster_kmeans_sample", "cluster_kmedoids_sample"],
        "profiles": ["cluster", "jumlah_nasabah", "mean_recency", "median_recency", "mean_frequency", "median_frequency", "mean_monetary", "median_monetary", "persen_nasabah"],
        "distribution": ["cluster", "jumlah_nasabah", "persen_nasabah"],
        "evaluation": ["jumlah_cluster", "jumlah_data_training", "silhouette_score", "inertia", "runtime_detik", "agreement_persen"],
    }
    frames = {"customers": customers, "profiles": profiles, "distribution": distribution, "evaluation": evaluation}
    for key, cols in numeric_columns.items():
        for col in cols:
            before = frames[key][col].notna()
            frames[key][col] = pd.to_numeric(frames[key][col], errors="coerce")
            if (before & frames[key][col].isna()).any():
                issues.append(f"Kolom `{col}` pada `{FILES[key]}` memiliki nilai yang tidak numerik.")

    for key in ["profiles", "distribution", "evaluation"]:
        if frames[key].isna().any().any():
            issues.append(f"`{FILES[key]}` memiliki nilai kosong.")

    # Pisahkan baris yang termasuk sampel perbandingan 5.000 nasabah.
    flag = customers["is_sample_5000"].astype(str).str.strip().str.lower().map({"true": True, "false": False})
    if flag.isna().any():
        issues.append("`is_sample_5000` berisi nilai selain True/False.")
    customers["is_sample_5000"] = flag.fillna(False).astype(bool)
    sample = customers.loc[customers["is_sample_5000"]].copy()

    for name, frame in frames.items():
        data[name] = frame
    data["customers"] = customers

    if customers["customer_id"].isna().any() or customers["customer_id"].duplicated().any():
        issues.append("`customer_id` harus tersedia dan unik pada data_nasabah.csv.")
    full_columns = ["Recency", "Frequency", "Monetary", "cluster_kmeans", "segmen_kmeans", "is_sample_5000"]
    if customers[full_columns].isna().any().any():
        issues.append("Kolom RFM, penanda sampel, dan label K-Means Full Data tidak boleh kosong.")
    if (customers[["Recency", "Frequency", "Monetary"]] < 0).any().any():
        issues.append("Kolom RFM memuat nilai negatif.")
    if (customers["Frequency"] <= 0).any() or (customers["Monetary"] <= 0).any():
        issues.append("Frequency dan Monetary harus lebih besar dari nol.")

    sample_cols = ["cluster_kmeans_sample", "cluster_kmedoids_sample", "segmen_kmeans_sample", "segmen_kmedoids_sample"]
    if sample.empty:
        issues.append("Tidak ada nasabah yang ditandai sebagai anggota sampel comparison.")
    for col in sample_cols:
        expected_present = customers["is_sample_5000"]
        if not customers[col].notna().equals(expected_present):
            issues.append(f"Nilai kosong pada `{col}` tidak sesuai dengan penanda `is_sample_5000`.")
    if sample[sample_cols].isna().any().any():
        issues.append("Label K-Means/K-Medoids sampel tidak lengkap pada anggota sampel.")

    # Pastikan setiap nomor cluster selalu memiliki nama segmen yang sama.
    mapping_specs = [
        (customers, "cluster_kmeans", "segmen_kmeans", "K-Means Full Data"),
        (sample, "cluster_kmeans_sample", "segmen_kmeans_sample", "K-Means Sampel"),
        (sample, "cluster_kmedoids_sample", "segmen_kmedoids_sample", "K-Medoids Sampel"),
    ]
    for frame, cluster_col, segment_col, label in mapping_specs:
        if frame[[cluster_col, segment_col]].drop_duplicates()[cluster_col].duplicated().any():
            issues.append(f"Pemetaan cluster dan nama segmen tidak konsisten untuk {label}.")

    # Cocokkan jumlah dan profil segmen dengan baris nasabah yang menjadi sumbernya.
    expected_combos = [("K-Means", "Full Data"), ("K-Means", "Sampel 5000"), ("K-Medoids", "Sampel 5000")]
    for alg, basis in expected_combos:
        profile_rows = profiles[(profiles["algoritma"] == alg) & (profiles["basis_data"] == basis)]
        distribution_rows = distribution[(distribution["algoritma"] == alg) & (distribution["basis_data"] == basis)]
        if profile_rows.empty or distribution_rows.empty:
            issues.append(f"Profil atau distribusi untuk {alg} · {basis} tidak tersedia.")
            continue
        subset = customers if basis == "Full Data" else sample
        cluster_col, segment_col = {
            ("K-Means", "Full Data"): ("cluster_kmeans", "segmen_kmeans"),
            ("K-Means", "Sampel 5000"): ("cluster_kmeans_sample", "segmen_kmeans_sample"),
            ("K-Medoids", "Sampel 5000"): ("cluster_kmedoids_sample", "segmen_kmedoids_sample"),
        }[(alg, basis)]
        if int(profile_rows["jumlah_nasabah"].sum()) != len(subset):
            issues.append(f"Total profil {alg} · {basis} tidak sama dengan jumlah baris pada basis datanya.")
        if int(distribution_rows["jumlah_nasabah"].sum()) != len(subset):
            issues.append(f"Total distribusi {alg} · {basis} tidak sama dengan jumlah baris pada basis datanya.")

        for _, row in profile_rows.iterrows():
            group = subset[
                (subset[segment_col].astype(str) == str(row["segmen"]))
                & (subset[cluster_col].astype(float) == float(row["cluster"]))
            ]
            if len(group) != int(row["jumlah_nasabah"]):
                issues.append(f"Jumlah profil {alg} · {basis} · {row['segmen']} tidak cocok dengan data individual.")
                continue
            for feature in ["Recency", "Frequency", "Monetary"]:
                for stat in ["mean", "median"]:
                    actual = float(group[feature].agg(stat))
                    expected = float(row[f"{stat}_{feature.lower()}"])
                    # The exported profile is rounded to two decimals; allow half-cent rounding.
                    if abs(actual - expected) > 0.011:
                        issues.append(f"Profil {stat} {feature} {alg} · {basis} · {row['segmen']} tidak cocok dengan data individual.")
            actual_pct = len(group) / len(subset) * 100 if len(subset) else 0
            if round(actual_pct, 2) != round(float(row["persen_nasabah"]), 2):
                issues.append(f"Persentase profil {alg} · {basis} · {row['segmen']} tidak cocok.")

        for _, row in distribution_rows.iterrows():
            group = subset[subset[cluster_col].astype(float) == float(row["cluster"])]
            if len(group) != int(row["jumlah_nasabah"]):
                issues.append(f"Distribusi {alg} · {basis} · cluster {row['cluster']} tidak cocok dengan data individual.")
            if len(group) and not (group[segment_col].astype(str) == str(row["segmen"])).all():
                issues.append(f"Nama segmen distribusi {alg} · {basis} tidak cocok dengan label individual.")
            actual_pct = len(group) / len(subset) * 100 if len(subset) else 0
            if round(actual_pct, 2) != round(float(row["persen_nasabah"]), 2):
                issues.append(f"Persentase distribusi {alg} · {basis} · cluster {row['cluster']} tidak cocok.")

    # Periksa nilai evaluasi dan kesesuaian agreement kedua model pada sampel.
    eval_algorithms = set(evaluation["algoritma"].astype(str))
    if eval_algorithms != {"K-Means", "K-Medoids"}:
        issues.append("evaluasi_model.csv harus memuat tepat K-Means dan K-Medoids.")
    elif len(evaluation) != 2:
        issues.append("evaluasi_model.csv harus memuat satu baris per algoritma.")
    if not evaluation.empty:
        if evaluation["jumlah_data_training"].nunique() != 1 or int(evaluation["jumlah_data_training"].iloc[0]) != len(sample):
            issues.append("Ukuran training model pada evaluasi tidak cocok dengan jumlah anggota sampel yang memiliki label.")
        if evaluation[["silhouette_score", "runtime_detik", "agreement_persen"]].isna().any().any():
            issues.append("Evaluasi model memiliki metrik kosong.")
        if not evaluation["silhouette_score"].between(-1, 1).all() or (evaluation["runtime_detik"] < 0).any():
            issues.append("Silhouette atau runtime model berada di luar rentang yang valid.")
        if (evaluation["inertia"] <= 0).any():
            issues.append("Inertia evaluasi model harus lebih besar dari nol.")
        if evaluation["agreement_persen"].round(2).nunique() != 1:
            issues.append("Nilai agreement tidak konsisten antarbaris evaluasi.")
        if not sample.empty:
            sample_crosstab = pd.crosstab(sample["cluster_kmeans_sample"].astype(float), sample["cluster_kmedoids_sample"].astype(float))
            same = int(sum(sample_crosstab.loc[label, label] for label in sample_crosstab.index if label in sample_crosstab.columns))
            different = len(sample) - same
            if same < different:
                issues.append("Label cluster pada sampel tampaknya belum diselaraskan sebelum menghitung agreement.")
            agreement = same / len(sample) * 100
            reported = float(evaluation["agreement_persen"].iloc[0])
            if round(agreement, 2) != round(reported, 2):
                issues.append("Agreement label yang dihitung dari sampel tidak cocok dengan evaluasi_model.csv.")

    data["sample"] = sample
    return data, issues


# 6. Fungsi bantu untuk mengambil data dan membuat visualisasi
def subset_rows(frame, alg, basis):
    """Mengambil baris berdasarkan algoritma dan basis data."""
    return frame[(frame["algoritma"] == alg) & (frame["basis_data"] == basis)].copy()


def distribution_chart(frame, title, grouped=False):
    """Membuat grafik jumlah nasabah per segmen atau per algoritma."""
    if frame.empty:
        st.info("Distribusi belum tersedia untuk pilihan ini.")
        return
    frame = frame.sort_values("cluster")
    if grouped:
        fig = px.bar(
            frame, x="segmen", y="jumlah_nasabah", color="algoritma", barmode="group",
            text="jumlah_nasabah", color_discrete_map=ALGORITHM_COLORS,
            custom_data=["persen_nasabah", "cluster"],
        )
        fig.update_traces(hovertemplate="%{x}<br>Jumlah: %{y:,}<br>Persentase: %{customdata[0]:.2f}%<extra>%{fullData.name}</extra>")
    else:
        fig = px.bar(
            frame, x="segmen", y="jumlah_nasabah", color="segmen", text="jumlah_nasabah",
            color_discrete_map=SEGMENT_COLORS, custom_data=["persen_nasabah", "cluster"],
        )
        fig.update_traces(hovertemplate="%{x}<br>Jumlah: %{y:,}<br>Persentase: %{customdata[0]:.2f}%<extra></extra>")
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
    fig.update_layout(
        title=title, xaxis_title="Segmen", yaxis_title="Jumlah nasabah",
        plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", font=dict(family="Arial", color="#292442"),
        autosize=True, height=360,
        margin=dict(l=62, r=22, t=58, b=52),
        xaxis=dict(automargin=True), yaxis=dict(gridcolor="#EEEAF5", rangemode="tozero", automargin=True, title_standoff=10),
        legend_title="Algoritma" if grouped else None,
    )
    st.plotly_chart(fig, width="stretch", config={"responsive": True})


def profile_metric_chart(frame, mean_col, median_col, title, unit):
    """Membandingkan nilai mean dan median untuk satu fitur RFM."""
    fig = go.Figure()
    for _, row in frame.iterrows():
        segment = str(row["segmen"])
        color = SEGMENT_COLORS.get(segment, "#6953B8")
        fig.add_trace(go.Bar(
            name=f"{segment} · mean", x=[segment], y=[row[mean_col]], marker_color=color, opacity=.6,
            legendgroup=segment, hovertemplate=f"{segment}<br>Rata-rata: %{{y:,.2f}} {unit}<extra></extra>",
        ))
        fig.add_trace(go.Bar(
            name=f"{segment} · median", x=[segment], y=[row[median_col]], marker_color=color,
            legendgroup=segment, hovertemplate=f"{segment}<br>Median: %{{y:,.2f}} {unit}<extra></extra>",
        ))
    fig.update_layout(
        title=title, barmode="group", xaxis_title="", yaxis_title=unit,
        plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", font=dict(family="Arial", color="#292442"),
        autosize=True, height=330,
        margin=dict(l=54, r=18, t=52, b=36),
        xaxis=dict(automargin=True), yaxis=dict(gridcolor="#EEEAF5", rangemode="tozero", automargin=True, title_standoff=8),
        legend_title="Ukuran",
    )
    st.plotly_chart(fig, width="stretch", config={"responsive": True})


def styled_table(frame):
    """Memberi warna dan jarak yang konsisten pada header dan isi tabel."""
    return frame.style.set_table_styles([
        {"selector": "th.col_heading", "props": [
            ("background-color", "#6953B8"), ("color", "#FFFFFF"),
            ("font-weight", "700"), ("border-color", "#6953B8"), ("padding", "9px 11px"),
        ]},
        {"selector": "td", "props": [
            ("background-color", "#FFFFFF"), ("color", "#38344A"),
            ("border-color", "#E7E2EF"), ("padding", "8px 11px"),
        ]},
    ], overwrite=False)


# 7. Isi masing-masing halaman dashboard
def render_overview(data):
    """Menampilkan ringkasan hasil K-Means Full Data."""
    customers, profiles = data["customers"], data["profiles"]
    full_profile = subset_rows(profiles, "K-Means", "Full Data").sort_values("cluster")
    full_distribution = subset_rows(data["distribution"], "K-Means", "Full Data")
    n_clusters = full_distribution["cluster"].nunique()

    page_header(
        "Ringkasan penelitian", "Overview",
        "Segmentasi utama menggambarkan seluruh nasabah RFM menggunakan hasil K-Means Full Data.",
        f"Segmentasi utama · K-Means Full Data · {fmt_int(len(customers))} nasabah",
    )
    st.markdown("#### Hasil utama K-Means Full Data")
    metrics = [
        ("Nasabah Full Data", fmt_int(len(customers)), "customers", "#6953B8", "#F0EDFA"),
        ("Jumlah cluster", fmt_int(n_clusters), "clusters", "#D39235", "#FBF3E6"),
        ("Silhouette K-Means Full Data", fmt_num(KMEANS_FULL_DATA_SILHOUETTE, 4), "score", "#8975CE", "#F2EFFB"),
        ("Elbow (Inertia) K-Means Full Data", fmt_num(KMEANS_FULL_DATA_INERTIA, 2), "score", "#6953B8", "#F0EDFA"),
        ("Periode transaksi", "2019–2023", "period", "#8975CE", "#F2EFFB"),
    ]
    st.markdown(
        f'<div class="overview-kpi-grid">{"".join(metric_card_html(*metric) for metric in metrics)}</div>',
        unsafe_allow_html=True,
    )
    st.caption("Nilai Silhouette dan Inertia pada kartu ini dihitung untuk K-Means Full Data dengan 2 cluster. Pada halaman Model Comparison, kedua metrik dihitung dari sampel 5.000 nasabah yang sama untuk K-Means dan K-Medoids.")

    left, right = st.columns([1.1, .9], gap="large")
    with left:
        distribution_chart(full_distribution, "Distribusi K-Means Full Data")
    with right:
        st.markdown("#### Profil segmen K-Means Full Data")
        for _, row in full_profile.iterrows():
            segment = escape(str(row["segmen"]))
            color = SEGMENT_COLORS.get(str(row["segmen"]), "#6953B8")
            st.markdown(
                f'<div class="segment-summary"><div class="eyebrow" style="color:{color}">K-Means · Full Data</div>'
                f'<h3>{segment}</h3><b>{fmt_int(row["jumlah_nasabah"])}</b> nasabah · {fmt_num(row["persen_nasabah"])}%'
                f'<p class="muted">Mean RFM: Recency {fmt_num(row["mean_recency"])} hari · '
                f'Frequency {fmt_num(row["mean_frequency"])} transaksi · Monetary {fmt_money(row["mean_monetary"])}</p></div>',
                unsafe_allow_html=True,
            )
    st.info("Recency mengacu pada 1 Januari 2024. Halaman Model Comparison menyajikan evaluasi K-Means dan K-Medoids pada sampel 5.000 nasabah yang sama agar perbandingan kedua algoritma menggunakan basis data yang setara.")


def render_segmentation(data):
    """Menampilkan distribusi, profil RFM, dan eksplorasi nasabah."""
    customers, profiles = data["customers"], data["profiles"]
    profile_all = subset_rows(profiles, "K-Means", "Full Data").sort_values("cluster")
    distribution_all = subset_rows(data["distribution"], "K-Means", "Full Data")
    page_header(
        "Eksplorasi hasil", "Customer Segmentation",
        "Distribusi, profil RFM, dan baris nasabah untuk segmentasi utama K-Means Full Data.",
        "Halaman ini hanya memakai label K-Means Full Data",
    )
    options = ["Semua segmen"] + profile_all["segmen"].astype(str).tolist()
    selected = st.selectbox("Pilih segmen", options)
    profile = profile_all if selected == "Semua segmen" else profile_all[profile_all["segmen"] == selected]
    distribution = distribution_all if selected == "Semua segmen" else distribution_all[distribution_all["segmen"] == selected]
    a, b = st.columns([.9, 1.1], gap="large")
    with a:
        distribution_chart(distribution, "Anggota segmen · K-Means Full Data")
    with b:
        st.markdown("#### Ringkasan profil RFM")
        table = profile[[
            "segmen", "cluster", "jumlah_nasabah", "persen_nasabah", "mean_recency", "median_recency",
            "mean_frequency", "median_frequency", "mean_monetary", "median_monetary",
        ]].rename(columns={
            "segmen": "Segmen", "cluster": "Cluster", "jumlah_nasabah": "Nasabah", "persen_nasabah": "Nasabah (%)",
            "mean_recency": "Recency · mean (hari)", "median_recency": "Recency · median (hari)",
            "mean_frequency": "Frequency · mean", "median_frequency": "Frequency · median",
            "mean_monetary": "Monetary · mean", "median_monetary": "Monetary · median",
        })
        st.dataframe(styled_table(table), hide_index=True, width="stretch")

    st.markdown("#### Perbandingan mean dan median")
    st.caption("Tiap fitur memakai skala sendiri karena satuan dan rentang Recency, Frequency, dan Monetary berbeda.")
    chart_cols = st.columns(3, gap="medium")
    charts = [
        ("mean_recency", "median_recency", "Recency", "hari"),
        ("mean_frequency", "median_frequency", "Frequency", "transaksi"),
        ("mean_monetary", "median_monetary", "Monetary", "nominal pada data"),
    ]
    for col, (mean_col, median_col, title, unit) in zip(chart_cols, charts):
        with col:
            profile_metric_chart(profile, mean_col, median_col, title, unit)

    st.markdown("#### Eksplorasi data individual · Full Data")
    st.caption("Filter dan tabel ini menggunakan label K-Means Full Data. Pembatasan jumlah baris hanya mengatur tampilan dan tidak mengubah hasil model.")
    full_rows = customers if selected == "Semua segmen" else customers[customers["segmen_kmeans"] == selected]
    c1, c2, c3 = st.columns([1, 1.05, 1.2], gap="medium")
    with c1:
        limit = st.selectbox("Baris tabel", [100, 500, 1000, 5000], index=1)
    with c2:
        st.markdown('<div class="controls-align-spacer"></div>', unsafe_allow_html=True)
        show_id = st.checkbox("Tampilkan customer_id", value=False)
    with c3:
        if show_id:
            search_id = st.text_input("Cari customer_id")
        else:
            search_id = ""
            st.caption("ID disembunyikan secara default")
    if show_id and search_id.strip():
        full_rows = full_rows[full_rows["customer_id"].astype(str).str.contains(search_id.strip(), regex=False)]
    if full_rows.empty:
        st.info("Tidak ada nasabah yang cocok dengan filter.")
    else:
        shown = full_rows.sample(n=min(int(limit), len(full_rows)), random_state=42) if len(full_rows) > limit else full_rows
        total_pages = (len(shown) + TABLE_PAGE_SIZE - 1) // TABLE_PAGE_SIZE
        page_options = list(range(1, total_pages + 1))
        selected_page = st.selectbox(
            "Halaman tabel",
            page_options,
            format_func=lambda page_number: f"Halaman {page_number} dari {total_pages}",
        )
        start = (selected_page - 1) * TABLE_PAGE_SIZE
        page_rows = shown.iloc[start:start + TABLE_PAGE_SIZE]
        columns = ["Recency", "Frequency", "Monetary", "cluster_kmeans", "segmen_kmeans"]
        labels = {"Recency": "Recency (hari)", "Frequency": "Frequency (transaksi)", "Monetary": "Monetary (nominal)", "cluster_kmeans": "Cluster K-Means Full Data", "segmen_kmeans": "Segmen K-Means Full Data"}
        if show_id:
            columns.insert(0, "customer_id")
            labels["customer_id"] = "Customer ID"
        table = page_rows[columns].rename(columns=labels).reset_index(drop=True)
        st.dataframe(
            styled_table(table), hide_index=True, width="stretch", height=3650, row_height=35,
            column_config={"Monetary (nominal)": st.column_config.NumberColumn(format="%.2f")},
        )
        end = min(start + len(page_rows), len(shown))
        st.caption(
            f"Menampilkan baris {fmt_int(start + 1)}–{fmt_int(end)} dari {fmt_int(len(shown))} pilihan, "
            f"dari {fmt_int(len(full_rows))} nasabah Full Data yang sesuai filter."
        )


def insight_text(profile, other):
    """Menyusun ringkasan karakteristik RFM dibanding segmen lainnya."""
    def compare(col):
        a, b = float(profile[col]), float(other[col])
        return "lebih rendah" if a < b else "lebih tinggi" if a > b else "setara"

    return (
        f"Median Recency {fmt_num(profile['median_recency'], 0)} hari "
        f"({compare('median_recency')} daripada {other['segmen']}), "
        f"median Frequency {fmt_num(profile['median_frequency'], 0)} transaksi "
        f"({compare('median_frequency')} daripada {other['segmen']}), dan "
        f"median Monetary {fmt_money(profile['median_monetary'])} nominal "
        f"({compare('median_monetary')} daripada {other['segmen']})."
    )


def render_insights(data):
    """Menampilkan karakteristik segmen dan rekomendasi bisnis."""
    profiles = subset_rows(data["profiles"], "K-Means", "Full Data").sort_values("cluster")
    page_header(
        "Karakteristik dan implikasi", "Segment Insights & Business Recommendations",
        "Interpretasi dan usulan strategi berikut mengacu pada profil K-Means Full Data; efektivitas rekomendasi belum diuji.",
        "Basis interpretasi · K-Means Full Data",
    )
    recommendation_map = {
        "Aktif": {
            "icon": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="6.5"/><path d="m8.2 13.1-1.7 8 5.5-3 5.5 3-1.7-8"/><path d="m12 4.8 1 2 2.2.3-1.6 1.6.4 2.2-2-1-2 1 .4-2.2-1.6-1.6 2.2-.3z"/></svg>',
            "title": "Strategi Retensi dan Peningkatan Loyalitas",
            "items": [
                "Memberikan poin atau reward berdasarkan frekuensi transaksi.",
                "Memberikan promosi berdasarkan kategori transaksi yang sering digunakan, seperti Retail, Food & Dining, dan E-Commerce.",
                "Memberikan penawaran khusus atau program apresiasi yang meningkatkan keterlibatan untuk mempertahankan aktivitas transaksi.",
                "Menawarkan produk atau layanan perbankan tambahan yang relevan dengan kebutuhan nasabah (cross-selling).",
            ],
        },
        "Pasif": {
            "icon": '<svg viewBox="0 0 24 24"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9"/><path d="M10 21h4M19 3.5 21 2M5 3.5 3 2"/></svg>',
            "title": "Strategi Reaktivasi dan Peningkatan Aktivitas",
            "items": [
                "Mengirimkan notifikasi atau penawaran khusus untuk mendorong nasabah kembali bertransaksi.",
                "Memberikan cashback atau potongan biaya untuk mendorong transaksi berikutnya.",
                "Mempermudah transaksi melalui Mobile App dan Web.",
                "Memberikan pengingat atau penawaran personal berdasarkan riwayat transaksi sebelumnya.",
            ],
        },
    }
    cards = []
    for _, profile in profiles.iterrows():
        segment = str(profile["segmen"])
        recommendation = recommendation_map.get(segment)
        if not recommendation:
            continue
        other_rows = profiles[profiles["segmen"] != segment]
        other = other_rows.iloc[0] if not other_rows.empty else profile
        accent = SEGMENT_COLORS.get(segment, "#6953B8")
        pastel = "#F1EDFA" if segment == "Aktif" else "#FCF5E9"
        edge = "#DED6F0" if segment == "Aktif" else "#F0E0C4"
        bullets = "".join(f"<li>{escape(item)}</li>" for item in recommendation["items"])
        cards.append(
            f'<article class="insight-card" style="--card-bg:{pastel};--card-edge:{edge};--accent:{accent}">'
            f'<div class="insight-top"><div class="insight-icon" style="--icon-bg:{"#E7E0F5" if segment == "Aktif" else "#F7EBD5"};--accent:{accent}">{recommendation["icon"]}</div>'
            f'<div><div class="insight-kicker">Cluster {fmt_int(profile["cluster"])} · K-Means Full Data</div>'
            f'<div class="insight-title">{escape(segment)}</div></div></div>'
            f'<div><b>{fmt_int(profile["jumlah_nasabah"])}</b> nasabah · {fmt_num(profile["persen_nasabah"])}%</div>'
            f'<div class="insight-stats">'
            f'<div class="insight-stat"><div class="insight-stat-label">Recency · median</div><div class="insight-stat-value">{fmt_num(profile["median_recency"], 0)} hari</div></div>'
            f'<div class="insight-stat"><div class="insight-stat-label">Frequency · median</div><div class="insight-stat-value">{fmt_num(profile["median_frequency"], 0)} transaksi</div></div>'
            f'<div class="insight-stat"><div class="insight-stat-label">Monetary · median</div><div class="insight-stat-value">{fmt_money(profile["median_monetary"])}</div></div></div>'
            f'<div class="section-title">Karakteristik berdasarkan profil RFM</div>'
            f'<div class="context-box">{escape(insight_text(profile, other))}</div>'
            f'<div class="section-title">Rekomendasi bisnis</div>'
            f'<div class="recommendation-title">{escape(recommendation["title"])}</div>'
            f'<ul class="recommendations">{bullets}</ul></article>'
        )
    st.markdown(f'<div class="insight-grid">{"".join(cards)}</div>', unsafe_allow_html=True)
    st.info("Berdasarkan analisis transaksi, Retail, Food & Dining, dan E-Commerce termasuk kategori dengan proporsi terbesar pada segmen Aktif. Rekomendasi ini merupakan usulan dan efektivitasnya tetap perlu diuji.")


def render_comparison(data):
    """Menampilkan perbandingan K-Means dan K-Medoids pada sampel."""
    evaluation = data["evaluation"].set_index("algoritma")
    km, med = evaluation.loc["K-Means"], evaluation.loc["K-Medoids"]
    sample, profiles = data["sample"], data["profiles"]
    n_sample = len(sample)
    agreement_count = int((sample["cluster_kmeans_sample"].astype(float) == sample["cluster_kmedoids_sample"].astype(float)).sum())
    agreement = agreement_count / n_sample * 100 if n_sample else 0
    page_header(
        "Perbandingan algoritma", "Model Comparison",
        "Perbandingan K-Means dan K-Medoids yang keduanya dilatih pada nasabah sampel yang sama.",
        f"Hanya perbandingan Sampel · {fmt_int(n_sample)} nasabah · tidak mewakili segmentasi Full Data",
    )
    st.markdown("#### Metrik model · Sampel 5000")
    metrics = [
        ("Silhouette · K-Means Sampel", fmt_num(km["silhouette_score"], 4), "score", "#6953B8", "#F0EDFA"),
        ("Silhouette · K-Medoids Sampel", fmt_num(med["silhouette_score"], 4), "medoid", "#D39235", "#FBF3E6"),
        ("Inertia · K-Means Sampel", fmt_num(km["inertia"], 4), "score", "#6953B8", "#F0EDFA"),
        ("Inertia · K-Medoids Sampel", fmt_num(med["inertia"], 4), "medoid", "#D39235", "#FBF3E6"),
        ("Agreement label", f"{fmt_num(agreement)}%", "agreement", "#8975CE", "#F2EFFB"),
    ]
    for col, (label, value, icon, accent, icon_bg) in zip(st.columns(5, gap="small"), metrics):
        metric_card(col, label, value, icon, accent, icon_bg)

    rt_cols = st.columns(2, gap="small")
    metric_card(rt_cols[0], "Runtime K-Means · Sampel", f"{fmt_num(km['runtime_detik'], 6)} detik", "runtime", "#6953B8", "#F0EDFA")
    metric_card(rt_cols[1], "Runtime K-Medoids · Sampel", f"{fmt_num(med['runtime_detik'], 6)} detik", "runtime", "#D39235", "#FBF3E6")
    st.caption("Runtime diukur saat kedua model dilatih dengan 5.000 nasabah yang sama. Waktu komputasi dapat berubah sesuai lingkungan yang digunakan.")

    score_data = evaluation.reset_index()
    score_col, inertia_col = st.columns(2, gap="medium")
    with score_col:
        silhouette_chart = px.bar(
            score_data, x="algoritma", y="silhouette_score", color="algoritma", text="silhouette_score",
            color_discrete_map=ALGORITHM_COLORS,
        )
        silhouette_chart.update_traces(texttemplate="%{text:.4f}", textposition="outside", cliponaxis=False)
        silhouette_chart.update_layout(
            title="Silhouette pada subset evaluasi yang sama", showlegend=False,
            xaxis_title="", yaxis_title="Silhouette Score",
            autosize=True, height=350,
            xaxis=dict(automargin=True),
            yaxis=dict(range=[0, max(.4, float(score_data["silhouette_score"].max()) * 1.2)], gridcolor="#EEEAF5", automargin=True, title_standoff=8),
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", font=dict(family="Arial", color="#292442"),
            margin=dict(l=58, r=20, t=58, b=42),
        )
        st.plotly_chart(silhouette_chart, width="stretch", config={"responsive": True})

    with inertia_col:
        inertia_chart = px.bar(
            score_data, x="algoritma", y="inertia", color="algoritma", text="inertia",
            color_discrete_map=ALGORITHM_COLORS,
        )
        inertia_chart.update_traces(texttemplate="%{text:,.2f}", textposition="outside", cliponaxis=False)
        inertia_chart.update_layout(
            title="Elbow (Inertia) pada subset evaluasi yang sama", showlegend=False,
            xaxis_title="", yaxis_title="Inertia",
            autosize=True, height=350,
            xaxis=dict(automargin=True),
            yaxis=dict(range=[0, float(score_data["inertia"].max()) * 1.2], gridcolor="#EEEAF5", automargin=True, title_standoff=8),
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", font=dict(family="Arial", color="#292442"),
            margin=dict(l=58, r=20, t=58, b=42),
        )
        st.plotly_chart(inertia_chart, width="stretch", config={"responsive": True})

    delta = abs(float(km["silhouette_score"]) - float(med["silhouette_score"]))
    st.info(f"Selisih Silhouette {fmt_num(delta, 4)}. Interpretasikan bersama konteks data dan metode; jangan menganggap selisih ini sebagai bukti keunggulan substantif.")
    st.caption("Inertia dibaca bersama Silhouette. Inertia yang lebih kecil berarti titik lebih rapat ke pusat cluster, tetapi hanya dapat dibandingkan pada data dan K yang sama. Inertia Full Data tidak sebanding dengan Inertia sampel. Jangan menyimpulkan satu algoritma lebih baik hanya dari selisih Inertia.")

    st.markdown("#### Ringkasan metodologi perbandingan")
    summary = pd.DataFrame([
        {"Algoritma": alg, "Basis": "Sampel 5000", "Jumlah cluster": int(row["jumlah_cluster"]),
         "Data training": fmt_int(row["jumlah_data_training"]), "Data evaluasi Silhouette": fmt_int(n_sample),
         "Silhouette": fmt_num(row["silhouette_score"], 4), "Inertia (Elbow)": fmt_num(row["inertia"], 4),
         "Runtime fit": f"{fmt_num(row['runtime_detik'], 6)} detik",
         "Pusat cluster": row["pusat_klaster"]}
        for alg, row in [("K-Means", km), ("K-Medoids", med)]
    ])
    st.dataframe(styled_table(summary), hide_index=True, width="stretch")
    st.caption("Centroid adalah titik rata-rata anggota cluster. Medoid adalah salah satu nasabah aktual yang mewakili cluster.")
    st.info("Notebook menggunakan Recency, log1p(Frequency), dan log1p(Monetary), lalu StandardScaler. K-Means dan K-Medoids pada halaman ini memakai 5.000 baris sampel yang sama pada representasi RFM berskala tersebut.")

    st.markdown("#### Distribusi label pada sampel yang sama")
    sample_distribution = subset_rows(data["distribution"], "K-Means", "Sampel 5000").copy()
    sample_distribution = pd.concat([
        sample_distribution,
        subset_rows(data["distribution"], "K-Medoids", "Sampel 5000"),
    ], ignore_index=True)
    distribution_chart(sample_distribution, "Distribusi cluster · K-Means vs K-Medoids Sampel 5000", grouped=True)

    sample_profiles = profiles[profiles["basis_data"] == "Sampel 5000"].copy()
    sample_profiles["model"] = sample_profiles["algoritma"]
    sample_profiles["segmen / cluster"] = sample_profiles.apply(lambda row: f"{row['segmen']} · {fmt_int(row['cluster'])}", axis=1)
    wide = sample_profiles.pivot(index="segmen / cluster", columns="model", values=["median_recency", "median_frequency", "median_monetary"])
    wide.columns = [f"{metric.replace('median_', '').capitalize()} · {alg}" for metric, alg in wide.columns]
    st.markdown("#### Profil median RFM · Sampel 5000")
    st.dataframe(styled_table(wide.reset_index()), hide_index=True, width="stretch")

    st.markdown("#### Agreement dan tabulasi silang")
    st.caption(f"Penomoran cluster K-Medoids diselaraskan dengan K-Means agar kelompok yang paling mirip memakai nomor yang sama. Setelah penyelarasan, kedua model memberi label sama kepada {fmt_int(agreement_count)} dari {fmt_int(n_sample)} nasabah ({fmt_num(agreement)}%).")
    cross = pd.crosstab(sample["cluster_kmeans_sample"].astype(int), sample["cluster_kmedoids_sample"].astype(int))
    cluster_ids = sorted(set(cross.index).union(cross.columns))
    cross = cross.reindex(index=cluster_ids, columns=cluster_ids, fill_value=0)
    fig = px.imshow(
        cross, text_auto=True, aspect="auto", color_continuous_scale=["#F4F2FA", "#6953B8"],
        labels={"x": "Cluster K-Medoids (Sampel)", "y": "Cluster K-Means (Sampel)", "color": "Nasabah"},
        x=[f"Cluster {i}" for i in cluster_ids], y=[f"Cluster {i}" for i in cluster_ids],
    )
    fig.update_layout(autosize=True, height=360, plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", font=dict(family="Arial", color="#292442"), margin=dict(l=55, r=20, t=25, b=45))
    st.plotly_chart(fig, width="stretch", config={"responsive": True})
    st.caption("Setiap sel menunjukkan jumlah nasabah dengan pasangan label cluster pada dua model. K-Means Full Data tidak digunakan dalam tabel silang ini.")


def main():
    """Menjalankan validasi, navigasi, dan halaman yang dipilih pengguna."""
    # Jangan tampilkan halaman jika file hasil penelitian belum valid.
    try:
        data, validation_issues = load_and_validate()
    except Exception as exc:
        st.error(f"Dashboard tidak dapat membaca atau memvalidasi CSV: {exc}")
        st.stop()

    if validation_issues:
        st.error("Validasi menemukan ketidaksesuaian. Bagian dashboard yang bergantung pada data ini tidak ditampilkan.")
        for issue in validation_issues:
            st.write(f"- {issue}")
        st.stop()

    # Navigasi dan informasi jumlah nasabah ditampilkan di sidebar.
    with st.sidebar:
        st.markdown("<div class='eyebrow'>Dashboard penelitian</div>", unsafe_allow_html=True)
        st.markdown("## Analisis RFM")
        st.caption("Perbandingan K-Means dan K-Medoids")
        page = st.radio("Navigasi", PAGES, label_visibility="collapsed")
        st.markdown("---")
        st.caption(f"Nasabah Full Data · {fmt_int(len(data['customers']))}")
        st.caption(f"Sampel comparison · {fmt_int(len(data['sample']))}")

    # Tampilkan isi sesuai halaman yang dipilih.
    if page == "Overview":
        render_overview(data)
    elif page == "Customer Segmentation":
        render_segmentation(data)
    elif page == "Segment Insights & Business Recommendations":
        render_insights(data)
    else:
        render_comparison(data)

    st.markdown("---")


# Titik awal aplikasi saat dijalankan Streamlit.
if __name__ == "__main__":
    main()
