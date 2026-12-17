"""CHM-08: aqueous solubility (ESOL). 1,128 compounds with a measured water solubility (log S, mol/litre), from Delaney's
collection; predict the solubility from the structure alone (the SMILES string).
Two designs on the same splits (cfa/views.py): the five models on every molecular representation pooled, and one model per
representation (physicochemical descriptors, ECFP, MACCS keys, atom pairs, topological torsions) fused by CFA. Consensus over
several representations is what the field does by hand, so this is the chemistry case of "each system sees different information".
Measure: RMSE (as in MoleculeNet); MAE also reported.
Run: .venv/bin/python -I projects/Others/CHM-08_aqueous_solubility_esol/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import Descriptors, MACCSkeys, rdFingerprintGenerator

from cfa import fetch
from cfa.views import two_designs

RDLogger.DisableLog("rdApp.*")
HERE = Path(__file__).resolve().parent
f = fetch("https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/delaney-processed.csv", "CHM-08")
df = pd.read_csv(f)
mols = [Chem.MolFromSmiles(s) for s in df["smiles"]]
ok = [i for i, m in enumerate(mols) if m is not None]
df, mols = df.iloc[ok].reset_index(drop=True), [mols[i] for i in ok]
y = df["measured log solubility in mols per litre"].to_numpy(float)
esol = df["ESOL predicted log solubility in mols per litre"].to_numpy(float)   # Delaney's own model, molecule by molecule

# ------------------------------------------------------------------ the five representations
DESC = ["MolWt", "MolLogP", "MolMR", "TPSA", "LabuteASA", "NumHDonors", "NumHAcceptors", "NumRotatableBonds",
        "RingCount", "NumAromaticRings", "HeavyAtomCount", "NumHeteroatoms", "FractionCSP3", "BalabanJ", "BertzCT",
        "NumValenceElectrons"]
desc = pd.DataFrame([[getattr(Descriptors, n)(m) for n in DESC] for m in mols], columns=DESC)
gens = {"ecfp": rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=1024),
        "atompair": rdFingerprintGenerator.GetAtomPairGenerator(fpSize=1024),
        "torsion": rdFingerprintGenerator.GetTopologicalTorsionGenerator(fpSize=1024)}
bits = {k: pd.DataFrame(np.array([list(g.GetFingerprint(m)) for m in mols], float)).add_prefix(f"{k}") for k, g in gens.items()}
maccs = pd.DataFrame(np.array([list(MACCSkeys.GenMACCSKeys(m)) for m in mols], float)).add_prefix("maccs")
Xv = {"descriptors": desc, "ecfp": bits["ecfp"], "maccs": maccs, "atompair": bits["atompair"], "torsion": bits["torsion"]}

rmse = lambda a, b: float(np.sqrt(np.mean((a - b) ** 2)))
two_designs(
    "CHM-08", "Aqueous solubility (ESOL)", Xv, y, "regression", "rmse", HERE, extra=("mae",),
    labels={"descriptors": "16 physicochemical descriptors, Delaney's own family of inputs",
            "ecfp": "extended-connectivity fingerprint, radius 2, 1,024 bits (MoleculeNet's default for non-graph models)",
            "maccs": "167 MACCS structural keys", "atompair": "hashed atom pairs, 1,024 bits",
            "torsion": "hashed topological torsions, 1,024 bits"},
    paper="Delaney J.S. (2004). ESOL: estimating aqueous solubility directly from molecular structure. Journal of Chemical "
          "Information and Computer Sciences 44, 1000-1005; benchmarked by Wu Z. et al. (2018). MoleculeNet: a benchmark "
          "for molecular machine learning. Chemical Science 9, 513-530 (arXiv:1703.00564)",
    published={"MoleculeNet 2018, XGBoost on ECFP (best conventional model), test RMSE": 0.99,
               "MoleculeNet 2018, random forest on ECFP, test RMSE": 1.07,
               "MoleculeNet 2018, multitask network on ECFP": 1.12,
               "MoleculeNet 2018, kernel ridge regression on ECFP": 1.53,
               "MoleculeNet 2018, graph convolution (GC)": 0.97,
               "MoleculeNet 2018, directed acyclic graph network (DAG)": 0.82,
               "MoleculeNet 2018, Weave": 0.61,
               "MoleculeNet 2018, message-passing network (MPNN, best of the eight)": 0.58,
               "Delaney 2004, his own equation, 10-fold cross-validation on his training set (as MoleculeNet quotes it)": 0.52},
    reproduced={"Delaney's own ESOL prediction, the column in the data file, over all 1,128 molecules: RMSE, MAE":
                f"{rmse(esol, y):.4f}, {float(np.abs(esol - y).mean()):.4f}"},
    notes=["MoleculeNet's ESOL numbers come from an 80/10/10 random split averaged over three runs, with a Gaussian-process "
           "hyperparameter search for each model; ours come from one 80/20 split with fixed settings and ten more splits, "
           "and nothing is tuned. The 20% test part here plays the part of their 10% test part.",
           "Delaney's own equation is not refitted: the data file carries his prediction for every molecule, so its error "
           "is computed directly and is the same whatever the split. It uses clogP, molecular weight, the proportion of "
           "rotatable bonds and the aromatic proportion; the first two are among our descriptors, the last two are not.",
           "The ESOL prediction column is never an input: it is a published model's answer, kept only as the benchmark.",
           "MoleculeNet's conventional models all read ECFP, which is one of the five views here; the fused design is the "
           "question of whether reading the molecule five ways beats reading it the one best way."])
