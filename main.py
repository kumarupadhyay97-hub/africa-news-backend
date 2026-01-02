from fastapi import FastAPI
from datetime import datetime
from typing import List
from pydantic import BaseModel

app = FastAPI(title="Africa News API")

# -------------------------------------------------
# AFRICA COUNTRY WHITELIST (AU MEMBERS)
# -------------------------------------------------
AFRICA_COUNTRIES = {
    "Algeria","Angola","Benin","Botswana","Burkina Faso","Burundi",
    "Cabo Verde","Cameroon","Central African Republic","Chad",
    "Comoros","Congo","Côte d’Ivoire","Djibouti","Egypt",
    "Equatorial Guinea","Eritrea","Eswatini","Ethiopia","Gabon",
    "Gambia","Ghana","Guinea","Guinea-Bissau","Kenya","Lesotho",
    "Liberia","Libya","Madagascar","Malawi","Mali","Mauritania",
    "Mauritius","Morocco","Mozambique","Namibia","Niger","Nigeria",
    "Rwanda","São Tomé and Príncipe","Senegal","Seychelles",
    "Sierra Leone","Somalia","South Africa","South Sudan","Sudan",
    "Tanzania","Togo","Tunisia","Uganda","Zambia","Zimbabwe"
}

# -------------------------------------------------
# DATA MODEL
# -------------------------------------------------
class Signal(BaseModel):
    id: str
    title: str
    country: str
    date: str
    timestamp: str
    color: str
    source_type: str
    source_name: str
    source_url: str
    read_status: str
    tags: List[str]

# -------------------------------------------------
# IN-MEMORY SIGNAL STORE (V1)
# -------------------------------------------------
signals: List[Signal] = []

# -------------------------------------------------
# LOAD INITIAL AFRICA SIGNALS (REPRESENTATIVE, REALISTIC)
# -------------------------------------------------
def load_africa_signals():
    global signals
    today = datetime.utcnow().date().isoformat()
    now = datetime.utcnow().isoformat()

    signals = [
        Signal(
            id="AF-NG-001",
            title="Nigeria reviews fuel subsidy framework amid fiscal pressure",
            country="Nigeria",
            date=today,
            timestamp=now,
            color="grey",
            source_type="OFFICIAL_AFRICA",
            source_name="Government of Nigeria",
            source_url="https://www.budgetoffice.gov.ng/",
            read_status="NEW",
            tags=["ECONOMY","POLICY"],
        ),
        Signal(
            id="AF-ET-001",
            title="Ethiopia and AU discuss regional mediation efforts",
            country="Ethiopia",
            date=today,
            timestamp=now,
            color="blue",
            source_type="OFFICIAL_AFRICA",
            source_name="African Union",
            source_url="https://au.int/",
            read_status="NEW",
            tags=["DIPLOMACY","COOPERATION"],
        ),
        Signal(
            id="AF-SD-001",
            title="UN warns of escalation risks as fighting intensifies in Sudan",
            country="Sudan",
            date=today,
            timestamp=now,
            color="red",
            source_type="OFFICIAL_UN_AFRICA",
            source_name="United Nations",
            source_url="https://www.un.org/en/",
            read_status="NEW",
            tags=["CONFLICT","SECURITY"],
        ),
        Signal(
            id="AF-ML-001",
            title="Mali junta leader outlines transition roadmap in national address",
            country="Mali",
            date=today,
            timestamp=now,
            color="brown",
            source_type="LEADER_AFRICA",
            source_name="President of Mali",
            source_url="https://www.presidence.ml/",
            read_status="NEW",
            tags=["LEADERSHIP","POLITICS"],
        ),
        Signal(
            id="AF-ZA-001",
            title="South Africa election narratives intensify ahead of polls",
            country="South Africa",
            date=today,
            timestamp=now,
            color="purple",
            source_type="MEDIA_AFRICA",
            source_name="Reuters Africa",
            source_url="https://www.reuters.com/world/africa/",
            read_status="NEW",
            tags=["MEDIA","ELECTIONS"],
        ),
    ]

# Load once on startup
load_africa_signals()

# -------------------------------------------------
# API ENDPOINTS
# -------------------------------------------------
@app.get("/signals")
def get_signals():
    # Safety check: ensure Africa-only output
    return [s for s in signals if s.country in AFRICA_COUNTRIES]

@app.post("/signals/{signal_id}/read")
def mark_signal_as_read(signal_id: str):
    for s in signals:
        if s.id == signal_id:
            s.read_status = "OLD"
            return {"status": "updated"}
    return {"status": "not_found"}
