# data_v2.py — Thursday 3 December 2026, the day's world news.
# Every story happened or was first reported on Thu 3 Dec 2026.
# Earlier news is named in the DATE CHECK footer, not carried as today's.
# Story set follows the day's consensus across wire reporting: the three
# leads (Kyiv, Mauritania, Kim in Beijing), ten pictured cards, and 31
# further dated stories — 44 in all, across 10 regions.

HEROES = [
 {"num": 1, "region": "Europe", "kicker": "1 · EUROPE · KYIV — WAR", "badge": "25 DEAD",
  "chip": "CONFIRMED", "source": "BBC · REUTERS", "scene": "kyiv",
  "headline": "Daylight strikes hit the German embassy; 25 die across Ukraine",
  "body": "Russian missiles and drones struck in daylight, damaging a German embassy building; some 25 people died across Ukraine. Zelensky called it \"deliberate, brazen and vile\" terror.",
  "why": "An embassy hit in daylight moves the war into the diplomatic quarter, not just the front line."},
 {"num": 2, "region": "Africa", "kicker": "2 · AFRICA · OFF MAURITANIA — MIGRATION", "badge": "224 DEAD",
  "chip": "OFFICIAL", "source": "SENEGALESE OFFICIALS · BBC", "scene": "boat",
  "headline": "Boat from Senegal capsizes off Mauritania: 224 dead, 171 saved",
  "body": "The boat left Bargny in Senegal carrying some 395 people toward the Canaries. A Senegalese official said 224 had died and 171 survived; the search went on into the night.",
  "why": "The year's deadliest disaster on the Atlantic migration route — and the toll is still rising."},
 {"num": 3, "region": "East Asia", "kicker": "3 · EAST ASIA · BEIJING — DIPLOMACY", "badge": "STATE VISIT",
  "chip": "CONFIRMED", "source": "NPR · REUTERS", "scene": "beijing",
  "headline": "Kim ends his Beijing visit; he and Xi pledge closer ties",
  "body": "Kim Jong Un closed his first state visit to China in 44 years. He and Xi Jinping pledged deeper cooperation; Pyongyang vowed to make China ties its top foreign-policy priority.",
  "why": "A warmer Beijing–Pyongyang axis, drawn as Washington courts both capitals."},
]

CARDS = [
 {"num": 4, "region": "Middle East", "kicker": "4 · MIDDLE EAST · LEBANON — LAW", "chip": "OFFICIAL",
  "source": "UN OHCHR · NPR", "scene": "un",
  "headline": "UN: grounds to believe Israel and Hezbollah committed war crimes",
  "body": "The UN rights office found grounds to believe both sides committed war crimes since March. Israel rejects it."},
 {"num": 5, "region": "Middle East", "kicker": "5 · MIDDLE EAST · HORMUZ — WAR", "chip": "CLAIM",
  "source": "IRGC · REUTERS", "scene": "hormuz",
  "headline": "Iran's Guards claim mine hits on tankers; Brent tops $96",
  "body": "The Guards say mines struck tankers; the US says none was hit. The claim alone drove Brent above $96."},
 {"num": 6, "region": "North America", "kicker": "6 · N. AMERICA · WASHINGTON — TECH", "chip": "REPORTED",
  "source": "BBC · THE HILL", "scene": "hearing",
  "headline": "Nvidia's Huang endures 12 hours of lawmakers' questions",
  "body": "Republicans called the CEO evasive over chips reaching China; he then met the House Intelligence panel."},
 {"num": 7, "region": "Africa", "kicker": "7 · AFRICA · NIGER STATE — WAR", "chip": "REPORTED",
  "source": "WIRE REPORTS", "scene": "village",
  "headline": "Bandits raid Niger State villages: 40+ killed, hundreds missing",
  "body": "Gunmen swept through villages in Nigeria's Niger State, killing 40+. Hundreds are missing, feared abducted."},
 {"num": 8, "region": "Africa", "kicker": "8 · AFRICA · SOUTH KIVU — WAR", "chip": "REPORTED",
  "source": "WIRE REPORTS", "scene": "kivu",
  "headline": "Kabila-led rebels seize villages; thousands flee to Burundi",
  "body": "Rebels loyal to ex-president Kabila took villages in South Kivu. Thousands crossed into Burundi."},
 {"num": 9, "region": "Europe", "kicker": "9 · EUROPE · ZAPORIZHZHIA — WAR", "chip": "REPORTED",
  "source": "IAEA · WIRES", "scene": "plant",
  "headline": "Russia offers a local truce from 5 Dec to mend the plant's last line",
  "body": "Moscow proposes a ceasefire from Friday so crews can repair the last external power line. The IAEA mediates."},
 {"num": 10, "region": "Middle East", "kicker": "10 · MIDDLE EAST · ISRAEL — POLITICS", "chip": "REPORTED",
  "source": "WASH. POST · WIRES", "scene": "coalition",
  "headline": "Eisenkot races to stitch a coalition as the deadline nears",
  "body": "The ex-military chief says he is close to a government. Bennett will not back a Joint List cabinet."},
 {"num": 11, "region": "Europe", "kicker": "11 · EUROPE · LONDON — DEFENCE", "chip": "OFFICIAL",
  "source": "BBC", "scene": "satellite",
  "headline": "UK to sanction Rassvet, Russia's answer to Starlink",
  "body": "Britain will sanction the Rassvet network as Miliband calls UK support for Ukraine 'unshakeable'."},
 {"num": 12, "region": "Space", "kicker": "12 · SPACE · EARTH FLYBY — SCIENCE", "chip": "OFFICIAL",
  "source": "NASA", "scene": "clipper",
  "headline": "Europa Clipper flies by Earth tonight, bound for Jupiter's moon",
  "body": "NASA's Clipper swings past Earth tonight for a gravity assist, bound for Jupiter's icy moon Europa."},
 {"num": 13, "region": "North America", "kicker": "13 · N. AMERICA · WASHINGTON — LAW", "chip": "CONFIRMED",
  "source": "BBC", "scene": "court",
  "headline": "Supreme Court weighs state bans on assault-style rifles",
  "body": "The justices weighed whether bans on AR-15-style rifles are constitutional. The court sounded divided."},
]

# Stories 14–44: (number, text, source). Numbered to match the map pins'
# sequence; every one names its source on the page.
ALSO = [
 (14, "Brussels: Rubio warns Ukraine's war risks spreading to Nato", "BBC"),
 (15, "Washington: inquiry — defences missed Iran's drone; six killed", "Wire reports"),
 (16, "Ukraine strikes two Odesa launchers inside Russia", "Wire reports"),
 (17, "Russia: a Ukrainian drone attack kills three", "Wire reports"),
 (18, "Kupyansk: Khartia says Moscow runs a fake-news drive", "Wire reports"),
 (19, "Kyiv: the central bank raises its 2026 inflation forecast", "Wire reports"),
 (20, "Berlin: Germany plans a €7bn space-defence package", "Reuters"),
 (21, "Mexico City: lawmakers camp in electoral authority", "Reuters"),
 (22, "Oxford: 'slopaganda' named word of the year", "Wire reports"),
 (23, "East China Sea: China stages combat-readiness patrols", "CNA"),
 (24, "Beijing: Chinese cuisine wins UNESCO heritage status", "BBC"),
 (25, "Beijing: China fights US bid to move treaty office to Chile", "Wire reports"),
 (26, "New Delhi: Lok Sabha passes delimitation bill — 850 seats", "Wire reports"),
 (27, "Chess: Gukesh draws game 7; Sindarov leads by 2", "Wire reports"),
 (28, "Port Moresby: PNG rejects Bougainville independence bid", "Wire reports"),
 (29, "Dakar: Senegal mourns the boat dead", "Wire reports"),
 (30, "Khartoum: UAE quits Sudan peace group; US pushes a truce", "Reuters"),
 (31, "Algiers: dawn-prayer campaign for children divides Algeria", "BBC"),
 (32, "Cape Town: police probe funeral fraud; 122 bodies found", "BBC"),
 (33, "Bangui: fire injures several at migrant facility", "BBC"),
 (34, "Papua: Prabowo urges civilian protection after clashes kill 17", "CNA"),
 (35, "Kelantan: shadow puppetry joins UNESCO's heritage list", "Straits Times"),
 (36, "Arabian Sea: EU boards suspected Russian 'shadow fleet' tanker", "BBC"),
 (37, "Riyadh: boom, smoke — coalition says it downed drones", "Reuters"),
 (38, "West Bank: army demolishes six settler outposts", "Reuters"),
 (39, "Beirut: Hezbollah supporters protest for a second evening", "Reuters"),
 (40, "Washington: Trump clears Syria for US military aid", "Reuters"),
 (41, "Washington: Schumer survives challenge, stays leader", "Wire reports"),
 (42, "Space: ESA's Gaia charts billions of Milky Way bodies", "Wire reports"),
 (43, "New Jersey: two children, officer killed; suspect shot", "BBC"),
 (44, "Asunción: ex-first lady charged over Ueno bank collapse", "BBC"),
]

NUMBERS = [
 ("224", "dead in the boat off Mauritania"),
 ("25", "killed across Ukraine"),
 ("$96", "Brent, a barrel"),
 ("12 hrs", "of questions for Huang"),
 ("40+", "killed in Niger State"),
 ("850", "seats in India's new house"),
]

TIMELINE = [
 ("OVERNIGHT", "Kyiv toll"),
 ("MORNING", "Kim ends visit"),
 ("MIDDAY", "UN report"),
 ("AFTERNOON", "Brent $96"),
 ("EVENING", "Huang panel"),
 ("TONIGHT", "Clipper 20:14"),
]

DATE_CHECK = ("THESE ARE NOT 3 DECEMBER — China's space-weapon test: fired in late October; the Pentagon spoke only on 2 Dec · "
              "Warren Buffett, 96, and Michael Caine, 93: both died on 1 Dec · Alaska's 7.5 quake: 29–30 Nov · "
              "Kim's arrival in Beijing: 1 Dec — his journey home is today's story.")

FOOTER = ("Every story here happened or was first reported on Thursday 3 December 2026. "
          "HOW SURE — OFFICIAL: an authority's word · CONFIRMED: 2+ major outlets · REPORTED: one outlet · "
          "CLAIM: one side's word, unverified. Scenes are drawn, not photographs.")

# Map pins for pictured stories 1–13, as (x, y) fractions of the map box.
# Story 12 (Clipper) is in orbit: pinned at the map's edge note instead.
PINS = {
 1: (0.565, 0.30),   # Kyiv
 2: (0.415, 0.46),   # off Mauritania
 3: (0.755, 0.34),   # Beijing
 4: (0.585, 0.40),   # Lebanon
 5: (0.625, 0.44),   # Hormuz
 6: (0.265, 0.32),   # Washington
 7: (0.475, 0.52),   # Niger State
 8: (0.545, 0.60),   # South Kivu
 9: (0.605, 0.35),   # Zaporizhzhia
 10: (0.560, 0.47),  # Israel
 11: (0.485, 0.27),  # London
 13: (0.220, 0.42),  # Washington (court)
}
