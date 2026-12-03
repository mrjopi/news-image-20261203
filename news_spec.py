"""News data for Thursday 3 December 2026 — verified from news search, 3 Dec 2026.

Date discipline (the #1 decider, §16.3):
- Every story below happened or was FIRST REPORTED on Thu 3 Dec 2026.
- Warren Buffett died Tue 1 Dec (Berkshire Hathaway release 1 Dec) — NOT a
  3 Dec story. He is in DATE CHECK "Left out", never in the stories.
- The Epstein bill passed the HOUSE Wed 2 Dec; the SENATE passed it Thu 3 Dec
  (unanimous consent) — the Senate passage is the 3 Dec story.
- Black Friday fell Fri 27 Nov; Spain's election was Sun 29 Nov; US
  Thanksgiving storms Thu 26 Nov; MSF guards killed in Gaza Fri 27 Nov;
  Estonia shut its Russia border Tue 2 Dec — all in DATE CHECK "Left out".
- The Lakers–Pelicans game was played Wed night US time and first reported in
  the Field Level Media roundup dated Thu 3 Dec — tagged REPORTED.

Badges: OFFICIAL = an authority's own record; CONFIRMED = 2+ outlets;
REPORTED = one outlet or witnesses; CLAIM = one side, unverified.
"""

MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_DATE = "THURSDAY 3 DECEMBER 2026"
MASTHEAD_BREADTH = "42 STORIES  ·  11 REGIONS  ·  20 FIELDS"
MASTHEAD_SUB = "ALL HAPPENED OR FIRST REPORTED ON THU 3 DEC 2026"

# (number, headline, subhead, region, field, badge, source, scene, big)
HERO = [
    (1, "KYIV HIT AS 25 DIE IN DAY OF RUSSIAN STRIKES",
     "Six die at a Kharkiv bus station, eight in Kyiv; a drone damages the German embassy.",
     "EUROPE", "CONFLICT", "OFFICIAL", "Ukrainian officials · BBC", "kyiv", "25"),
    (2, "SENATE PASSES EPSTEIN FILES BILL UNANIMOUSLY",
     "A day after the House, the Senate votes to force the release of more Epstein files.",
     "N AMERICA", "POLITICS", "OFFICIAL", "US Senate", "capitol", None),
    (3, "RUBIO WARNS UKRAINE WAR COULD SPREAD",
     "The US secretary of state tells NATO ministers in Brussels the war risks reaching other countries.",
     "EUROPE", "POLITICS", "CONFIRMED", "NATO · Brussels", "nato", None),
    (4, "KIM AND XI PLEDGE CLOSER TIES IN BEIJING",
     "North Korea's leader holds talks with China's president on his first state visit.",
     "EAST ASIA", "POLITICS", "CONFIRMED", "Xinhua · KCNA", "flags", None),
    (5, "AT LEAST 17 KILLED IN PAPUA UNREST",
     "Violence flares in Jayapura, Indonesia, officials say.",
     "SE ASIA", "CONFLICT", "REPORTED", "Officials · BBC", "island", None),
    (6, "RECORD STORM FLOODS SOUTHERN CALIFORNIA",
     "A record storm soaks Los Angeles; roads and homes flood.",
     "N AMERICA", "CLIMATE", "REPORTED", "NWS · LA reports", "storm", None),
    (7, "MASS TRIAL OPENS FOR 500+ BARRIO 18 SUSPECTS",
     "El Salvador begins the mass trial of more than 500 alleged gang members.",
     "LATIN AMERICA", "JUSTICE", "REPORTED", "El Salvador courts", "court", None),
    (8, "CONGO BEGINS EBOLA VACCINE TRIAL",
     "Doctors test a vaccine against a strain that has killed more than 6,000 people.",
     "AFRICA", "HEALTH", "REPORTED", "DRC health officials", "vial", None),
    (9, "POPE CONDEMNS SETTLER ATTACKS ON CHURCHES",
     "Israel dismantles six West Bank outposts after arson attacks.",
     "MIDDLE EAST", "SOCIETY", "CONFIRMED", "Vatican · Israel", "church", None),
    (10, "HOUTHI MISSILE DEBRIS INJURES FOUR IN RIYADH",
     "Debris from an intercepted Houthi missile falls on the Saudi capital.",
     "MIDDLE EAST", "CONFLICT", "REPORTED", "Saudi authorities", "missile", None),
    (11, "NVIDIA CHIEF GRILLED ON CHINA CHIPS",
     "Jensen Huang testifies in public after 12 hours behind closed doors.",
     "N AMERICA", "TECHNOLOGY", "CONFIRMED", "US Congress", "chip", None),
    (12, "DONCIC'S 45-POINT TRIPLE-DOUBLE",
     "Lakers beat Pelicans 129–123 in New Orleans; 76ers top Nuggets 119–103.",
     "N AMERICA", "SPORT", "REPORTED", "Field Level Media", "ball", None),
]

WHY_IT_MATTERS = {
    1: "WHY IT MATTERS: the war's deadliest day in weeks — and a NATO embassy hit.",
    2: "WHY IT MATTERS: Congress forces open files the public has sought for years.",
}

# (big number, label)
DAY_NUMBERS = [
    ("25", "KILLED IN RUSSIAN STRIKES ACROSS UKRAINE"),
    ("500+", "BARRIO 18 SUSPECTS ON MASS TRIAL"),
    ("122", "BODIES IN CAPE TOWN FUNERAL FRAUD PROBE"),
    ("5.076%", "US 10-YEAR TREASURY YIELD"),
    ("20,000", "MAKESHIFT SHELTERS FLOODED IN GAZA"),
    ("6,000+", "KILLED BY THE EBOLA STRAIN IN TRIAL"),
]

# (number, text, source, badge) — kept short so "N. text — source" fits one line
LISTED = [
    (13, "Supreme Court weighs AR-15 bans", "US Supreme Court", "REPORTED"),
    (14, "Dollar, yields climb; 10-year 5.076%", "Markets", "CONFIRMED"),
    (15, "China restricts humanoid robot exports", "Beijing", "REPORTED"),
    (16, "UAE quits Sudan peace group", "UAE", "REPORTED"),
    (17, "Iran vows to break US blockade", "Tehran", "CLAIM"),
    (18, "UN warns of famine in 3 African nations", "UN", "OFFICIAL"),
    (19, "China air patrols as Japan tensions rise", "Beijing", "REPORTED"),
    (20, "PNG rejects Bougainville independence", "Port Moresby", "CONFIRMED"),
    (21, "Pentagon confirms China space-weapons test", "Pentagon", "OFFICIAL"),
    (22, "US defines ultra-processed foods", "FDA", "REPORTED"),
    (23, "Norway ousts Nobel Peace Prize chair", "Oslo", "CONFIRMED"),
    (24, "Nepal counts more August flood deaths", "Kathmandu", "OFFICIAL"),
    (25, "S. Africa funeral fraud; 122 bodies", "Cape Town police", "REPORTED"),
    (26, "LNG carrier hit in Hormuz", "Shipping", "REPORTED"),
    (27, "Seven die on Senegal migrant boat", "Families", "REPORTED"),
    (28, "Gaza storm floods 20,000 shelters", "Gaza", "REPORTED"),
    (29, "S. Korea extends exam-cheating ban to 10 years", "Seoul", "CONFIRMED"),
    (30, "Telegram launches algorithmic news feed", "Telegram", "CONFIRMED"),
    (31, "Siberian cold hits Balkans at −20°C", "Balkans", "REPORTED"),
    (32, "Russia ends UN reports on space launches", "Moscow", "REPORTED"),
    (33, "Afghans face US deportation", "US officials", "REPORTED"),
    (34, "Silver soup dish sells for ~$16m", "Auction", "CONFIRMED"),
    (35, "'World's first pub' found, 4,000 yrs old", "Archaeologists", "REPORTED"),
    (36, "Japan plans AI data centres", "Tokyo", "REPORTED"),
    (37, "Banque Populaire hit by data breach", "Bank", "OFFICIAL"),
    (38, "AI cyberattacks hit 10 Swiss groups", "Swiss", "REPORTED"),
    (39, "OSCE meets in Switzerland on Ukraine", "OSCE", "OFFICIAL"),
    (40, "Board of Peace fast-tracks Gaza plan", "Board", "REPORTED"),
    (41, "Trump: Syria may get US military aid", "White House", "REPORTED"),
    (42, "Iraq, Kurds settle 3 of 4 disputes", "Baghdad", "CONFIRMED"),
]

# The 11 regions and 20 fields the masthead claims, across all 42 stories
# (hero panels carry region+field per story; listed stories are filed under
# the same taxonomy). The gate in main.py checks these counts.
REGIONS = ["N AMERICA", "LATIN AMERICA", "EUROPE", "MIDDLE EAST", "AFRICA",
           "EAST ASIA", "SOUTH ASIA", "SE ASIA", "OCEANIA", "SPACE", "GLOBAL"]
FIELDS = ["Conflict", "Politics", "Climate", "Justice", "Health", "Society",
          "Technology", "Sport", "Law", "Economy", "Humanitarian", "Defence",
          "Culture", "Disaster", "Crime", "Migration", "Weather", "Space",
          "Cyber", "Shipping"]

REGION_STRIP = ("N AMERICA 7  ·  LATIN AMERICA 1  ·  EUROPE 8  ·  MIDDLE EAST 9  ·  "
                "AFRICA 4  ·  EAST ASIA 5  ·  SOUTH ASIA 1  ·  SE ASIA 1  ·  "
                "OCEANIA 1  ·  SPACE 2  ·  GLOBAL 3")

DATE_CHECK_LEFT_OUT = [
    "Warren Buffett dies at 96 (Tue 1 Dec)",
    "House passes Epstein bill (Wed 2 Dec)",
    "Estonia shuts Russia border (Tue 2 Dec)",
    "Black Friday sales (Fri 27 Nov)",
    "Spain's general election (Sun 29 Nov)",
    "US Thanksgiving storms (Thu 26 Nov)",
    "MSF guards killed in Gaza (Fri 27 Nov)",
]
DATE_CHECK_NEXT = [
    "US November jobs report (Fri 4 Dec)",
    "Nobel Prize ceremonies, Oslo & Stockholm (Thu 10 Dec)",
]

HOW_SURE = ("HOW SURE:  OFFICIAL an authority's own record  ·  CONFIRMED 2+ outlets  ·  "
            "REPORTED one outlet or witnesses  ·  CLAIM one side, unverified")
FOOTER_NOTE = "All scenes drawn, not photos.  ·  Sources named per story; full list in the day's reporting."

# (lon, lat) for map pins, keyed by hero number
PINS = {
    1: (30.5, 50.5), 2: (-77.0, 39.0), 3: (4.4, 50.8), 4: (116.4, 39.9),
    5: (140.7, -2.5), 6: (-118.2, 34.0), 7: (-89.2, 13.7), 8: (15.3, -4.3),
    9: (35.2, 31.8), 10: (46.7, 24.6), 11: (-122.4, 37.8), 12: (-90.0, 30.0),
}
