"""
Precision Livestock Farming (PLF) v3 — sector-specific retrieval logic from PATSTAT.

Conceptual basis
----------------
PLF = continuous, automated monitoring and management of INDIVIDUAL farm animals through
sensors, data analysis and (automated) action (Berckmans, 2014; 2017). A PLF patent must
therefore show three things: (1) it concerns farm animals, (2) it embeds a sensing/data
technology, (3) it serves a PLF function (health, welfare, reproduction, behaviour,
feeding, production monitoring, identification/tracking).
Technology domains follow Akinyemi et al. (2026): dairy & milking automation, feeding &
nutrition, behaviour & welfare, health & disease, livestock tracking/identification,
environment & housing, computer vision & AI.

Logic
-----
    PLF = LIVESTOCK  AND  ( CORE  OR  PHRASE  OR  HUSBANDRY )  AND NOT  (TITLE_EXCL OR EXCLUDED CLASSES)

    CORE      = A01J5/017 (milking robots)
                OR A01K11/006, A01K11/008 (electronic identification, GPS)
                OR (A01K29/005 (activity monitoring) AND TECH)   # excludes mechanical heat-mount detectors
    PHRASE    = explicit PLF phrases AND TECH (e.g. "automatic milking" + sensor/camera)
    HUSBANDRY = husbandry/veterinary/farm-management classes AND TECH AND FUNCTION
    EXCLUDED CLASSES (all routes): crops, aquatic animals, slaughtering, feed/drug compositions

    LIVESTOCK is required on every route (idea from the first PLF query): it removes pet,
    horse, wildlife and laboratory-animal devices that share the same classes.

Data treatment (identical to the PA pipeline)
---------------------------------------------
DOCDB families, patents of invention, earliest filing year; classification codes (CPC + IPC)
and English title + abstract of the same representative application used by pa_patents
(earliest filed application with an English abstract); title-only exclusions.

Usage
-----
    from plf_v3 import gather_plf_v3
    plf3 = gather_plf_v3(sel_pa)          # any PatentSelection with the desired period
    selected = plf3[plf3["selected"]]
"""

from __future__ import annotations

import pandas as pd
from sqlalchemy import and_, func, or_, union_all

from epo.tipdata.patstat.database.models import (
    TLS202_APPLN_TITLE,
    TLS203_APPLN_ABSTR,
    TLS209_APPLN_IPC,
    TLS224_APPLN_CPC,
)
from pa_patents import term_to_regex

# ---------------------------------------------------------------------------
# Classification codes (CPC and IPC, prefix match)
# ---------------------------------------------------------------------------
CLS_MILKING_ROBOT = ["A01J5/017"]                 # automatic attaching of teat cups (milking robots)
CLS_ELECTRONIC_ID = ["A01K11/006", "A01K11/008"]  # automatic identification, incl. GPS
CLS_ACTIVITY = ["A01K29/005"]                     # monitoring/measuring activity (heat detection)
CLS_HUSBANDRY = [
    "A01K1/",       # animal housing (incl. milking stations A01K1/12, climate control)
    "A01K5/",       # feeding devices
    "A01K11/",      # marking / identification
    "A01K15/02",    # devices preventing escape (virtual fencing)
    "A01K29/",      # other husbandry apparatus
    "A01K31/",      # poultry housing
    "A01J5/",       # milking machines
    "A01J7/",       # milking accessories
    "A61B5/",       # measuring for diagnostic purposes (animal health sensors, e.g. boluses)
    "A61D",         # veterinary instruments
    "G06Q50/02",    # ICT for agriculture (herd management software)
]
CLS_EXCLUDE = [     # applied to all routes
    "A01B", "A01C", "A01D", "A01G",   # crop production (keeps PLF disjoint from PA)
    "A01K43/",      # egg testing
    "A01K61/", "A01K63/",             # aquaculture, aquaria
    "A01K67/",      # new animal breeds, transgenic animals
    "A22",          # slaughtering, meat processing
    "A23K",         # feed compositions (chemistry, not PLF technology)
    "A61K", "C12N", # drugs, biotechnology
]

# ---------------------------------------------------------------------------
# Keywords (English title + abstract; '*' = word-ending wildcard)
# ---------------------------------------------------------------------------
LIVESTOCK = [
    "livestock", "farm animal*", "husbandry", "herd*", "flock*", "barn*",
    "cattle", "cow", "cows", "bovine*", "calf", "calves", "heifer*", "bull", "bulls", "dairy",
    "milking", "udder*", "teat*", "rumen", "ruminant*",
    "pig", "pigs", "piglet*", "swine", "sow", "sows", "porcine", "boar", "boars", "hog", "hogs", "farrowing",
    "poultry", "chicken*", "hen", "hens", "broiler*",
    "sheep", "lamb", "lambs", "ewe", "ewes", "ovine", "goat", "goats", "caprine",
    "estrus", "oestrus", "calving",
]

TECH = [
    "sensor*", "accelerometer*", "pedometer*", "gyroscope*",
    "RFID", "radio frequency identification", "transponder*", "electronic identification",
    "electronic ear tag*", "bolus*",
    "camera*", "computer vision", "machine vision", "image analy*", "image process*", "image recogn*",
    "3D imag*", "thermal imag*", "infrared thermograph*",
    "microphone*", "acoustic*", "sound analy*",
    "GPS", "GNSS", "wireless", "bluetooth", "IoT", "internet of things", "telemetr*",
    "machine learn*", "deep learn*", "artificial intelligence", "neural network*", "algorithm*",
    "data analy*", "load cell*", "milk meter*", "conductivit*", "spectroscop*", "real time",
]

FUNCTION = [
    # reproduction
    "estrus", "oestrus", "heat detect*", "calving", "farrowing", "insemination",
    # health and welfare
    "lameness", "locomotion", "gait", "mastitis", "somatic cell*", "rumination",
    "body temperatur*", "respiratory", "cough*", "heat stress", "welfare",
    "animal health", "health status", "health monitor*", "disease detect*", "early detect*", "diagnos*",
    # behaviour
    "behavio*", "activity", "posture",
    # growth, feeding and production
    "body condition", "body weight", "live weight", "weight gain", "feed intake", "water intake",
    "precision feed*", "individual feed*", "milk yield",
    # identification, location, individual-animal management
    "individual animal*", "each animal", "per animal", "animal identif*",
    "animal locali*", "animal track*", "virtual fenc*",
]

PHRASES = [
    "precision livestock farming", "precision livestock", "precision dairy", "smart livestock",
    "livestock monitoring", "animal welfare monitoring",
    "automatic milking", "automated milking", "milking robot*", "robotic milking",
    "electronic sow feeder*", "precision feeding", "walk over weigh*", "virtual fenc*", "rumen bolus*",
    "estrus detection", "oestrus detection", "heat detection", "calving detection", "farrowing detection",
    "lameness detection", "mastitis detection",
]

TITLE_EXCLUDE = [
    # companion, sport, wild and laboratory animals
    "pet", "pets", "dog", "dogs", "canine", "cat", "cats", "feline", "puppy", "puppies", "kitten*",
    "companion animal*", "horse*", "equine", "wildlife", "wild animal*",
    "laboratory animal*", "mouse", "mice", "rat", "rats", "rodent*",
    # aquatic and insects
    "fish*", "aquacultur*", "aquarium*", "bee", "bees", "beehive*", "insect*",
    # humans
    "patient*", "human body",
    # crops (keeps PLF disjoint from PA)
    "crop*", "tractor*", "seed*", "soil*", "harvester*",
    # downstream processing
    "slaughter*", "carcass*",
    # non-PLF husbandry topics found in validation (feed/drug compositions, manure handling)
    "composition*", "manure*",
]

CLS_COLS = ["c_milking_robot", "c_electronic_id", "c_activity", "c_husbandry", "c_excluded"]
TXT_COLS = ["t_livestock", "t_tech", "t_function", "t_phrase", "t_title_excluded"]


def _rx(terms):
    return "|".join(f"(?:{term_to_regex(t)})" for t in terms)


def gather_plf_v3(ref) -> pd.DataFrame:
    """
    Build the PLF v3 selection.

    ref : a pa_patents.PatentSelection (e.g. the PA selection). Only its PATSTAT client,
          its family scope (period) and its representative applications are used, so that
          PLF and PA share exactly the same data treatment.

    Returns one row per candidate family with all evidence flags, the three routes and
    the final 'selected' flag.
    """
    db, rep, fs = ref.db, ref.representative_apps, ref.family_scope

    # ---- Classification evidence (CPC + IPC of the representative application) ----
    cpc = db.query(
        TLS224_APPLN_CPC.appln_id.label("appln_id"),
        func.upper(func.replace(TLS224_APPLN_CPC.cpc_class_symbol, " ", "")).label("sym"),
    )
    ipc = db.query(
        TLS209_APPLN_IPC.appln_id.label("appln_id"),
        func.upper(func.replace(TLS209_APPLN_IPC.ipc_class_symbol, " ", "")).label("sym"),
    )
    symbols = union_all(cpc.statement, ipc.statement).subquery()

    def any_prefix(prefixes):
        return func.logical_or(or_(*[
            symbols.c.sym.like(p.replace(" ", "").upper() + "%") for p in prefixes
        ]))

    cls = (
        db.query(
            rep.c.fam_id.label("fam_id"),
            any_prefix(CLS_MILKING_ROBOT).label("c_milking_robot"),
            any_prefix(CLS_ELECTRONIC_ID).label("c_electronic_id"),
            any_prefix(CLS_ACTIVITY).label("c_activity"),
            any_prefix(CLS_HUSBANDRY).label("c_husbandry"),
            any_prefix(CLS_EXCLUDE).label("c_excluded"),
        )
        .select_from(rep)
        .join(symbols, symbols.c.appln_id == rep.c.appln_id)
        .group_by(rep.c.fam_id)
        .subquery()
    )

    # ---- Text evidence (English title + abstract of the representative application) ----
    title = func.lower(func.coalesce(TLS202_APPLN_TITLE.appln_title, ""))
    text = func.lower(func.concat(
        func.coalesce(TLS202_APPLN_TITLE.appln_title, ""), " ",
        func.coalesce(TLS203_APPLN_ABSTR.appln_abstract, ""),
    ))

    def has(terms, field=text):
        return func.logical_or(func.regexp_contains(field, _rx(terms)))

    txt = (
        db.query(
            rep.c.fam_id.label("fam_id"),
            has(LIVESTOCK).label("t_livestock"),
            has(TECH).label("t_tech"),
            has(FUNCTION).label("t_function"),
            has(PHRASES).label("t_phrase"),
            has(TITLE_EXCLUDE, title).label("t_title_excluded"),
        )
        .select_from(rep)
        .join(TLS203_APPLN_ABSTR, and_(TLS203_APPLN_ABSTR.appln_id == rep.c.appln_id,
                                       TLS203_APPLN_ABSTR.appln_abstract_lg == "en"))
        .outerjoin(TLS202_APPLN_TITLE, and_(TLS202_APPLN_TITLE.appln_id == rep.c.appln_id,
                                            TLS202_APPLN_TITLE.appln_title_lg == "en"))
        .group_by(rep.c.fam_id)
        .subquery()
    )

    # ---- Candidate families: livestock text AND (any relevant class OR PLF phrase) ----
    q = (
        db.query(fs.c.fam_id, fs.c.family_year,
                 *[getattr(cls.c, c) for c in CLS_COLS],
                 *[getattr(txt.c, c) for c in TXT_COLS])
        .select_from(fs)
        .join(txt, txt.c.fam_id == fs.c.fam_id)
        .outerjoin(cls, cls.c.fam_id == fs.c.fam_id)
        .filter(txt.c.t_livestock.is_(True))
        .filter(or_(cls.c.c_milking_robot, cls.c.c_electronic_id, cls.c.c_activity,
                    cls.c.c_husbandry, txt.c.t_phrase))
    )
    df = ref.patstat.df(q)
    for c in CLS_COLS + TXT_COLS:
        df[c] = df[c].fillna(False).astype(bool)

    # ---- Routes ----
    df["route_core"] = df.c_milking_robot | df.c_electronic_id | (df.c_activity & df.t_tech)
    df["route_phrase"] = df.t_phrase & df.t_tech          # phrase alone is not enough (validation)
    df["route_husbandry"] = df.c_husbandry & df.t_tech & df.t_function
    df["selected"] = ((df.route_core | df.route_phrase | df.route_husbandry)
                      & ~df.c_excluded & ~df.t_title_excluded)   # class exclusions on all routes
    return df
