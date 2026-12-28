"""Reads the company lists: which questions candidates report for which company."""

import csv
import io
import zipfile

BIG_TECH = """Adobe Airbnb Amazon Apple Atlassian ByteDance Cisco Google IBM Intel Intuit LinkedIn Meta Microsoft Netflix Nvidia
Oracle PayPal Pinterest Qualcomm Salesforce Samsung SAP ServiceNow Snap Spotify Tesla TikTok Uber VMware Walmart\xa0Labs X Yahoo
eBay Lyft Dropbox Twitch Block Stripe Databricks Snowflake""".replace("\n", " ").split(" ")
STARTUPS = """Affirm Airwallex Anduril Apollo.io Applied\xa0Intuition Asana Attentive BitGo Bolt Braze Brex Celigo Chime Circle Clari
Cohesity Coinbase Confluent Coursera Cruise DevRev Devtron Duolingo EarnIn Faire Flexport Gojek Grammarly Groww Gusto Harness
Highspot Hive Hiver Instacart Liftoff LiveRamp Lucid Mapbox Meesho Mindtickle Miro Mixpanel Moengage Moloco Moveworks Navan Navi
Netskope Nextdoor Niantic Notion Nuro OpenAI Opendoor Otter.ai Patreon Pony.ai Poshmark Ramp Razorpay razorpay Reddit Revolut
Rippling Rivian Robinhood Rokt Rubrik Samsara Scale\xa0AI Sentry Slice SoundHound StackAdapt Stackline Swiggy Tanium Tekion Toast
Turing Turo Turvo Upstart Verkada Wealthfront Whatnot Wise Zepto Zluri ZipRecruiter Zoox""".replace("\n", " ").split(" ")
FINANCE = """AQR\xa0Capital\xa0Management Akuna\xa0Capital American\xa0Express BNY\xa0Mellon Bank\xa0of\xa0America Barclays BlackRock BlackStone Bloomberg
Bridgewater\xa0Associates CME\xa0Group CTC Capital\xa0One Citadel Citigroup DE\xa0Shaw DRW Deutsche\xa0Bank FactSet Fidelity GSA\xa0Capital
Goldman\xa0Sachs Graviton HSBC Hudson\xa0River\xa0Trading IMC IVP J.P.\xa0Morgan Jane\xa0Street Jump\xa0Trading MSCI Mastercard Millennium
Morgan\xa0Stanley Optiver Point72 RBC SIG Societe\xa0Generale Squarepoint\xa0Capital Tower\xa0Research\xa0Capital Trexquant Two\xa0Sigma UBS
Vanguard Virtu\xa0Financial Visa Wells\xa0Fargo WorldQuant peak6""".replace("\n", " ").split(" ")
SEGMENTS = {
    name.replace("\xa0", " "): segment
    for segment, names in (("Startup", STARTUPS), ("Finance", FINANCE), ("Big tech", BIG_TECH))
    for name in names
}
ALL, RECENT = "5. All.csv", "2. Three Months.csv"


def segment(company):
    return SEGMENTS.get(company, "Other")


def read_lists(path):
    """{question slug: {"title": str, "companies": {company: {"frequency": float, "recent": bool}}}}"""
    questions = {}
    with zipfile.ZipFile(path) as archive:
        for name in sorted(archive.namelist()):
            parts = name.split("/")
            if len(parts) != 3 or parts[2] not in (ALL, RECENT):
                continue
            company = parts[1]
            for row in csv.DictReader(io.StringIO(archive.read(name).decode("utf-8-sig"))):
                slug = row["Link"].rstrip("/").rsplit("/", 1)[-1]
                question = questions.setdefault(slug, {"title": row["Title"], "companies": {}})
                entry = question["companies"].setdefault(company, {"frequency": 0.0, "recent": False})
                if parts[2] == RECENT:
                    entry["recent"] = True
                else:
                    entry["frequency"] = float(row["Frequency"] or 0)
    return questions
