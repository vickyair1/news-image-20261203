# data_v3.py — Thursday 3 December 2026, the day's world news (v3).
# Every story happened or was first reported on Thu 3 Dec 2026, except
# items date-noted Wed/Tue inside their cards. Earlier news is named
# in the DATE CHECK footer, not carried as today's.
# Story set follows the day's consensus across wire reporting and the
# leading entries: three lead stories (Ukraine, Kim Keon Hee, the 2C
# month), twelve further pictured stories, and 26 more dated stories
# — 41 in all, across 11 regions. Tolls that are disputed say so.

HEROES = [
 {"num": 1, "region": "Europe", "kicker": "1 · EUROPE · UKRAINE — WAR", "badge": "25 KILLED",
  "chip": "CONFIRMED", "source": "BBC · RTE", "scene": "kyiv",
  "headline": "Russian strikes kill at least 25 across Ukraine",
  "body": "Wednesday's daylight barrage killed 10 near Kyiv and 6 at a Kharkiv bus station; 90+ hurt. A drone damaged the German embassy facade; Kharkiv mourns today.",
  "why": "Berlin accuses Putin of 'duplicity' as diplomatic missions take hits."},
 {"num": 2, "region": "East Asia", "kicker": "2 · EAST ASIA · SEOUL — JUSTICE", "badge": "5 YEARS",
  "chip": "OFFICIAL", "source": "YONHAP · REUTERS", "scene": "seoul",
  "headline": "Court upholds 5-year term for Kim Keon Hee",
  "body": "South Korea's Supreme Court finalised 5 years for gifts taken for favours — 9 years in all with an earlier term, on the martial-law anniversary.",
  "why": "Her second conviction is now final."},
 {"num": 3, "region": "World", "kicker": "3 · WORLD · CLIMATE", "badge": "+2.05C",
  "chip": "OFFICIAL", "source": "AP · COPERNICUS", "scene": "climate",
  "headline": "November is first month above 2C",
  "body": "Copernicus: November averaged 2.05C above pre-industrial levels, the first month on record above 2C; 28 Nov peaked at 2.3C.",
  "why": "The Paris 'well below 2C' line, crossed."},
]

CARDS = [
 {"num": 4, "region": "East Asia", "kicker": "4 · EAST ASIA · TIANJIN — DIPLOMACY", "chip": "REPORTED",
  "source": "YONHAP", "scene": "train", "label": "FIRST SINCE 1982",
  "headline": "Kim Jong Un heads home by train",
  "body": "Left Tianjin late Wed; due at Dandong today after first state visit since 1982."},
 {"num": 5, "region": "Middle East", "kicker": "5 · MIDDLE EAST · HORMUZ — ENERGY", "chip": "CLAIM",
  "source": "REUTERS", "scene": "hormuz", "label": "$95.53",
  "headline": "Oil rises a third day; Brent $95.53",
  "body": "IRGC claims mines hit tankers in Hormuz, unverified. Brent $95.53 Thu 02:05 GMT."},
 {"num": 6, "region": "Middle East", "kicker": "6 · MIDDLE EAST · RIYADH — SECURITY", "chip": "OFFICIAL",
  "source": "SPA · REUTERS", "scene": "riyadh", "label": "4 INJURED",
  "headline": "Houthi debris hits Riyadh tower, 4 hurt",
  "body": "Intercepted missile's debris fell on an Olaya tower early Thu; 2 Saudis, 2 Egyptians hurt."},
 {"num": 7, "region": "Middle East", "kicker": "7 · MIDDLE EAST · GAZA — HUMANITARIAN", "chip": "REPORTED",
  "source": "REUTERS", "scene": "gaza", "label": "20,000+",
  "headline": "Storm floods 20,000+ Gaza tents",
  "body": "Rain swamps tents and Nasser Hospital wards; 1.5m displaced exposed, media office says."},
 {"num": 8, "region": "Africa", "kicker": "8 · AFRICA · NOUADHIBOU — MIGRATION", "chip": "REPORTED",
  "source": "BBC", "scene": "boat", "label": "224 / 171",
  "headline": "224 dead, 171 alive off Mauritania",
  "body": "395 aboard (Seck via BBC); IOM counts 100+ feared dead. Toll disputed."},
 {"num": 9, "region": "Africa", "kicker": "9 · AFRICA · HORN — HUNGER", "chip": "OFFICIAL",
  "source": "UN NEWS", "scene": "famine", "label": "FLASHING RED",
  "headline": "UN: famine warnings 'flashing red'",
  "body": "Guterres warned Wed: Sudan 19m+ hungry; S. Sudan in crisis, Somalia 1.5m emergency."},
 {"num": 10, "region": "Middle East", "kicker": "10 · MIDDLE EAST · LEBANON — LAW", "chip": "OFFICIAL",
  "source": "UN OHCHR", "scene": "un", "label": "3,798 DEAD",
  "headline": "UN: war crimes in Lebanon, both sides",
  "body": "Report out Tue: grounds Israel + Hezbollah committed war crimes; Israel rejects it."},
 {"num": 11, "region": "North America", "kicker": "11 · N. AMERICA · WASHINGTON — LAW", "chip": "CONFIRMED",
  "source": "AP · CNN", "scene": "epstein", "label": "TO TRUMP",
  "headline": "Epstein files bill lands on Trump's desk",
  "body": "Senate unanimous Wed; House 419-4 Tue. Survivors could sue DOJ over withheld files."},
 {"num": 12, "region": "South Asia", "kicker": "12 · SOUTH ASIA · NEW DELHI — POLITICS", "chip": "CONFIRMED",
  "source": "REUTERS", "scene": "india", "label": "VOTE TODAY",
  "headline": "Rajya Sabha votes today on 850-seat bills",
  "body": "Decides Thu: delimitation + 33% women's seats; needs 163, counts ~175."},
 {"num": 13, "region": "North America", "kicker": "13 · N. AMERICA · WASHINGTON — TECH", "chip": "REPORTED",
  "source": "AP · NBC", "scene": "hearing", "label": "12 HOURS",
  "headline": "Huang faces Senate after 12-hour grilling",
  "body": "Lawmakers called CEO evasive on chips to China; public Senate Banking hearing today."},
 {"num": 14, "region": "Latin America", "kicker": "14 · LATIN AMERICA · CARREFOUR — SECURITY", "chip": "REPORTED",
  "source": "FRANCE 24", "scene": "haiti", "label": "3 YEARS HELD",
  "headline": "Haiti sends Salvadoran troops into Carrefour",
  "body": "Wed launch, reported Thu: soldiers move to retake gang-held town."},
 {"num": 15, "region": "Space", "kicker": "15 · SPACE · EARTH FLYBY — SCIENCE", "chip": "FORECAST",
  "source": "NASA JPL", "scene": "clipper", "label": "20:14 UTC",
  "headline": "Europa Clipper due to skim Earth tonight",
  "body": "20:14 UTC Thu, 3,200km west of Africa; 9 instruments on."},
]

# Stories 16-41: (number, text, source). Every one names its source.
ALSO = [
 (16, "Nigeria: 40+ killed in Mon Niger State attacks", "Reuters"),
 (17, "Congo: Kabila-led rebels hold S. Kivu towns; 6,000 fled", "Reuters"),
 (18, "Israel: Eisenkot bloc 48 seats; mandate ends Sun", "Reuters"),
 (19, "Ukraine: Rosatom proposes Sat ceasefire at plant", "IAEA"),
 (20, "UK: to sanction Rassvet, Russia's Starlink answer", "BBC"),
 (21, "US: Supreme Court heard AR-15 ban case Wed", "AP"),
 (22, "Bangladesh: Hasina puts off 16 Dec return; by 31 Dec", "Reuters"),
 (23, "California: storm floods south; 10.3in of rain", "AP"),
 (24, "Chess: Game 8 today; Sindarov leads Gukesh 4.5-2.5", "FIDE"),
 (25, "Pentagon: confirms China tested space weapon in Oct", "Reuters"),
 (26, "Japan: yen 161.47; Katayama-Bessent call Thu", "Kyodo"),
 (27, "Nepal: August flood death toll put at 3,915", "Kyodo"),
 (28, "Indonesia: 17 dead in Papua; Prabowo urges protection", "CNA"),
 (29, "S. Africa: 122 bodies found in funeral-fraud probe", "BBC"),
 (30, "West Bank: Pope condemns settler church fires", "AP"),
 (31, "Brussels: Rubio warns Ukraine war may spread to NATO", "BBC"),
 (32, "Arabian Sea: EU boards suspected shadow-fleet tanker", "BBC"),
 (33, "PNG: parliament rejected Bougainville bid 81-25 Tue", "RNZ"),
 (34, "Estonia: Russia crossings shut since 1 Dec", "AP"),
 (35, "Spain: Feijóo to govern as far right enters govt", "BBC"),
 (36, "Texas: Fort Hood gunman to appeal firing-squad term", "BBC"),
 (37, "Football: Newcastle 2-1 Man Utd; Barnes brace", "AP"),
 (38, "Oxford: 'slopaganda' named word of the year", "OUP"),
 (39, "Omaha: tributes continue for Warren Buffett, 96", "AP"),
 (40, "S. Korea: inflation eases to 2.7% in Nov", "Yonhap"),
 (41, "Oceania: M5.3 quake shakes Mackay, Queensland", "ABC"),
]

NUMBERS = [
 ("25", "killed across Ukraine"),
 ("2.05C", "November above pre-industrial"),
 ("9 years", "Kim Keon Hee in all"),
 ("20,000+", "Gaza tents flooded"),
 ("224", "dead off Mauritania"),
 ("$95.53", "Brent Thu 02:05 GMT"),
]

TONIGHT = ("STILL TO COME TODAY — 14:00 Rajya Sabha result due + Chess Game 8: Gukesh must win · "
           "15:00 Huang before Senate Banking · 20:14 Europa Clipper closest approach (times UTC)")

DATE_CHECK = ("EARLIER NEWS, NOT SHOWN AS 3 DEC — Warren Buffett (96) and Michael Caine (93) died 1 Dec · "
              "Alaska M7.4 quake 29-30 Nov · Mexico M6.8 quake 30 Nov · Myanmar bus crash 29 Nov · "
              "Kim's Beijing arrival 1 Dec · Spain election 29 Nov · Gaia data release 2 Dec.")

FOOTER = ("Every story happened or was first reported on Thu 3 Dec 2026, except items date-noted Wed/Tue. "
          "OFFICIAL: authority's word · CONFIRMED: 2+ outlets · REPORTED: one outlet · CLAIM: one side · "
          "FORECAST: due today. Scenes are drawn, not photographs.")

# Map pins for pictured stories, as (x, y) fractions of the map box.
# Story 3 (climate) is global and story 15 (Clipper) is in orbit:
# both are noted at the map's edge instead of pinned.
PINS = {
 1: (0.575, 0.27),   # Kyiv
 2: (0.810, 0.37),   # Seoul
 4: (0.730, 0.26),   # Tianjin
 5: (0.635, 0.46),   # Hormuz
 6: (0.590, 0.52),   # Riyadh
 7: (0.560, 0.43),   # Gaza
 8: (0.420, 0.48),   # off Mauritania
 9: (0.530, 0.57),   # Sudan / Horn
 10: (0.580, 0.36),  # Lebanon
 11: (0.265, 0.31),  # Washington
 12: (0.680, 0.48),  # New Delhi
 13: (0.215, 0.39),  # Washington (Senate)
 14: (0.195, 0.53),  # Haiti
}
