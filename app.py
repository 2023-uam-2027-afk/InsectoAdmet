
import streamlit as st
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Draw
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors

st.set_page_config(
    page_title="InsectoADMET",
    page_icon="🧬",
    layout="wide"
)

# ---------------- PAGE DESIGN ----------------


st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 100% 0%, rgba(35, 78, 150, 0.12), transparent 28rem),
        #0d1324;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1180px;
    padding: 1.25rem 2rem 3rem;
}

h1, h2, h3 {
    color: #ff963c !important;
}

p, label, .stMarkdown {
    color: #dbe3f1;
}

[data-testid="stMetricLabel"] {
    color: #b9c4d6 !important;
}

[data-testid="stMetricValue"] {
    color: #ff963c !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1b2940, #172238);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #2c3b56;
    box-shadow: 0 12px 30px rgba(2, 8, 23, 0.18);
}

.stButton button {
    background-color: #ff963c;
    color: #10141d;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    padding: 0.55rem 1.1rem;
}

/* Make information and success messages readable */
[data-testid="stAlert"] {
    color: #172033 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div {
    color: #172033 !important;
}


/* Dark input fields */
.stTextArea textarea,
.stTextInput input,
.stNumberInput input {
    background-color: #202938 !important;
    color: #ffffff !important;
    border: 1px solid #536176 !important;
    border-radius: 9px !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Input labels */
.stTextArea label,
.stTextInput label {
    color: #ffffff !important;
}

/* Code and SMILES display boxes */
[data-testid="stCode"],
[data-testid="stCodeBlock"] {
    background-color: #202938 !important;
    border: 1px solid #536176 !important;
    border-radius: 9px !important;
}

[data-testid="stCode"] pre,
[data-testid="stCodeBlock"] pre,
[data-testid="stCode"] code {
    color: #ffffff !important;
    background-color: #202938 !important;
}

/* Dropdown */
[data-baseweb="select"] > div {
    background-color: #202938 !important;
    color: #ffffff !important;
}

[data-baseweb="select"] * {
    color: #ffffff !important;
}

/* Streamlit top header */
[data-testid="stHeader"] {
    background-color: #10141d !important;
}

/* Keep molecular structure image area dark */
[data-testid="stImage"] {
    background-color: #202938;
    padding: 10px;
    border-radius: 10px;
}

[data-testid="stHeader"] {
    display: none;
}

.app-header {
    background: linear-gradient(135deg, #16243a 0%, #111a2c 100%);
    border: 1px solid #263650;
    border-radius: 18px;
    padding: 22px 28px 18px;
    margin-bottom: 14px;
    box-shadow: 0 18px 45px rgba(3, 8, 20, 0.22);
}

.brand-row {
    display: flex;
    align-items: center;
    gap: 14px;
}

.brand-mark {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    background: linear-gradient(135deg, #ffad5c, #f27935);
    color: #10141d;
    font-size: 24px;
    box-shadow: 0 8px 22px rgba(242, 121, 53, 0.22);
}

.brand-name {
    color: #ff963c;
    font-size: 31px;
    line-height: 1;
    font-weight: 800;
    letter-spacing: -0.8px;
}

.brand-subtitle {
    color: #9daac0;
    font-size: 14px;
    margin-top: 7px;
}

.nav-shell {
    background: #111a2c;
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 8px 10px;
    margin-bottom: 18px;
}

div[data-testid="stRadio"] > div {
    gap: 8px;
    flex-wrap: nowrap;
}

div[data-testid="stRadio"] label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 9px;
    padding: 8px 12px;
    margin: 0;
    transition: all 0.18s ease;
}

div[data-testid="stRadio"] label:has(input:checked) {
    background: #26344c;
    border-color: #3a4a66;
    color: #ffffff;
}

div[data-testid="stRadio"] label:hover {
    background: #1d2940;
}

div[data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {
    color: #e8edf6;
    font-weight: 600;
}

.hero-card {
    background:
        linear-gradient(120deg, rgba(29, 51, 86, 0.94), rgba(20, 31, 53, 0.82)),
        #17243a;
    border: 1px solid #2a3a56;
    border-radius: 18px;
    padding: 34px 38px;
    min-height: 220px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    margin: 8px 0 20px;
}

.hero-card h1 {
    font-size: 42px;
    margin: 0 0 24px;
}

.hero-card h2 {
    font-size: 28px;
    margin: 0 0 12px;
}

.hero-card p {
    color: #cbd6e8;
    font-size: 17px;
    margin: 0;
}

.content-card {
    background: #151f32;
    border: 1px solid #293850;
    border-radius: 16px;
    padding: 22px;
    margin: 12px 0;
}

@media (max-width: 900px) {
    .block-container {
        padding: 1rem;
    }

    div[data-testid="stRadio"] > div {
        overflow-x: auto;
    }

    .brand-name {
        font-size: 26px;
    }

    .hero-card {
        padding: 28px 24px;
    }

    .hero-card h1 {
        font-size: 34px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- RESEARCH DATA ----------------

docking_data = {
    "Campesterol": -11.18,
    "Meliantriol": -11.14,
    "Uscharin": -9.302
}


# ---------------- TOP NAVIGATION ----------------
st.markdown("""
<div class="app-header">
    <div class="brand-row">
        <div class="brand-mark">🧬</div>
        <div>
            <div class="brand-name">InsectoADMET</div>
            <div class="brand-subtitle">Insect-specific computational screening </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

pages = [
    "Dashboard",
    "Chemical Analysis",
    "Docking Results",
    "Interaction Analysis",
    "Research Report",
    "ADMET Analysis",
    "About Project"
]

st.markdown('<div class="nav-shell">', unsafe_allow_html=True)
page = st.radio("Navigation", pages, horizontal=True, label_visibility="collapsed")
st.markdown('</div>', unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------


if page == "Dashboard":

    st.markdown("""
    <section class="hero-card">
        <h1>InsectoADMET</h1>
        <h2>AI-assisted insect-specific chemical screening</h2>
        <p>An integrated computational research platform designed to investigate candidate compounds against insect-specific molecular targets.</p>
    </section>
    """, unsafe_allow_html=True)

    st.subheader("Research Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Target Organism", "Whitefly")
    col2.metric("Molecular Target", "EcR")
    col3.metric("Candidate Compounds", "3")

    st.subheader("Candidate Compound Screening")

    data = pd.DataFrame([
        {"Compound": "Campesterol", "Docking Score": -11.18},
        {"Compound": "Meliantriol", "Docking Score": -11.14},
        {"Compound": "Uscharin", "Docking Score": -9.302}
    ])

    st.dataframe(data, use_container_width=True)

    st.subheader("Research Workflow")

    steps = [
        "Chemical structure analysis",
        "Physicochemical descriptor calculation",
        "Molecular docking",
        "Protein-ligand interaction analysis",
        "ADMET model integration",
        "Biological outcome interpretation"
    ]

    for i, step in enumerate(steps, 1):
        st.write(f"**{i}.** {step}")

    st.info(
        "Current proof-of-concept: Bemisia tabaci "
        "(Whitefly) Ecdysone Receptor (EcR), "
        "with three candidate compounds."
    )

    st.caption(
        "Research prototype | Computational screening | 2026"
    )


# ---------------- CHEMICAL ANALYSIS ----------------



elif page == "Chemical Analysis":

    st.title("Chemical Analysis")
    st.write("Calculate molecular properties using RDKit.")

    compound = st.selectbox(
        "Select compound",
        ["Meliantriol", "Campesterol", "Uscharin", "Other"]
    )

    smiles = st.text_area(
        "Enter compound SMILES",
        placeholder="Paste the compound SMILES here"
    )

    if st.button("Analyze Compound", type="primary"):

        if not smiles.strip():
            st.warning("Please enter a SMILES string.")
        else:
            mol = Chem.MolFromSmiles(smiles.strip())

            if mol is None:
                st.error("Invalid SMILES. Please check your input.")

            else:
                st.success("Chemical analysis completed!")

                st.subheader("Molecular Structure")

                st.image(
                    Draw.MolToImage(mol, size=(400, 400))
                )

                st.subheader("Physicochemical Properties")

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Molecular Weight",
                    f"{Descriptors.MolWt(mol):.2f} g/mol"
                )

                c2.metric(
                    "LogP",
                    f"{Crippen.MolLogP(mol):.2f}"
                )

                c3.metric(
                    "TPSA",
                    f"{rdMolDescriptors.CalcTPSA(mol):.2f} Å²"
                )

                c4, c5, c6 = st.columns(3)

                c4.metric("Heavy Atoms", mol.GetNumHeavyAtoms())

                c5.metric(
                    "H-Bond Donors",
                    rdMolDescriptors.CalcNumHBD(mol)
                )

                c6.metric(
                    "H-Bond Acceptors",
                    rdMolDescriptors.CalcNumHBA(mol)
                )

                st.info(
                    "These are calculated chemical descriptors, "
                    "not experimental ADMET predictions."
                )

# ---------------- DOCKING RESULTS ----------------


elif page == "Docking Results":

    st.title("Molecular Docking Analysis")

    st.write(
        "Computational screening of candidate compounds "
        "against the Whitefly Ecdysone Receptor (EcR)."
    )

    st.info(
        "Target: Bemisia tabaci EcR | PDB: 1Z5X | Chain E"
    )

    # Actual research results
    df = pd.DataFrame({
        "Compound": [
            "Campesterol",
            "Meliantriol",
            "Uscharin"
        ],
        "Docking Score (kcal/mol)": [
            -11.18,
            -11.14,
            -9.302
        ]
    })

    st.subheader("Candidate Compound Comparison")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Docking Score Visualization")

    chart_df = df.set_index("Compound")

    st.bar_chart(
        chart_df,
        horizontal=True
    )

    st.caption(
        "More negative scores indicate more favorable "
        "predicted scores within the Vina scoring function."
    )

    st.divider()

    st.subheader("Docking Validation")

    col1, col2 = st.columns(2)

    col1.metric(
        "Reference Ligand",
        "Ponasterone A"
    )

    col2.metric(
        "Redocking RMSD",
        "0.471 Å"
    )

    st.success(
        "Reference ligand redocking achieved an RMSD "
        "of approximately 0.47 Å."
    )

    with st.expander("View docking methodology"):

        st.write("""
        - Protein: EcR Chain E
        - PDB structure: 1Z5X
        - Reference ligand: Ponasterone A (P1A)
        - Docking software: AutoDock Vina 1.2.5
        - Scoring function: Vina
        - Exhaustiveness: 32
        - Receptor: Rigid
        - Three candidate compounds evaluated.
        """)

    st.warning(
        "Docking scores are computational estimates. "
        "They do not establish experimental binding affinity, "
        "insecticidal efficacy, or receptor activation/inhibition. "
        "The P1A historical score used a different Vina build "
        "and should not be directly compared with these scores."
    )


# ---------------- INTERACTIONS ----------------


elif page == "Interaction Analysis":

    st.title("Protein-Ligand Interaction Analysis")

    st.write(
        "Analysis of predicted molecular interactions "
        "between candidate compounds and Whitefly EcR."
    )

    st.info(
        "Analysis software: Protein-Ligand Interaction Profiler (PLIP 3.0.1)"
    )

    st.subheader("Analysis Details")

    col1, col2, col3 = st.columns(3)

    col1.metric("Protein", "EcR Chain E")
    col2.metric("Ligand", "Meliantriol")
    col3.metric("Software", "PLIP 3.0.1")

    st.divider()

    st.subheader("Interaction Detection Results")

    st.warning(
        "Initial PLIP analysis completed, but zero interactions "
        "were detected in the generated report. Structure and "
        "ligand connectivity validation is still in progress."
    )

    interaction_types = pd.DataFrame({
        "Interaction Type": [
            "Hydrogen Bonds",
            "Hydrophobic Interactions",
            "Salt Bridges",
            "Pi Stacking",
            "Pi-Cation Interactions",
            "Water Bridges"
        ],
        "Status": [
            "Not detected",
            "Not detected",
            "Not detected",
            "Not detected",
            "Not detected",
            "Not detected"
        ]
    })

    st.dataframe(
        interaction_types,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Research Interpretation")

    st.write("""
    Protein-ligand interaction analysis is used to investigate
    the predicted molecular contacts between a candidate
    compound and its biological target.

    The current Meliantriol PLIP output requires further
    validation before interaction-based conclusions can
    be reported.
    """)

    st.caption(
        "Zero detected interactions in this report do not "
        "establish that the compound has no molecular interactions."
    )


# ---------------- ADMET ----------------

elif page == "ADMET Analysis":

    st.title("ADMET Analysis")

    st.info(
        "The platform is designed to integrate chemical "
        "and insect-relevant ADMET predictions."
    )

    st.warning(
        "ADMET prediction outputs have not yet been "
        "integrated into this prototype. This module "
        "is reserved for validated prediction results."
    )

    st.write("Planned analysis categories:")

    st.write("- Chemical properties")
    st.write("- Solubility and physicochemical properties")
    st.write("- Metabolism and detoxification")
    st.write("- Toxicity-related endpoints")
    st.write("- Insect-specific biological responses")

# ---------------- ABOUT ----------------

elif page == "About Project":

    st.title("About InsectoADMET")

    st.write("""
    InsectoADMET is a computational research platform concept
    inspired by general ADMET prediction systems.

    Its objective is to investigate chemical compounds
    against insect-specific biological targets.

    **Current research model**

    - Organism: Bemisia tabaci (Whitefly)
    - Target: Ecdysone Receptor (EcR)
    - Protein structure: PDB 1Z5X, Chain E
    - Reference ligand: Ponasterone A
    - Candidate compounds: Meliantriol, Campesterol, Uscharin

    **Future direction**

    - Insect-adapted ADMET prediction
    - More insect species and molecular targets
    - Validated machine learning models
    - Integrated biological outcome interpretation
    """)

elif page == "Research Report":

    st.title("InsectoADMET Research Report")

    st.write(
        "Summary of the current Whitefly EcR computational "
        "screening proof-of-concept."
    )

    st.subheader("1. Research Information")

    st.write("Organism: Bemisia tabaci (Whitefly)")
    st.write("Target: Ecdysone Receptor (EcR)")
    st.write("Protein structure: PDB 1Z5X, Chain E")
    st.write("Reference ligand: Ponasterone A")

    st.divider()

    st.subheader("2. Candidate Docking Results")

    report_df = pd.DataFrame({
        "Compound": ["Campesterol", "Meliantriol", "Uscharin"],
        "Vina Score (kcal/mol)": [-11.18, -11.14, -9.302]
    })

    st.dataframe(report_df, hide_index=True)

    st.divider()

    st.subheader("3. Docking Validation")

    st.write("Reference ligand redocking RMSD: 0.471 Å")

    st.divider()

    st.subheader("4. Interaction Analysis")

    st.warning(
        "Initial Meliantriol PLIP analysis detected zero interactions. "
        "Structural validation is still in progress."
    )

    st.divider()

    st.subheader("5. Current Limitations")

    st.write("""
    - ADMET prediction outputs are not yet integrated.
    - No machine learning model has been trained.
    - Interaction analysis requires further validation.
    - Docking results are computational predictions.
    - Biological activity requires experimental validation.
    """)

    st.divider()

    st.subheader("6. Future Development")

    st.write("""
    - Expand chemical compound screening.
    - Integrate insect-specific ADMET endpoints.
    - Validate protein-ligand interaction analysis.
    - Develop and evaluate machine learning models.
    - Expand to additional insect species and targets.
    """)

    report_text = f"""
INSECTOADMET - RESEARCH REPORT

Organism: Bemisia tabaci (Whitefly)
Target: Ecdysone Receptor (EcR)
PDB: 1Z5X, Chain E
Reference ligand: Ponasterone A

DOCKING RESULTS
{report_df.to_string(index=False)}

Redocking RMSD: 0.471 Angstrom

INTERACTION ANALYSIS
Initial Meliantriol PLIP report detected zero interactions.
Structural validation is ongoing.

LIMITATIONS
ADMET outputs are not integrated.
No ML model has been trained.
Interaction analysis requires further validation.
Experimental validation is required.

FUTURE DEVELOPMENT
Expand compounds, targets, insect species,
ADMET prediction and machine learning.
"""

    st.download_button(
        label="⬇ Download Research Report",
        data=report_text,
        file_name="InsectoADMET_Research_Report.txt",
        mime="text/plain",
        type="primary"
    )

