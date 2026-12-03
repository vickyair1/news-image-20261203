# data03.py — Thursday 3 December 2026 stories.
# Rule: happened / first reported 3 Dec 2026 by outlet dating, or scheduled 3 Dec.
# 2 Dec news is named in DATE CHECK, not carried as 3 Dec news.

PANELS = [
 {"num":1,"region":"Europe","kicker":"KYIV · EUROPE","chip":"REPORTED","source":"BBC · Reuters",
  "headline":"KYIV COUNTS ITS DEAD AS HEAT RETURNS",
  "body":"Ukraine's capital wakes to a rising toll after Russia's rare daytime barrage: at least 8 dead in Kyiv, 17 across Ukraine, a drone by Germany's embassy. Overnight, Mayor Klitschko says heat and water are restored; a nine-storey block still burns."},
 {"num":2,"region":"Asia-Pacific","kicker":"BEIJING · ASIA-PACIFIC","chip":"CONFIRMED","source":"Reuters · BBC",
  "headline":"KIM HEADS HOME FROM BEIJING",
  "body":"Kim leaves China today, closing the first North Korean state visit since 1982. He and Xi pledge to jointly defend sovereignty; the train pauses in Tianjin."},
 {"num":3,"region":"Africa","kicker":"MAURITANIA · AFRICA","chip":"REPORTED","source":"UN · BBC · AP",
  "headline":"224 FEARED DEAD AT SEA",
  "body":"Bargny families await names after a 300+ migrant boat capsized off Mauritania. UN fears 224 dead; El Pais counts 118 bodies, AP at least 50."},
 {"num":4,"region":"Middle East","kicker":"RIYADH · MIDDLE EAST","chip":"REPORTED","source":"AP · Tribune",
  "headline":"MISSILES DOWNED AT RIYADH",
  "body":"Saudi Arabia intercepts two cruise missiles bound for Riyadh and six drones; Houthis claim a gas strike. Pakistan flies troops to defend the kingdom."},
 {"num":5,"region":"Global","kicker":"SPACE · GLOBAL","chip":"CLAIM","source":"Ars Technica · Reuters",
  "headline":"CHINA TESTED WEAPON IN ORBIT",
  "body":"Pentagon confirms China tested a kinetic space weapon in low orbit in late October, able to hit a satellite. Beijing calls for peaceful use."},
 {"num":6,"region":"Middle East","kicker":"LEBANON · MIDDLE EAST","chip":"REPORTED","source":"UN OHCHR",
  "headline":"UN FINDS WAR CRIMES IN LEBANON",
  "body":"UN finds reasonable grounds Israel committed war crimes in Lebanon since March; Hezbollah accused too. Israel rejects the report."},
 {"num":7,"region":"Science","kicker":"NASA · SCIENCE","chip":"CONFIRMED","source":"NASA",
  "headline":"CLIPPER SWINGS PAST EARTH",
  "body":"Clipper flies 3,200 km over Africa at 20:14 UTC, stealing Earth's gravity toward Jupiter. Arrival April 2030; all nine instruments on."},
 {"num":8,"region":"Americas","kicker":"WASHINGTON · AMERICAS","chip":"CONFIRMED","source":"CNN · Reuters",
  "headline":"SENATE SENDS EPSTEIN BILL TO TRUMP",
  "body":"Senate sends Trump Epstein-files bill. House backed it 419-4."},
 {"num":9,"region":"Asia-Pacific","kicker":"DELHI · ASIA-PACIFIC","chip":"CONFIRMED","source":"The Hindu",
  "headline":"INDIA DEBATES WOMEN'S SEATS",
  "body":"Upper house debates bigger Lok Sabha, women's seats today."},
 {"num":10,"region":"Americas","kicker":"LOS ANGELES · AMERICAS","chip":"CONFIRMED","source":"Variety",
  "headline":"DUNE THREE PREMIERES",
  "body":"Premiere at TCL Chinese Theatre today. Opens 18 Dec; Oxford's word: 'slopaganda'."},
 {"num":11,"region":"Americas","kicker":"FORT HOOD · AMERICAS","chip":"REPORTED","source":"AP · Court",
  "headline":"EXECUTION DAY, STAYED",
  "body":"Hasan due before a firing squad at 13:00 today. Stayed to June 2027; Justice appeals."},
 {"num":12,"region":"Asia-Pacific","kicker":"MYANMAR · ASIA-PACIFIC","chip":"REPORTED","source":"Straits Times",
  "headline":"MYANMAR BOMBS HOSPITALS",
  "body":"Ruler hosts officials as jets level hospitals in rebel areas. Suu Kyi jailed; ICJ verdict looms."},
 {"num":13,"region":"Europe","kicker":"KHARKIV · EUROPE","chip":"REPORTED","source":"Kyiv officials",
  "headline":"KHARKIV MOURNS",
  "body":"Kharkiv mourns 14+ dead in Kyiv-Kharkiv attacks. Britain summons Russia's envoy."},
 {"num":14,"region":"Europe","kicker":"BERLIN · EUROPE","chip":"REPORTED","source":"Reuters",
  "headline":"GERMANY'S SPACE DEFENCE",
  "body":"Berlin plans 6.7bn euros for space defence. Trump urges $1.5tn US budget."},
]

# (lead-in, text, region) — 36 briefs
BRIEFS = [
 ("Bannu","blast kills 3 pupils, driver; 17 hurt","Asia-Pacific"),
 ("Shehbaz","in St Petersburg; Iran visit due today","Asia-Pacific"),
 ("Petrol","Pakistan price up to Rs312/litre today","Business"),
 ("Brent","above $96 on Hormuz mine fears","Business"),
 ("PTI","Khan has not backed 28th Amendment","Asia-Pacific"),
 ("Polio","Pakistan's 11th case of 2026, in Khyber","Asia-Pacific"),
 ("Fog","Punjab motorways shut; rain due today","Asia-Pacific"),
 ("Bagh","policeman killed at Kashmir checkpoint","Asia-Pacific"),
 ("Swat","quake jolts Swat and Shangla","Asia-Pacific"),
 ("Umrah","4.1m pilgrims in Q2, Saudi figures","Middle East"),
 ("Netflix","Pakistan asks to suspend Indian shows","Culture"),
 ("Cricket","NZ v India 2nd Test, Christchurch","Sport"),
 ("NFL","Chiefs at Rams, Thursday night","Sport"),
 ("Football","Fulham at Tottenham tonight","Sport"),
 ("Coppa","Juventus v Sassuolo today","Sport"),
 ("ILT20","Gulf Giants v Abu Dhabi KR","Sport"),
 ("F1","Abu Dhabi finale weekend opens","Sport"),
 ("Golf","Australian Open, Kingston Heath","Sport"),
 ("Swimming","World short-course day 3, Beijing","Sport"),
 ("NBA","Celtics-Hornets headline tonight","Sport"),
 ("MLS Cup","Revolution v Union today","Sport"),
 ("Shield","South Australia v Tasmania starts","Oceania"),
 ("CSA","Dolphins v Boland, four-day game","Africa"),
 ("IPCC","virtual climate talks end today","Global"),
 ("Cyprus","Schengen-ready, awaits EU Council","Europe"),
 ("S-400","Trump: Turkey to drop S-400s; unconfirmed","Europe"),
 ("Visas","China visa-free for 49 states to 2028","Asia-Pacific"),
 ("Kuwait","drone that killed 6 evaded defences","Middle East"),
 ("NATO","Rubio warns Ukraine war may spread","Global"),
 ("Mykolaiv","drone hits district, one injured","Europe"),
 ("Odesa","strike hits food depot","Europe"),
 ("Sudan","front lines shift at Bara, al-Obeid","Africa"),
 ("Barcelona","fire kills four, wounds eleven","Europe"),
 ("Deport","Malaysia to return 7,000 to Myanmar","Asia-Pacific"),
 ("Ireland","six white-ball games in Pakistan, Jan","Sport"),
 ("Wingman","China FH-97A drone flies as aircraft","Science"),
]

REGIONS = ["Europe","Asia-Pacific","Middle East","Americas","Africa","Oceania","Global","Science","Sport","Business","Culture"]

NUMBERS = [
 ("50","STORIES TODAY"),("11","REGIONS"),("224","FEARED DEAD AT SEA"),
 ("17","KILLED IN UKRAINE"),("3,200km","CLIPPER FLYBY"),("$96+","BRENT A BARREL"),
]

TIMELINE = [
 ("00:54","Pentagon","China orbit test"),("08:08","Pakistan","troops to Saudi"),
 ("13:00","Fort Hood","execution stayed"),("20:00","London","Fulham at Spurs"),
 ("20:14","Orbit","Clipper flyby"),
]

DATE_CHECK_1 = "DATE CHECK — LEFT OUT AS 2 DEC NEWS: Kim-Xi summit honours; Kyiv barrage itself (today toll/restoration carried); Cherkasy bridge; West Bank church arsons; Thai-Myanmar stray bullets; Buffett dies at 96; Shehbaz-Putin deals; Spain result (29 Nov). All 50 stories above: Thu 3 Dec 2026."
DATE_CHECK_2 = ""
SOURCES_LINE = "SOURCES: BBC Reuters AP UN NASA Hindu Straits Times Variety CNN Dawn Tribune Ars Technica · CONFIRMED=verified REPORTED=attributed CLAIM=official assertion"
