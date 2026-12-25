import csv
import re
from datetime import date, datetime, timedelta

OUT = "Portland-Holiday-Events-2026.ics"
DTSTAMP = "20261225T131858Z"

MODA = "Moda Center, 1 N Center Ct St, Portland, OR 97227"
ALADDIN = "Aladdin Theater, 3017 SE Milwaukie Ave, Portland, OR 97202"
SCHNITZ = "Arlene Schnitzer Concert Hall, 1037 SW Broadway, Portland, OR"
NEWMARK = "Newmark Theatre, 1111 SW Broadway, Portland, OR 97205"
KELLER = "Keller Auditorium, 222 SW Clay St, Portland, OR 97201"
REVHALL = "Revolution Hall, 1300 SE Stark St, Portland, OR 97214"
SQUARE = "Pioneer Courthouse Square, 701 SW 6th Ave, Portland, OR 97204"
ZOO = "Oregon Zoo, 4001 SW Canyon Rd, Portland, OR 97221"
PIR = "Portland International Raceway, 1940 N Victory Blvd, Portland, OR 97217"
OCC = "Oregon Convention Center, Hall D, 777 NE Martin Luther King Jr Blvd, Portland, OR 97232"
EXPO = "Portland Expo Center, 2025 N Expo Rd, Portland, OR 97217"
BAZAAR = "1715 NW 17th Ave, Portland, OR"
RIVERPLACE = "RiverPlace Marina, Portland, OR"
MISFIT = "Imperfecta Gallery, 809 NW Flanders St, Portland, OR"
GLEASON = "M. James Gleason Boat Ramp, Portland, OR"

S_EVEROUT = "https://everout.com/portland/holidays/"
S_STAY = "https://www.stayportland.com/guide/portland-fall-winter-holidays"
S_STAY2 = "https://www.stayportland.com/guide/portland-events-festivals"
S_WW = "https://www.wweek.com/culture/2026/11/03/get-busy-what-to-do-in-portland-nov-410-2026/"
S_WW2 = "https://www.wweek.com/culture/2026/11/10/what-to-do-in-portland-nov-11-17-2026/"
S_WW3 = "https://www.wweek.com/culture/2026/11/17/get-busy-what-to-do-in-portland-nov-1824-2026/"
S_ZOO_SENSORY = "https://www.oregonzoo.org/sensory-night"
S_KOA = "https://portland.kidsoutandabout.com/content/101-ideas-holiday-family-fun-portland"
S_SHIPS = "https://www.christmasships.org/parade-schedule"
S_OBT = "https://www.obt.org/event/the-nutcracker-2026-27/"
S_PEACOCK = "https://peacocklane.org/"
S_OCC = "https://www.oregoncc.org/attend/events/2026/12/crafty-wonderland-holiday-art-craft-market-2026"
S_EXPO = "https://www.expocenter.org/events/portland-holiday-market-0"
S_ZOO = "https://thrillzing.com/seasonal-events/zoolights-2026-oregon-zoo/"
S_TC = "https://thechristmas.com/blogs/events/portland-christmas-lights"
S_LIGHTS = "https://portland-christmas-lights.pages.dev/events"
S_AC_POPS = "https://www.allclassical.org/?p=111029"
S_AC_GOSPEL = "https://www.allclassical.org/?p=111028"
S_ORS_GOSPEL = "https://orsymphony.org/productions/2627/gospel-christmas-2026/"
S_ORS_POPS = "https://www.orsymphony.org/productions/2627/holiday-pops-spectacular"
S_ORS_BRASS = "https://orsymphony.org/productions/2627/holiday-brass"
S_ORS_HOME = "https://www.orsymphony.org/productions/2627/home-alone-in-concert"
S_ORS_NINTH = "https://www.orsymphony.org/productions/2627/new-years-eve-with-beethovens-ninth"
S_ZOO_LIGHTS = "https://www.oregonzoo.org/lights"
S_ZOO_BREW = "https://www.oregonzoo.org/brewlights"
S_ORHF = "https://orhf.org/holiday-express/"
S_GROTTO = "https://thegrotto.org/christmas-festival-of-lights/"
S_TUBA = "https://www.thesquarepdx.org/event/35th-annual-tuba-christmas-concert/"
S_PITTOCK = "https://pittockmansion.org/exhibits/"
S_OBT_TEMPLE = "https://www.oregonbuddhisttemple.com/craft-fair"
S_FOODGIFT = "https://pdxparent.com/pdx-holiday-fun/"
S_SANTACON = "https://allevents.in/portland/portland-santacon-2026-formerly-stumptown-santacon/200029584973401"
S_WW4 = "https://wweek.com/culture/2026/12/01/get-busy-what-to-do-in-portland-dec-2-8-2026/"
S_KATU_YULE = "https://katu.com/amnw/am-northwest-lifestyle-health/portland-gay-mens-chorus-swings-into-the-holidays-with-cool-yule"
S_OPB_HANUKKAH = "https://www.opb.org/article/2026/12/03/oregon-southwest-washington-hanukkah-celebrations/"
S_FOODGIFT2 = "https://www.thecraftmap.com/fair/37th-annual-holiday-food-gift-festival-nov-13th-15th-hillsboro-or"
S_PYP = "https://portlandyouthphil.org/events/events/65th-annual-concert-at-christmas/1308"
S_PSU_GARDEN = "https://www.pdx.edu/arts/events/holiday-garden-featuring-chamber-choir-bells-cascades-handbell-choir"
S_PBO_MESSIAH = "https://pbo.org/2026-27-season/handels-messiah-2026"
S_SCANFAIR_SAT = "https://www.nordicnorthwest.org/event-details/scanfair-2026-2026-12-12-09-00"
S_SCANFAIR_SUN = "https://www.nordicnorthwest.org/event-details/scanfair-2026-2026-12-13-09-00"
S_RESER_KALANI = "https://thereser.org/events/kalani-pea-hawaiian-christmas/"
S_WW5 = "https://wweek.com/culture/2026/12/08/get-busy-what-to-do-in-portland-dec-915-2026/"
S_NYE = "https://www.thesquarepdx.org/event/new-years-eve-downtown-presented-by-boeing-live-drones-dancing-and-fun-in-the-square/"
S_STORYBOOK = "https://www.obt.org/event/storybook-nutcracker-2026-27/"
S_RESER_MEYER = "https://thereser.org/events/aaron-meyer-rock-the-holidays/"
S_RESER_WATSON = "https://thereser.org/events/cedric-watson-creole-christmas/"
S_RESER_KIDS = "https://thereser.org/events/kids-new-years-eve/"
S_KWANZAA = "https://beavertonvalleytimes.com/2026/12/10/beaverton-kwanzaa-celebration-on-tap-for-thprd-rec-center/"
S_BING = "https://pdxparent.com/event-single/bing-in-the-new-year-in-milwaukie/"
S_VOICES = "https://www.travelportland.com/event/690b9bfa63d2175e955e46b4"
S_NOBHILL = "https://www.travelportland.com/event/6ae5595fe47c165ce7342ecf/"
S_CANDLE = "https://www.travelportland.com/event/6acd58f5139c123b2068e173/"
S_SQ_PERF = "https://www.travelportland.com/event/6aec744872a5a09b48495cc7/"
S_CAROL = "https://portlandplayhouse.org/shows-events/acc26/"
S_BB = "https://bagnbaggage.org/event/every-christmas-story-ever-told-and-then-some/2026-12-19/"
S_HART = "https://www.downtownhillsboro.org/connections/23363-hillsboro-artists-regional-theatre-hart/events/2026/12/11/609986/the-four-old-broads-christmas-extravaganza-at-hart-3/"
S_TRIB = "https://portlandtribune.com/2026/12/14/rock-violins-and-a-snowman-scavenger-hunt/"
S_SILVER = "https://www.broadwayrose.org/silver-belles"
S_PITTOCK_VISIT = "https://pittockmansion.org/visit/"
S_WW6 = "https://www.wweek.com/culture/2026/12/15/get-busy-what-to-do-in-portland-dec-1622-2026/"
S_WINTERWON = "https://winterwonderlandportland.com/drive-the-lights/"
S_PSU_NUT17 = "https://www.pdx.edu/events/classical-ballet-academy-nutcracker-17"
S_PSU_NUT18 = "https://www.pdx.edu/events/classical-ballet-academy-nutcracker-18"
S_PSU_KIDNUT = "https://www.pdx.edu/events/classical-ballet-academy-childrens-nutcracker-11"
S_SINATRA = "https://www.travelportland.com/event/6acd13c7139c123b2068adf8/"
S_Y2K = "https://www.mcmenamins.com/events/278503-2000s-new-years-eve-y2k-ball"
S_EAGLE = "https://www.eagleportland.com/events/new-years-eve-2026"
S_PDXE = "https://www.pdx-events.com/holidays/"
S_PDXE_NYE = "https://www.pdx-events.com/new-years-eve/"
S_LANSU = "https://lansugarden.org/"
S_REINDEER = "https://www.rockwoodmarkethall.com/events/reindeer-in-rockwood-2026"
S_ESTACADA = "https://estacadanews.com/2026/12/16/bulletin-board-dec-16-2026/"
S_CDNUT = "https://vdausa.org/event/sensory-friendly-nutcracker-presented-by-columbia-dance/"
S_HILLS = "https://washougalmx.ticketspice.com/holidays-in-the-hills-2026"
S_OMSI = "https://omsi.edu/exhibits/planetarium/"
S_PAM = "https://portlandartmuseum.org/event/white-christmas-sing-a-long-1954/"
S_STUMPSOUL = "https://albertarosetheatre.com/event/stumptown-soul-holiday-spectacular-3/alberta-rose-theatre/portland-oregon/"
S_BENRICE = "https://events.extrachill.com/events/ben-rices-christmas-guitar-summit"
S_CAROLS = "https://feverup.com/m/652175"
S_SINGMESSIAH = "https://www.eventbrite.com/e/sing-along-messiah-2026-tickets-2002484403757"
S_SOLSTICE = "https://thatoregonlife.com/events/winter-solstice-celebration-butterchurch-smorkyrka-with-scandi-dance-lessons-and-a-winter-song-circle/"
S_SHIPS_PDF = "https://static1.squarespace.com/static/682cc0abd9177331b7fdee13/t/69838ada27a8317baa937dca/1770228443014/2026+Columbia+download+schedule.pdf"
S_MERC_YIR = "https://www.portlandmercury.com/year-in-review-2026/do-this-do-that-december-2026-january-2027/"
S_POWWOW = "https://pdxparent.com/event-single/native-american-new-years-eve-sobriety-powwow/"
S_CRUISE = "https://www.eventbrite.com/e/portland-new-years-eve-party-cruise-2027-on-the-boardwalk-tickets-1985354789620"
S_BEAR = "https://www.eventbrite.com/e/bearracuda-portland-nye-2027-tickets-2004864781531"
S_HITM = "https://www.eventbrite.com/e/new-years-eve-party-w-hit-machine-2027-tickets-2004615864012"
S_DARCELLE = "https://erp.darcellexv.com/events/tag/dragshow/"
S_EYECANDY = "https://www.travelportland.com/event/6aea37b806b776c0f5a26b06/"
S_TP_NYE = "https://www.travelportland.com/events/new-years-eve-events/"
S_HOLOCENE = "https://www.holocene.org/events/2026-12-31-new-year-new-diva-nye-disco-spa"
S_WW7 = "https://www.wweek.com/culture/2026/12/22/get-busy-what-to-do-in-portland-dec-2329-2026/"
S_WOODLARK = "https://www.travelportland.com/event/6b204315e28056f7fb66eb92/"
LANSU = "Lan Su Chinese Garden, 239 NW Everett St, Portland, OR 97209"
SKYVIEW = "Skyview Concert Hall, 1300 NW 139th St, Vancouver, WA 98685"
ALBERTAROSE = "Alberta Rose Theatre, 3000 NE Alberta St, Portland, OR 97211"
CASTAWAY = "Castaway Portland, 1900 NW 18th Ave, Portland, OR 97209"
LINCOLN = "Lincoln Performance Hall, 1620 SW Park Ave, Portland, OR"
MARRIOTT = "Portland Marriott Downtown Waterfront, 1401 SW Naito Pkwy, Portland, OR 97201"
ETP = "Experience Theatre Project, 18850 SW Alexander St, Aloha, OR"
RESER = "Patricia Reser Center for the Arts, 12625 SW Crescent St, Beaverton, OR 97005"
VAULT = "The Vault Theater, 350 E Main St, Hillsboro, OR"
NOBHILL = "Nob Hill Christmas + Santaland, 2034 NW 26th Ave, Portland, OR 97210"
OLDCHURCH = "The Old Church Concert Hall, 1422 SW 11th Ave, Portland, OR 97201"
ROSECITY = "Rose City Park United Methodist Church, 5830 NE Alameda St, Portland, OR 97213"
FIRSTCONG = "Sanctuary Hall at First Congregational, 1126 SW Park Ave, Portland, OR 97205"
OCC_SCAN = "Oregon Convention Center, 777 NE Martin Luther King Jr Blvd, Portland, OR 97232"


def eo(slug):
    return f"https://everout.com/portland/events/{slug}/"


NO_TIME = "Time not listed in the sources, so this is an all-day entry. Check before going."

# (date, weekday, start "HH:MM" or None, end or None, title, location, notes, source)
E = [
    ("2026-11-06", "Fri", "10:00", "19:00", "Portland Holiday Market", EXPO, "", S_EXPO),
    ("2026-11-07", "Sat", "10:00", "19:00", "Portland Holiday Market", EXPO, "", S_EXPO),
    ("2026-11-08", "Sun", "10:00", "18:00", "Portland Holiday Market", EXPO, "", S_EXPO),
    ("2026-11-08", "Sun", "20:00", None, "Derek Hough: Dance for the Holidays", SCHNITZ, "", eo("derek-hough-dance-for-the-holidays/e249490")),
    ("2026-11-10", "Tue", "09:00", "10:30", "Stimson Lumber Tree Arrival", SQUARE, "Free. The city's tree arrives at the Square.", S_WW),
    ("2026-11-12", "Thu", "19:30", None, "Jim Brickman", "Patricia Reser Center for the Arts, 12625 SW Crescent St, Beaverton, OR 97005", "", eo("jim-brickman-piano-sensation/e260328")),
    ("2026-11-13", "Fri", "17:30", "21:30", "BrewLights (21+)", ZOO, "General entry 5:30 PM, early entry 4:30 PM. Taps close 9 PM.", S_ZOO_BREW),
    ("2026-11-14", "Sat", "17:30", "21:30", "BrewLights (21+)", ZOO, "General entry 5:30 PM, early entry 4:30 PM. Taps close 9 PM.", S_ZOO_BREW),
    ("2026-11-13", "Fri", "11:00", "18:00", "Holiday Food & Gift Festival", "Westside Commons, 801 NE 34th Ave, Hillsboro, OR", "37th annual, Nov 13-15 at a new location. Hours are listed for Nov 13 only, so check Saturday and Sunday hours. Venue from The Craft Map: " + S_FOODGIFT2, S_FOODGIFT),
    ("2026-11-13", "Fri", "16:00", "17:00", "Misfit Toys Puppet Show", MISFIT, "Free; reserve online. With North Pole Studio. Also Nov 14.", S_WW2),
    ("2026-11-14", "Sat", "16:00", "17:00", "Misfit Toys Puppet Show", MISFIT, "Free; reserve online. With North Pole Studio.", S_WW2),
    ("2026-11-14", "Sat", "09:00", "15:00", "Oregon Buddhist Temple Holiday Craft Fair", "Oregon Buddhist Temple, 3720 SE 34th Ave, Portland, OR 97202", "11th annual. Free entry.", S_OBT_TEMPLE),
    ("2026-11-15", "Sun", None, None, "ZooLights Member Preview Night", ZOO, "Oregon Zoo members. " + NO_TIME, S_ZOO_LIGHTS),
    ("2026-11-16", "Mon", None, None, "Pittock Mansion: Home for the Holidays opens", "Pittock Mansion, 3229 NW Pittock Dr, Portland, OR 97210", "Holidays from Around the World, through Jan 10, 2027. Closed Thanksgiving, Christmas Day and New Year's Day. Open 9 AM-4 PM (Tuesdays noon-4 PM), last entry 3:30 PM. Adults $18, seniors and students $16, youth 6-18 $15, under 6 free. Hours and prices: " + S_PITTOCK_VISIT, S_PITTOCK),
    ("2026-11-16", "Mon", "16:30", "20:30", "ZooLights Sensory Friendly Night", ZOO, "$13-$22. Tickets through the zoo shop.", S_ZOO_SENSORY),
    ("2026-11-19", "Thu", "18:45", None, "Die Hard: The Musical Parody (Funhouse Lounge)", "The Foster Theater, 5444 SE Foster Rd, Portland, OR", "Holiday parody show. 6:45 PM Thu-Sat and 2 PM Sun through Nov 29. $45-$55, all ages. The production moves back to Funhouse Lounge in December.", S_WW3),
    ("2026-11-20", "Fri", "10:00", "18:00", "Plucky Maidens Holiday Fest", "Oaks Park Dance Pavilion, 7805 SE Oaks Park Way, Portland, OR 97202", "Free.", eo("plucky-maidens-holiday-fest/e262024")),
    ("2026-11-21", "Sat", "10:00", "18:00", "Plucky Maidens Holiday Fest", "Oaks Park Dance Pavilion, 7805 SE Oaks Park Way, Portland, OR 97202", "Free.", eo("plucky-maidens-holiday-fest/e262024")),
    ("2026-11-20", "Fri", "16:30", "20:30", "ZooLights opens", ZOO, "Runs through Jan 3, 2027, from 4:30 PM. Closed Nov 24-26 and Dec 25. Closing time varies by night. Jan 1-2 are 21+.", S_ZOO_LIGHTS),
    ("2026-11-20", "Fri", "17:00", "21:00", "Silverton Christmas Market opens", "Oregon Garden, 879 W Main St, Silverton, OR 97381", "Most nights through Dec 31, 5-9 PM. Popular nights sell out, so check open dates when booking.", eo("silverton-christmas-market/e261641")),
    ("2026-11-20", "Fri", None, None, "'Twas the Night Before Nutcracker opens (21+)", "Can Can's Paris Theatre, 6 SW 3rd Ave, Portland, OR 97204", "Runs on select dates through Jan 3, 2027. " + NO_TIME, eo("can-cans-twas-the-night-before-nutcracker/e261638")),
    ("2026-11-27", "Fri", "17:00", "18:00", "Christmas Ships: Vancouver Santa Escort", "Grant Street Pier, Vancouver, WA", "Combined fleet to Vancouver Waterfront. Schedule can change for weather or safety.", S_SHIPS),
    ("2026-11-27", "Fri", "16:30", "23:00", "Winter Wonderland opens", PIR, "Drive-through nightly through Dec 31. Mon-Thu 5-10 PM, Fri-Sun 4:30-11 PM, and every night Dec 16-25 4:30-11 PM. No drive-through Nov 29-Dec 1.", S_WINTERWON),
    ("2026-11-27", "Fri", "17:00", "21:30", "Grotto Christmas Festival of Lights opens", "The Grotto, 8840 NE Skidmore St, Portland, OR 97220", "Nightly 5-9:30 PM through Dec 30, closed Dec 25. Grounds close at 10 PM. Entrance at NE 85th and Sandy Blvd.", S_GROTTO),
    ("2026-11-27", "Fri", "17:30", "18:45", "42nd Annual Tree Lighting Ceremony", SQUARE, "Community sing-along with Santa.", S_STAY),
    ("2026-11-27", "Fri", "20:00", None, "The Storm Large Holiday Ordeal (Night 1)", ALADDIN, "", eo("the-storm-large-holiday-ordeal/e258693")),
    ("2026-11-27", "Fri", "10:00", None, "Holiday Express steam train begins", "Oregon Rail Heritage Center, 2250 SE Water Ave, Portland, OR 97214", "Fri-Sun through Dec 27, plus Dec 21-23. No trains Dec 24-25. Departures at 10, 11:30, 1, 2:30, 4, 5:30 and 7, but not every departure runs every day, so check the schedule. Arrive 20 minutes early.", S_ORHF),
    ("2026-11-27", "Fri", None, None, "A Christmas Celebration: Portland Choir & Orchestra", NEWMARK, "With Nathan Pacheco. Multiple shows Nov 27-28. " + NO_TIME, eo("a-christmas-celebration-portland-choir-orchestra-with-nathan-pacheco/e257195")),
    ("2026-11-28", "Sat", "13:00", "19:00", "Inaugural Holiday Bazaar Brewfest (21+)", "Crystal Ballroom, 1332 W Burnside St, Portland, OR 97209", "", eo("inaugural-holiday-bazaar-brewfest/e256356")),
    ("2026-11-28", "Sat", "15:30", None, "Trans-Siberian Orchestra (matinee)", MODA, "The Ghosts of Christmas Eve.", eo("trans-siberian-orchestra-the-ghosts-of-christmas-eve/e255450")),
    ("2026-11-28", "Sat", "20:00", None, "Trans-Siberian Orchestra (evening)", MODA, "The Ghosts of Christmas Eve.", eo("trans-siberian-orchestra-the-ghosts-of-christmas-eve/e255450")),
    ("2026-11-28", "Sat", "20:00", None, "The Storm Large Holiday Ordeal (Night 2)", ALADDIN, "", eo("the-storm-large-holiday-ordeal/e258693")),
    ("2026-11-28", "Sat", None, None, "Scandinavian Christmas Goat Market", "Norse Hall, 111 NE 11th Ave, Portland, OR", NO_TIME, S_KOA),
    ("2026-11-28", "Sat", None, None, "Black Nativity opens", "Alberta Abbey, 126 NE Alberta St, Portland, OR 97211", "Multiple shows through Dec 6. " + NO_TIME, eo("black-nativity/e261195")),
    ("2026-11-29", "Sun", "16:15", "21:30", "Bike the Lights at Winter Wonderland", PIR, "", S_STAY2),
    ("2026-11-30", "Mon", "16:15", "21:30", "Lights & Leashes at Winter Wonderland", PIR, "Dog walk through the lights. Also Dec 1.", S_STAY),
    ("2026-11-30", "Mon", "19:00", None, "Jake Shimabukuro: Holidays in Hawai'i", NEWMARK, "", eo("jake-shimabukuro-holidays-in-hawai-i/e258358")),
    ("2026-12-01", "Tue", "16:15", "21:30", "Lights & Leashes at Winter Wonderland", PIR, "Dog walk through the lights.", S_STAY),
    ("2026-12-01", "Tue", "20:00", None, "A John Waters Christmas", ALADDIN, "", eo("a-john-waters-christmas/e242479")),
    ("2026-12-03", "Thu", "16:00", "23:00", "Portland Night Market (Dec 3-6)", "100 SE Alder St, Portland, OR", "Listed as 4-11 PM. Hours can differ by day.", S_STAY2),
    ("2026-12-04", "Fri", "16:00", "20:00", "Beaverton Winter Lights & Tree Lighting", "Beaverton City Park, 12500 SW 3rd St, Beaverton, OR 97005", "", S_TC),
    ("2026-12-04", "Fri", "17:00", "20:00", "Multnomah Village Holiday Gala", "Multnomah Village, Portland, OR", "Free.", S_LIGHTS),
    ("2026-12-04", "Fri", None, None, "NOT-Cracker opens", NEWMARK, "Multiple shows Dec 4-6. " + NO_TIME, eo("not-cracker/e257201")),
    ("2026-12-05", "Sat", "14:00", None, "The Nutcracker opens (Oregon Ballet Theatre)", KELLER,
     "All shows: Dec 5 2 & 7:30; Dec 6 2; Dec 11 7:30; Dec 12 2 & 7:30; Dec 13 2; Dec 19 2 & 7:30; Dec 20 2 & 7:30; Dec 21 2 & 7:30; Dec 22 2 & 7:30; Dec 23 2 & 7:30; Dec 24 noon.", S_OBT),
    ("2026-12-05", "Sat", "20:00", None, "Matt Rogers: This Time It's Really Christmas", ALADDIN, "", eo("matt-rogers-this-time-its-really-christmas-tour/e255433")),
    ("2026-12-05", "Sat", "11:00", "16:00", "Portland Bazaar opens", BAZAAR, "Dec 5-6, 12-13, 19-20, 11 AM-4 PM. Preview hour at 10 AM on Dec 5.", S_TRIB),
    ("2026-12-05", "Sat", None, None, "Breakfast With Santa at Edgefield", "McMenamins Edgefield, 2126 SW Halsey St, Troutdale, OR 97060", "Also Dec 6. " + NO_TIME, eo("breakfast-with-santa/e260146")),
    ("2026-12-05", "Sat", "19:30", None, "Gospel Christmas (Oregon Symphony)", SCHNITZ, "Oregon Symphony lists 7:30 PM. A ticket reseller lists 7 PM. Also Dec 6 at 4 PM.", S_ORS_GOSPEL),
    ("2026-12-06", "Sun", "16:00", None, "Gospel Christmas (Oregon Symphony)", SCHNITZ, "", S_AC_GOSPEL),
    ("2026-12-06", "Sun", "20:00", None, "Choir! Choir! Choir! Un-SILENT NIGHT sing-along", REVHALL, "", eo("choir-choir-choir-un-silent-night-an-epic-holiday-sing-along/e239560")),
    ("2026-12-08", "Tue", "19:00", None, "In the Christmas Mood: Glenn Miller Orchestra", NEWMARK, "", eo("in-the-christmas-mood-with-the-glenn-miller-orchestra/e234172")),
    ("2026-12-09", "Wed", "19:30", None, "Merry-achi Christmas: Mariachi Sol de Mexico", SCHNITZ, "Date and time from EverOut. Kids Out and About lists Dec 6, so confirm with the venue.", eo("merry-achi-christmas-with-mariachi-sol-de-mexico-r-de-jose-hernandez/e237817")),
    ("2026-12-10", "Thu", None, None, "Multnomah Village Hanukkah Celebration", "Multnomah Village, Portland, OR", NO_TIME, S_KOA),
    ("2026-12-11", "Fri", "17:00", "21:00", "Crafty Wonderland First Pick Party", OCC, "Timed tickets. Venue is cashless.", S_OCC),
    ("2026-12-11", "Fri", "17:30", "22:00", "Portland Holiday Brew Fest (21+)", SQUARE, "Taps close 9:30 PM.", S_STAY),
    ("2026-12-11", "Fri", "20:00", None, "Christmas with CeCe Winans", SCHNITZ, "", eo("christmas-with-cece-winans/e248398")),
    ("2026-12-11", "Fri", "20:00", None, "Portland Gay Men's Chorus: Cool Yule", NEWMARK, "Also Dec 12 at 8 PM and Dec 13 at 3 PM.", S_KATU_YULE),
    ("2026-12-12", "Sat", "20:00", None, "Portland Gay Men's Chorus: Cool Yule", NEWMARK, "", S_KATU_YULE),
    ("2026-12-13", "Sun", "15:00", None, "Portland Gay Men's Chorus: Cool Yule", NEWMARK, "Listed as sold out.", S_KATU_YULE),
    ("2026-12-06", "Sun", "16:00", None, "Hanukkah Celebration & Menorah at the Square", SQUARE, "Free. Live music, Hanukkah foods and a chocolate gelt drop. OPB also mentions nightly menorah lightings at the Square during the week, without times.", S_OPB_HANUKKAH),
    ("2026-12-06", "Sun", "16:00", None, "Hanukkah Party (21+) at Congregation Neveh Shalom", "Congregation Neveh Shalom, Portland, OR", "Live music, latkes and vodka.", S_OPB_HANUKKAH),
    ("2026-12-06", "Sun", "16:00", None, "Carpathian-Pacific Express Klezmer for Hanukkah", "Gresham Arts Plaza, Gresham, OR", "", S_OPB_HANUKKAH),
    ("2026-12-06", "Sun", "19:00", None, "Havrayya Klezmer for Hanukkah", "Leikam Brewing, Portland, OR", "", S_OPB_HANUKKAH),
    ("2026-12-10", "Thu", "17:00", None, "Hanukkah Latkes for Families", "Mittleman Jewish Community Center, Portland, OR", "", S_OPB_HANUKKAH),
    ("2026-12-11", "Fri", None, None, "Hanukkah Dance Party at Leikam Brewing", "Leikam Brewing, Portland, OR", "Live DJs and latkes. Free registration. " + NO_TIME, S_OPB_HANUKKAH),
    ("2026-12-06", "Sun", "12:00", "16:00", "Holiday Cheer: A Celebration of Oregon Authors", "Oregon Historical Society, 1200 SW Park Ave, Portland, OR", "Free. Includes the Meier & Frank Santaland display and cocoa.", S_WW4),
    ("2026-12-12", "Sat", "10:00", "17:00", "Crafty Wonderland Holiday Market", OCC, "Timed entry. Venue is cashless.", S_OCC),
    ("2026-12-12", "Sat", "12:00", "22:00", "Portland Holiday Brew Fest (21+)", SQUARE, "Taps close 9:30 PM.", S_STAY),
    ("2026-12-12", "Sat", "14:00", None, "Holiday Pops Spectacular (Oregon Symphony)", SCHNITZ, "Also Dec 12 at 7:30 PM and Dec 13 at 2 PM.", S_ORS_POPS),
    ("2026-12-12", "Sat", "19:30", None, "Holiday Pops Spectacular (Oregon Symphony)", SCHNITZ, "", S_ORS_POPS),
    ("2026-12-12", "Sat", "18:00", "20:00", "Christmas on the Campground", "5414 SE Duke St, Portland, OR 97206", "Live Nativity at 6 and 7 PM.", S_TC),
    ("2026-12-12", "Sat", "10:00", "17:00", "ScanFair Nordic Christmas Market", OCC_SCAN, "Also Dec 13, 10 AM-4 PM.", S_SCANFAIR_SAT),
    ("2026-12-13", "Sun", "10:00", "17:00", "Crafty Wonderland Holiday Market", OCC, "Timed entry. Venue is cashless.", S_OCC),
    ("2026-12-13", "Sun", "18:00", "20:00", "Christmas on the Campground", "5414 SE Duke St, Portland, OR 97206", "Live Nativity at 6 and 7 PM.", S_TC),
    ("2026-12-13", "Sun", "14:00", None, "Holiday Pops Spectacular (Oregon Symphony)", SCHNITZ, "", S_ORS_POPS),
    ("2026-12-13", "Sun", "10:00", "16:00", "ScanFair Nordic Christmas Market", OCC_SCAN, "", S_SCANFAIR_SUN),
    ("2026-12-15", "Tue", "18:00", "22:00", "Peacock Lane opens (pedestrian-only)", "SE Peacock Ln, between SE Stark and SE Belmont, Portland, OR 97214", "Lights Dec 15-31, 6-10 PM. One banner on the official site says 11 PM. Pedestrian-only Dec 15 and 16. The Portland Tribune lists Dec 30 as the last night; the official site says Dec 31.", S_PEACOCK),
    ("2026-12-15", "Tue", "20:00", None, "JD McPherson: SOCKS Rock N' Roll Christmas", ALADDIN, "", eo("jd-mcpherson-socks-a-rock-n-roll-christmas-tour/e256196")),
    ("2026-12-16", "Wed", "18:00", "22:00", "Peacock Lane (pedestrian-only)", "SE Peacock Ln, between SE Stark and SE Belmont, Portland, OR 97214", "", S_PEACOCK),
    ("2026-12-17", "Thu", "19:30", None, "The Jinkx & DeLa Holiday Show", SCHNITZ, "", eo("the-jinkx-dela-holiday-show/e247954")),
    ("2026-12-17", "Thu", "19:30", None, "Holiday Brass (Oregon Symphony)", "Rose Auditorium, South Salem High School, Salem, OR", "In Salem, per the Oregon Symphony. EverOut listed the Schnitzer in Portland.", S_ORS_BRASS),
    ("2026-12-18", "Fri", "16:00", "23:00", "Portland Night Market (Dec 18-19)", "100 SE Alder St, Portland, OR", "Listed as 4-11 PM. Hours can differ by day.", S_STAY2),
    ("2026-12-19", "Sat", "19:30", None, "Snow Bar Chorale", REVHALL, "", eo("snow-bar-chorale/e250926")),
    ("2026-12-19", "Sat", "10:00", "17:00", "Portland Saturday Market final day of 2026", "Portland Saturday Market, 2 SW Naito Pkwy, Portland, OR", "Free.", S_STAY),
    ("2026-12-19", "Sat", "13:30", "15:00", "35th Annual Tuba Christmas Concert", SQUARE, "Free.", S_TUBA),
    ("2026-12-19", "Sat", "16:00", "23:00", "Portland SantaCon (formerly Stumptown SantaCon)", "Ankeny Alley, Portland, OR", "Wristband pickup at the Ankeny Alley street closure 2-10 PM. Wristbands get entry to participating bars 4-11 PM. From an event listing; the organizer site (portlandsantacon.com) could not be checked.", S_SANTACON),
    ("2026-12-19", "Sat", "19:30", None, "Home Alone in Concert (Oregon Symphony)", SCHNITZ, "Film with the score played live. Also Dec 19 at 2 PM and Dec 20 at 2 PM.", S_ORS_HOME),
    ("2026-12-20", "Sun", "14:00", None, "Home Alone in Concert (Oregon Symphony)", SCHNITZ, "Film with the score played live.", S_ORS_HOME),
    ("2026-12-30", "Wed", "19:30", None, "New Year's Eve with Beethoven's Ninth (Oregon Symphony)", SCHNITZ, "Also Dec 31 at 7:30 PM.", S_ORS_NINTH),
    ("2026-12-31", "Thu", "19:30", None, "New Year's Eve with Beethoven's Ninth (Oregon Symphony)", SCHNITZ, "", S_ORS_NINTH),
    ("2026-12-30", "Wed", "19:30", None, "A Magical Cirque Christmas", KELLER, "", eo("a-magical-cirque-christmas/e249545")),
    ("2026-11-25", "Wed", "19:30", None, "The Silver Belles opens (Broadway Rose)", "Broadway Rose New Stage, 12850 SW Grant Ave, Tigard, OR 97223", "Nov 25-Dec 20. Broadway Rose says the production is sold out, including every show Dec 16-20.", S_SILVER),
    ("2026-11-27", "Fri", None, None, "Rotary Tree Lighting", "Esther Short Park & Vancouver Waterfront, Vancouver, WA", NO_TIME, S_KOA),
    ("2026-11-27", "Fri", None, None, "62nd Annual Tree Lighting Festival", "Millennium Plaza Park", NO_TIME, S_KOA),
    ("2026-11-27", "Fri", None, None, "Portland European Bazaar", BAZAAR, NO_TIME, S_KOA),
    ("2026-11-28", "Sat", None, None, "Portland European Bazaar", BAZAAR, NO_TIME, S_KOA),
    ("2026-11-28", "Sat", None, None, "Cinnamon Bear Breakfast Cruise begins", "Portland Spirit, Salmon Street Springs Dock, Portland, OR", "Listed Nov 28-Dec 27. Sailing dates not listed. " + NO_TIME, S_KOA),
    ("2026-11-29", "Sun", None, None, "Winter Village at Orenco Station opens", "Jerry Willey Plaza, 943 NE Orenco Station Loop, Hillsboro, OR", "Outdoor ice rink with daily public skate sessions through Jan 10, 2027. Closed Dec 24, Dec 25 and Jan 1. Tickets from $19. " + NO_TIME, S_TRIB),
    ("2026-12-02", "Wed", None, None, "Bethany Village Tree Lighting & Holiday Market", "4720 NW Bethany Blvd, Portland, OR", NO_TIME, S_KOA),
    ("2026-12-02", "Wed", None, None, "Tomaseen Foley's A Celtic Christmas", "Patricia Reser Center for the Arts, 12625 SW Crescent St, Beaverton, OR 97005", NO_TIME, S_KOA),
    ("2026-12-03", "Thu", None, None, "Wilsonville Community Tree Lighting", "Town Center Park, Wilsonville, OR", NO_TIME, S_KOA),
    ("2026-12-03", "Thu", None, None, "Washougal Lighted Christmas Parade & Tree Lighting", "Reflection Plaza, Washougal, WA", NO_TIME, S_KOA),
    ("2026-12-05", "Sat", None, None, "Gladstone Holiday Market & Tree Lighting", "Gladstone Community Center, Gladstone, OR", NO_TIME, S_KOA),
    ("2026-12-05", "Sat", None, None, "West Linn Holiday Parade", "Historic Willamette Main Street area, West Linn, OR", NO_TIME, S_KOA),
    ("2026-12-05", "Sat", None, None, "Troutdale Windy Wonderland", "Mayor's Square City Park, Troutdale, OR", NO_TIME, S_KOA),
    ("2026-12-06", "Sun", None, None, "Troutdale Windy Wonderland", "Mayor's Square City Park, Troutdale, OR", NO_TIME, S_KOA),
    ("2026-12-05", "Sat", None, None, "Santa Sing-Along at Broadway Rose", "Broadway Rose Theatre Company", NO_TIME, S_KOA),
    ("2026-12-05", "Sat", None, None, "Candlelight Tour at Newell Pioneer Village", "Newell Pioneer Village", NO_TIME, S_KOA),
    ("2026-12-06", "Sun", None, None, "Happy Valley Tree Lighting Ceremony", "Happy Valley City Hall, Happy Valley, OR", NO_TIME, S_KOA),
    ("2026-12-10", "Thu", "19:00", None, "Handel's Messiah: Highlights (Portland Baroque Orchestra)", FIRSTCONG, "Ticket link labeled Highlights. Pre-concert talk one hour before. Also Dec 11 at 7 PM, Dec 12 and 13 at 3 PM.", S_PBO_MESSIAH),
    ("2026-12-11", "Fri", "19:00", None, "Handel's Messiah (Portland Baroque Orchestra)", FIRSTCONG, "Pre-concert talk one hour before.", S_PBO_MESSIAH),
    ("2026-12-12", "Sat", "15:00", None, "Handel's Messiah (Portland Baroque Orchestra)", FIRSTCONG, "Pre-concert talk one hour before.", S_PBO_MESSIAH),
    ("2026-12-13", "Sun", "15:00", None, "Handel's Messiah (Portland Baroque Orchestra)", FIRSTCONG, "Pre-concert talk one hour before.", S_PBO_MESSIAH),
    ("2026-12-11", "Fri", "19:30", None, "Kalani Pe'a: Hawaiian Christmas", "Patricia Reser Center for the Arts, 12625 SW Crescent St, Beaverton, OR 97005", "$47.50-$78.50.", S_RESER_KALANI),
    ("2026-12-11", "Fri", None, None, "Yuletide Tea at Newell Pioneer Village", "Newell Pioneer Village", "Also Dec 12. " + NO_TIME, S_KOA),
    ("2026-12-12", "Sat", None, None, "Angels on Wheels Toy Run", PIR, "NW Corvette Association. " + NO_TIME, S_KOA),
    ("2026-12-11", "Fri", "19:30", "21:30", "Holiday Garden: PSU Chamber Choir & Bells of the Cascades", "First United Methodist Church, 1838 SW Jefferson St, Portland, OR 97201", "$25 general; $10 off for students and seniors.", S_PSU_GARDEN),
    ("2026-12-19", "Sat", "20:00", "22:00", "Christmas Ships: Meet the Fleet", RIVERPLACE, "Meet the boats after the Lake Oswego parade. Also Dec 20, 2-4:30 PM.", S_SHIPS),
    ("2026-12-20", "Sun", "14:00", "16:30", "Christmas Ships: Meet the Fleet", RIVERPLACE, "Open house at RiverPlace before the St. Johns Bridge parade.", S_SHIPS),
    ("2026-12-26", "Sat", "19:30", None, "Portland Youth Philharmonic: 65th Annual Concert-at-Christmas", SCHNITZ, "Classical Top Ten.", S_PYP),
    ("2026-12-12", "Sat", "13:00", None, "Midwinter Revels: Bread & Roses opens", "Scottish Rite Center, 709 SW 15th Ave, Portland, OR", "Dec 12-13 and 18-20. Stay Portland lists Fri 7:30 PM, Sat 1 and 7:30 PM, Sun 1 PM. Organizer page (https://portlandrevels.org/mwr-2026-bread-roses/) could not be checked, so confirm times there.", S_STAY),
    ("2026-12-13", "Sun", "10:00", "16:00", "Doug Fir Day at World Forestry Center", "World Forestry Center, 4033 SW Canyon Rd, Portland, OR", "DIY ornaments and a wreath workshop. Free; $5 for the wreath workshop.", S_WW5),
    ("2026-12-18", "Fri", "18:00", "20:00", "12th Annual Great Figgy Pudding Caroling Competition", SQUARE, "From the Stay Portland guide; the Square's event page (https://www.thesquarepdx.org/event/12th-annual-great-figgy-pudding-caroling-competition/) could not be checked.", S_STAY),
    ("2026-12-12", "Sat", None, None, "A Nutcracker Tea opens (Northwest Dance Theatre)", "Portland Community College Performing Arts Center", "Listed Dec 12-20. Showtimes not listed. " + NO_TIME, S_KOA),
    ("2026-12-19", "Sat", "14:00", None, "Home Alone in Concert (Oregon Symphony, matinee)", SCHNITZ, "Film with the score played live.", S_ORS_HOME),
    ("2026-12-19", "Sat", "11:00", "16:00", "Portland Bazaar", BAZAAR, "Also Dec 20.", S_TRIB),
    ("2026-12-20", "Sun", "11:00", "16:00", "Portland Bazaar", BAZAAR, "Final day.", S_TRIB),
    ("2026-12-31", "Thu", "20:00", "24:30", "New Year's Eve Downtown", SQUARE, "Free. Drone shows at 9 PM and 11:50 PM, weather permitting. Ends 12:30 AM.", S_NYE),
    ("2026-12-31", "Thu", "18:00", "21:00", "Bing in the New Year", "Milwaukie Farmers Market, 10723 SE Main St, Milwaukie, OR 97222", "Free. A 7-foot lighted cherry drops at 9 PM.", S_BING),
    ("2026-12-31", "Thu", "11:00", None, "Kids' New Year's Eve with Jessa Campbell and the Saplings", RESER, "$6-$20. Children must come with an adult.", S_RESER_KIDS),
    ("2026-12-23", "Wed", "10:30", "11:20", "Storybook Nutcracker (Oregon Ballet Theatre)", KELLER, "Sensory-friendly performance, about 50 minutes.", S_STORYBOOK),
    ("2026-12-18", "Fri", "19:30", None, "Aaron Meyer: Rock the Holidays", RESER, "$45-$55. Also Dec 19 at 2 PM.", S_RESER_MEYER),
    ("2026-12-19", "Sat", "14:00", None, "Aaron Meyer: Rock the Holidays", RESER, "$45-$55.", S_RESER_MEYER),
    ("2026-12-20", "Sun", "19:00", None, "Cedric Watson: Creole Christmas", RESER, "$35-$45.", S_RESER_WATSON),
    ("2026-12-19", "Sat", "17:00", "20:00", "Joyous Kwanzaa Celebration", "Tualatin Hills Athletic Center, 15707 SW Walker Rd, Beaverton, OR 97006", "Free. Sixth annual, from the Beaverton Black People's Union.", S_KWANZAA),
    ("2026-12-19", "Sat", "15:00", None, "Voices of Winter: Peace on Earth (Northwest Vocal Arts)", ROSECITY, "Also Dec 20 at 7 PM.", S_VOICES),
    ("2026-12-20", "Sun", "19:00", None, "Voices of Winter: Peace on Earth (Northwest Vocal Arts)", ROSECITY, "", S_VOICES),
    ("2026-12-19", "Sat", "10:00", "15:00", "Santa Land at Nob Hill", NOBHILL, "Free entry. Santa photos $20. Also Dec 20.", S_NOBHILL),
    ("2026-12-20", "Sun", "10:00", "15:00", "Santa Land at Nob Hill", NOBHILL, "Free entry. Santa photos $20. Final day.", S_NOBHILL),
    ("2026-12-26", "Sat", "18:30", "20:30", "Candlelight: Christmas Classics", OLDCHURCH, "From $44. Tribute concert. Second show at 8:45 PM.", S_CANDLE),
    ("2026-12-26", "Sat", "20:45", "22:00", "Candlelight: Christmas Classics (late show)", OLDCHURCH, "From $44. Tribute concert.", S_CANDLE),
    ("2026-11-22", "Sun", None, None, "A Christmas Carol opens (Portland Playhouse)", "Portland Playhouse, 602 NE Prescott St, Portland, OR 97211", "Tuesday-Sunday through Dec 31. Tickets from $5. " + NO_TIME, S_CAROL),
    ("2026-12-18", "Fri", "19:30", "22:00", "The Four Old Broads Christmas Extravaganza (HART)", "Hillsboro Artists' Regional Theatre, 185 SE Washington St, Hillsboro, OR 97123", "$5-$25. Select dates through Dec 20; check for other showtimes.", S_HART),
    ("2026-12-18", "Fri", "18:00", "19:30", "Santa in Sandy", "Meinig Park, 17670 Meinig Ave, Sandy, OR", "Part of Sandy Winterfest, which runs through Jan 3.", S_TRIB),
    ("2026-12-19", "Sat", "16:30", "20:00", "Sandy Winterfest Holiday Market", "Meinig Park, 17670 Meinig Ave, Sandy, OR", "", S_TRIB),
    ("2026-12-18", "Fri", "17:00", "21:00", "Winter Fair and Holiday Market", "Clackamas County Fairgrounds, Canby, OR", "Tickets are for a specific night. Also Dec 19.", S_TRIB),
    ("2026-12-19", "Sat", "17:00", "21:00", "Winter Fair and Holiday Market", "Clackamas County Fairgrounds, Canby, OR", "Tickets are for a specific night. Final night.", S_TRIB),
    ("2026-12-17", "Thu", "19:30", "21:30", "Every Christmas Story Ever Told (Bag&Baggage)", VAULT, "$30.", S_BB),
    ("2026-12-18", "Fri", "19:30", "21:30", "Every Christmas Story Ever Told (Bag&Baggage)", VAULT, "$30.", S_BB),
    ("2026-12-19", "Sat", "19:30", "21:30", "Every Christmas Story Ever Told (Bag&Baggage)", VAULT, "$30.", S_BB),
    ("2026-12-20", "Sun", "14:00", "16:00", "Every Christmas Story Ever Told (Bag&Baggage)", VAULT, "$30.", S_BB),
    ("2026-12-17", "Thu", "12:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-17", "Thu", "17:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-20", "Sun", "12:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-21", "Mon", "17:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-22", "Tue", "12:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-23", "Wed", "12:00", None, "Holiday Performances at the Square", SQUARE, "Free concert. End time not listed.", S_SQ_PERF),
    ("2026-12-16", "Wed", "15:00", "19:00", "Whoville at the Watts House", "Scappoose Historic Watts House Museum, 52432 SE First St, Scappoose, OR", "Free guided tours. Wednesdays 3-7 PM and Fri-Sun 5-8 PM through Dec 29. Closed Dec 25.", S_TRIB),
    ("2026-12-16", "Wed", "19:00", None, "45th Parallel Holiday Variety Show II", "Mississippi Studios, 3939 N Mississippi Ave, Portland, OR 97227", "From the PDX Events listing; the ticket page could not be checked.", S_PDXE),
    ("2026-12-17", "Thu", "18:00", "20:00", "The Nutcracker (Classical Ballet Academy)", LINCOLN, "$20-$32. Also Dec 18 at 7:30 PM.", S_PSU_NUT17),
    ("2026-12-18", "Fri", "19:30", "21:30", "The Nutcracker (Classical Ballet Academy)", LINCOLN, "$20-$32.", S_PSU_NUT18),
    ("2026-12-18", "Fri", "17:00", "18:30", "The Children's Nutcracker (Classical Ballet Academy)", LINCOLN, "$18-$28. Also Dec 19 at 11 AM and Dec 20 at 10 AM.", S_PSU_KIDNUT),
    ("2026-12-19", "Sat", "11:00", "12:30", "The Children's Nutcracker (Classical Ballet Academy)", LINCOLN, "$18-$28.", S_PSU_KIDNUT),
    ("2026-12-20", "Sun", "10:00", "11:30", "The Children's Nutcracker (Classical Ballet Academy)", LINCOLN, "$18-$28.", S_PSU_KIDNUT),
    ("2026-12-18", "Fri", "19:00", None, "A Christmas Carol: Music by Benedict Sheehan", "Augustana Lutheran Church, 2710 NE 14th Ave, Portland, OR", "Free. From the PDX Events listing; the event page could not be checked.", S_PDXE),
    ("2026-12-18", "Fri", "19:30", None, "A Drunk Christmas Carol", ETP, "From $25. Also Dec 19.", S_TRIB),
    ("2026-12-19", "Sat", "19:30", None, "A Drunk Christmas Carol", ETP, "From $25.", S_TRIB),
    ("2026-12-18", "Fri", "22:00", None, "Red, White & Green: A Winter Cabaret (21+)", "Kickstand Comedy, 1006 SE Hawthorne Blvd, Portland, OR", "$12.", S_WW6),
    ("2026-12-18", "Fri", "22:00", None, "Repeat Behavior Holiday Edition with Kevin Aviance (21+)", "Union/Pine, 525 SE Pine St, Portland, OR", "$20. Dance party. End time not listed.", S_WW6),
    ("2026-12-19", "Sat", "14:00", "16:00", "Sandy Stocking Stroll", "Downtown Sandy, Bluff St to Ten Eyck Rd, Sandy, OR", "", S_TRIB),
    ("2026-12-19", "Sat", "17:00", None, "Sandy Jolly Trolley", "Lower lot, Meinig Park, 17670 Meinig Ave, Sandy, OR", "Rides at 5 and 6:30 PM. Registration required.", S_TRIB),
    ("2026-12-19", "Sat", "16:00", None, "Garden Tavern Makers Market and Holiday Party", "The Skybox at The Garden Tavern, 1835 N Williams Ave, Portland, OR", "Free. More than 25 local artisans and photos with Santa and the Grinch. End time not listed.", S_WW6),
    ("2026-12-19", "Sat", "18:00", "20:00", "A Very Sinatra Christmas Special", MARRIOTT, "From $35. Second show at 8:30 PM.", S_SINATRA),
    ("2026-12-19", "Sat", "20:30", "21:45", "A Very Sinatra Christmas Special (late show)", MARRIOTT, "From $35.", S_SINATRA),
    ("2026-12-20", "Sun", "12:00", None, "Solstice Social", "Wayfinder Beer, 304 SE 2nd Ave, Portland, OR", "Free, all ages. A mixer from WitchcraftCon. End time not listed.", S_WW6),
    ("2026-12-31", "Thu", "21:00", "24:00", "2000s New Year's Eve Y2K Ball (21+)", "McMenamins Crystal Ballroom, 1332 W Burnside St, Portland, OR 97209", "2010s dance party in Lola's Room. From $36.29. End time and price are from Travel Portland: https://www.travelportland.com/event/6aee1e6905b71ceaa27e5c11/", S_Y2K),
    ("2026-12-31", "Thu", "21:00", "26:00", "New Year's Eve at Eagle Portland (21+)", "Eagle Portland, 835 N Lombard St, Portland, OR 97217", "Doors at 9 PM, until 2 AM.", S_EAGLE),
    ("2026-12-31", "Thu", "20:00", None, "New Year's Eve Bash at Kennedy School", "McMenamins Kennedy School, 5736 NE 33rd Ave, Portland, OR 97211", "$30. End time not listed. From the PDX Events listing; the McMenamins page could not be checked.", S_PDXE_NYE),
    ("2026-12-31", "Thu", "10:30", None, "Noon Year's Eve Party at Kenton Library", "Kenton Library, Portland, OR", "Free. End time not listed. From the PDX Events listing; the library page could not be checked.", S_PDXE_NYE),
    ("2026-12-31", "Thu", "11:15", None, "Noon Year's Eve Party / Fiesta de Año Nuevo at Rockwood Library", "Rockwood Library, Portland, OR", "Free. End time not listed. From the PDX Events listing; the library page could not be checked.", S_PDXE_NYE),
    ("2026-12-17", "Thu", "16:00", "19:00", "Reindeer in Rockwood", "Rockwood Market Hall, 458 SE 185th Ave, Portland, OR 97233", "Free. Santa's reindeer, treats and crafts. Runs alongside the Rockwood Community Market.", S_REINDEER),
    ("2026-12-17", "Thu", "19:00", None, "Sandy Holiday Band Concert", "Sandy High School, 37400 Bell St, Sandy, OR", "Free; donations welcome. Bake sale. End time not listed.", S_ESTACADA),
    ("2026-12-17", "Thu", "17:30", "22:00", "Holidays in the Hills drive-through lights", "Washougal MX Park, Washougal, WA", "Thursday-Sunday through Dec 20, then nightly Dec 21-24, 5:30-10 PM. $20 per vehicle plus fees. Santa Dec 19, 6-9 PM. May close for unsafe weather.", S_HILLS),
    ("2026-12-17", "Thu", "14:30", None, "Laser Holiday Magic at OMSI", "Kendall Planetarium at OMSI, 1945 SE Water Ave, Portland, OR 97214", "OMSI lists shows daily in December at 2:30 and 4:30 PM. EverOut lists Tuesday-Sunday through Dec 31, so check Mondays and holidays. End time not listed.", S_OMSI),
    ("2026-12-18", "Fri", "17:00", "19:00", "Anything But Christmas Trees Party", LANSU, "Special tickets required. Also Dec 19. The tree showcase itself is open daily through Dec 30.", S_LANSU),
    ("2026-12-19", "Sat", "17:00", "19:00", "Anything But Christmas Trees Party", LANSU, "Special tickets required.", S_LANSU),
    ("2026-12-19", "Sat", "11:00", "14:00", "Meet Asian Santa at Lan Su", LANSU, "Free with garden admission. Donations encouraged.", S_LANSU),
    ("2026-12-20", "Sun", "17:00", "19:00", "Sensory Night: Anything But Christmas Trees Party", LANSU, "Special tickets required.", S_LANSU),
    ("2026-12-18", "Fri", "18:00", "20:00", "Fort Vancouver Nutcracker, sensory-friendly (Columbia Dance)", SKYVIEW, "$24-$29. Also Dec 19 and 20 at 1 and 5 PM.", S_CDNUT),
    ("2026-12-19", "Sat", "13:00", None, "Fort Vancouver Nutcracker (Columbia Dance)", SKYVIEW, "$24-$29. End time not listed.", S_CDNUT),
    ("2026-12-19", "Sat", "17:00", None, "Fort Vancouver Nutcracker (Columbia Dance)", SKYVIEW, "$24-$29. End time not listed.", S_CDNUT),
    ("2026-12-20", "Sun", "13:00", None, "Fort Vancouver Nutcracker (Columbia Dance)", SKYVIEW, "$24-$29. End time not listed.", S_CDNUT),
    ("2026-12-20", "Sun", "17:00", None, "Fort Vancouver Nutcracker (Columbia Dance)", SKYVIEW, "$24-$29. End time not listed.", S_CDNUT),
    ("2026-12-19", "Sat", "09:15", "18:20", "Santa Fly-In", "Sandy River Airport, 42313 SE Oral Hull Rd, Sandy, OR", "Santa arrives by helicopter at 9:15 AM. Family photos by reservation, $49. The listing gives both 6:20 PM and 7 PM for the end of the day.", S_ESTACADA),
    ("2026-12-19", "Sat", "12:00", "19:00", "Solstice Fest", "The Hoppy Brewer, 328 N Main Ave, Gresham, OR", "Medieval-themed party.", S_ESTACADA),
    ("2026-12-19", "Sat", "18:00", None, "Chasing Ebenezer Christmas Show", "Spinella's, 436 N Main Ave, Gresham, OR", "End time not listed.", S_ESTACADA),
    ("2026-12-20", "Sun", "14:00", "16:00", "White Christmas Sing-A-Long (1954)", "Whitsell Auditorium, Portland Art Museum, 1219 SW Park Ave, Portland, OR 97205", "Presented by PAM CUT.", S_PAM),
    ("2026-12-20", "Sun", "15:00", None, "Stumptown Soul Holiday Spectacular (early show)", ALBERTAROSE, "11th annual. Doors 2 PM. End time not listed.", S_STUMPSOUL),
    ("2026-12-20", "Sun", "19:00", None, "Stumptown Soul Holiday Spectacular (late show)", ALBERTAROSE, "11th annual. Doors 6 PM. End time not listed.", S_STUMPSOUL),
    ("2026-12-20", "Sun", "15:30", "17:30", "Sing Along Messiah", "Westminster Presbyterian Church, 1624 NE Hancock St, Portland, OR 97212", "Free, reservations required. Listed as sold out. Doors 2:30 PM.", S_SINGMESSIAH),
    ("2026-12-20", "Sun", "17:30", "18:30", "Candlelight: Christmas Carols on Strings", CASTAWAY, "From $64.26 with fees. Doors open 45 minutes before; no late entry. Second show at 7:45 PM.", S_CAROLS),
    ("2026-12-20", "Sun", "19:45", "20:45", "Candlelight: Christmas Carols on Strings (late show)", CASTAWAY, "From $64.26 with fees. Doors open 45 minutes before; no late entry.", S_CAROLS),
    ("2026-12-21", "Mon", "19:00", "22:00", "Swedish Winter Solstice Celebration (21+)", "The Showdown, 1195 SE Powell Blvd, Portland, OR 97202", "Nyckelharpa music and dance lessons 7-9 PM, singing circle 9-10 PM. $15.92. Price and age limit from the Portland Mercury: " + S_MERC_YIR, S_SOLSTICE),
    ("2026-12-23", "Wed", "19:30", None, "Ben Rice's Christmas Guitar Summit", ALBERTAROSE, "Doors 6:30 PM. End time not listed. From an event listing; the theater's page could not be checked.", S_BENRICE),
    ("2026-12-31", "Thu", "13:00", "24:00", "Native American New Year's Eve Sobriety Powwow", OCC_SCAN, "Free and open to the public. NARA NW's 39th annual. Times are from PDX Parent.", S_POWWOW),
    ("2026-12-31", "Thu", "21:00", "24:30", "New Year's Eve Party Cruise (21+)", "Portland Spirit, Salmon Springs Dock, 1010 SW Naito Pkwy, Portland, OR 97204", "Check-in begins 9:10 PM. Price not listed.", S_CRUISE),
    ("2026-12-31", "Thu", "21:00", "27:00", "Bearracuda Portland NYE (21+)", "Bossanova Ballroom, 722 E Burnside St, Portland, OR", "Listed as 9 PM-3 AM; the event description says 2:30 AM.", S_BEAR),
    ("2026-12-31", "Thu", "21:00", None, "New Year's Eve Party with Hit Machine (21+)", "Ponderosa Lounge & Grill, 10350 N Vancouver Way, Portland, OR", "Balloon drop and toast at midnight. End time not listed, so the entry's end time is a placeholder.", S_HITM),
    ("2026-12-31", "Thu", "20:00", "24:00", "Eye Candy New Year's Eve: Dueling Piano Show", "Barrel Room, 120 NW Couch St, Portland, OR 97209", "From $39.11. Dueling pianos 8 PM-midnight; champagne toast included with entry.", S_EYECANDY),
    ("2026-12-31", "Thu", "20:00", "26:00", "New Year, New Diva NYE Disco Spa at Holocene", "Holocene, 1001 SE Morrison St, Portland, OR", "8 PM-2 AM. Shows at 9:30 PM, 11:50 PM and 1 AM. Tiered ticket prices; age limit not listed. Time and address are from Discotech (https://app.discotech.me/events/38324960-new-year-new-diva-nye-disco-spa-at-holocene); the Holocene event page could not be checked. Also in Travel Portland's New Year's Eve guide (" + S_TP_NYE + ").", S_HOLOCENE),
    ("2026-12-31", "Thu", None, None, "Darcelle XV New Year's Eve: 60 Years of Glamour (21+)", "Darcelle XV Showplace, 208 NW 3rd Ave, Portland, OR 97209", "$75. The venue's calendar shows a 9 AM start, which looks like an error, so this is an all-day entry. Check the time before going.", S_DARCELLE),
    ("2026-12-25", "Fri", "12:00", None, "Portland Spirit Christmas Day Cruise", "Portland Spirit, 110 SE Caruthers St, Portland, OR", "Holiday buffet cruise. $94, all ages. Second sailing at 4 PM. End time not listed.", S_WW7),
    ("2026-12-25", "Fri", "16:00", None, "Portland Spirit Christmas Day Cruise (4 PM sailing)", "Portland Spirit, 110 SE Caruthers St, Portland, OR", "Holiday buffet cruise. $94, all ages. End time not listed.", S_WW7),
    ("2026-12-26", "Sat", "19:30", None, "Holiday Rehab: Stand-Up Comedy (21+)", "Mississippi Studios, 3939 N Mississippi Ave, Portland, OR 97227", "$26. Holiday-themed show with four comedians. End time not listed.", S_WW7),
    ("2026-12-28", "Mon", "19:30", None, "Queer Eye for the Magi", ALBERTAROSE, "$42. All ages with guardian. Queer holiday variety show with jazz and big band standards, hosted by Dru Rutledge. End time not listed.", S_WW7),
    ("2026-12-31", "Thu", "20:00", None, "Woodlark Hotel x Moxy New Year's Eve", "Woodlark Hotel, 813 SW Alder St, Portland, OR 97205", "From $39.19. Gatsby-themed DJ set in the Woodlark lobby, drag show at Moxy Portland from midnight, VIP tables at Abigail Hall. End time not listed.", S_WOODLARK),
]

SHIPS = [
    ("2026-12-03", "Thu", "19:00", "21:00", GLEASON, "Combined fleet: Gleason Boat Ramp to Vancouver Waterfront/Hayden Bay."),
    ("2026-12-04", "Fri", "19:00", "21:00", GLEASON, "Combined fleet: Gleason Boat Ramp to North Portland Harbor."),
    ("2026-12-05", "Sat", "18:00", "20:30", "Port of Camas-Washougal, WA", "Combined fleet: Camas, Washougal, Steamboat Landing Park."),
    ("2026-12-07", "Mon", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Johns Landing/Fremont Bridge. Columbia: Gleason to Washington Shores/Wintler Park."),
    ("2026-12-08", "Tue", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Milwaukie. Columbia: Gleason to I-205/Steamboat Landing/164th Ave."),
    ("2026-12-09", "Wed", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Johns Landing/Fremont Bridge. Columbia: Gleason to North Portland Harbor."),
    ("2026-12-11", "Fri", "19:00", "21:30", RIVERPLACE, "Glow Stick Night. Willamette: RiverPlace to Milwaukie/Oregon Yacht Club, until 9:30 PM. Columbia: Gleason to Vancouver Waterfront/Hayden Bay, until 9 PM."),
    ("2026-12-12", "Sat", "18:00", "20:00", "St. Helens Public Dock, St. Helens, OR", "Combined fleet: St. Helens to Columbia City/Washington shoreline."),
    ("2026-12-13", "Sun", "16:30", "21:00", "JJ Collins Memorial Park, Scappoose, OR", "Combined fleet: Scappoose/Multnomah Channel to Willamette River."),
    ("2026-12-15", "Tue", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Milwaukie. Columbia: Gleason to North Portland Harbor."),
    ("2026-12-16", "Wed", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Johns Landing/Fremont Bridge. Columbia: Gleason to Vancouver Waterfront/Hayden Bay."),
    ("2026-12-17", "Thu", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Milwaukie. Columbia: Gleason to I-205/Steamboat Landing/164th Ave, until 8 PM."),
    ("2026-12-18", "Fri", "19:00", "21:00", RIVERPLACE, "Willamette: RiverPlace to Johns Landing/Fremont Bridge. Columbia: Gleason to Lieser Point/Vancouver Waterfront. $5 parking at Gleason. The Columbia route here is from the organizer's online schedule; the organizer's downloadable schedule says Washington Shores/Wintler Park/I-5 Bridge area instead, so check before choosing a viewing spot. Downloadable schedule: " + S_SHIPS_PDF),
    ("2026-12-19", "Sat", "16:30", "20:00", RIVERPLACE, "Combined fleet: RiverPlace to Lake Oswego."),
    ("2026-12-20", "Sun", "17:00", "19:00", RIVERPLACE, "Combined fleet: RiverPlace to St. Johns Bridge/Cathedral Park."),
]
for d, w, s, e, loc, n in SHIPS:
    E.append((d, w, s, e, "Christmas Ships Parade", loc, n + " Schedule can change for weather or safety.", S_SHIPS))

E.sort(key=lambda x: (x[0], x[2] or "00:00", x[4]))


def esc(t):
    return t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")


def fold(line):
    raw = line.encode("utf-8")
    parts, limit = [], 75
    while len(raw) > limit:
        cut = limit
        while raw[cut] & 0xC0 == 0x80:
            cut -= 1
        parts.append(raw[:cut])
        raw = raw[cut:]
        limit = 74
    parts.append(raw)
    return "\r\n ".join(p.decode("utf-8") for p in parts)


L = [
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Claude//Portland Holiday Events 2026//EN",
    "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Portland Holiday Events 2026",
    "X-WR-TIMEZONE:America/Los_Angeles", "X-APPLE-CALENDAR-COLOR:#C0392B",
    "BEGIN:VTIMEZONE", "TZID:America/Los_Angeles",
    "BEGIN:DAYLIGHT", "TZOFFSETFROM:-0800", "TZOFFSETTO:-0700", "TZNAME:PDT",
    "DTSTART:20070311T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU", "END:DAYLIGHT",
    "BEGIN:STANDARD", "TZOFFSETFROM:-0700", "TZOFFSETTO:-0800", "TZNAME:PST",
    "DTSTART:20071104T020000", "RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU", "END:STANDARD",
    "END:VTIMEZONE",
]

rows, seen = [], set()
for day, wk, start, end, title, loc, notes, src in E:
    d = date.fromisoformat(day)
    assert d.strftime("%a") == wk, (day, wk, title)
    assert d >= date(2026, 11, 5), title
    uid = re.sub(r"[^a-z0-9]+", "-", f"{day} {start or 'allday'} {title}".lower()).strip("-")
    assert uid not in seen, uid
    seen.add(uid)
    desc = "\n".join(x for x in [notes, f"Source: {src}"] if x)
    L += ["BEGIN:VEVENT", f"UID:{uid}@portland-holiday-2026", f"DTSTAMP:{DTSTAMP}"]
    if start:
        s = datetime.fromisoformat(f"{day}T{start}")
        if end:  # hours past 24 mean after midnight, e.g. "24:30" is 12:30 AM the next day
            h, m = map(int, end.split(":"))
            en = datetime.fromisoformat(day) + timedelta(hours=h, minutes=m)
        else:
            en = s + timedelta(hours=2)
        assert en > s, title
        L += [f"DTSTART;TZID=America/Los_Angeles:{s:%Y%m%dT%H%M%S}",
              f"DTEND;TZID=America/Los_Angeles:{en:%Y%m%dT%H%M%S}"]
    else:
        L += [f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d + timedelta(days=1):%Y%m%d}"]
    L += [f"SUMMARY:{esc(title)}", f"LOCATION:{esc(loc)}", f"DESCRIPTION:{esc(desc)}",
          f"URL:{src}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    rows.append([day, wk, start or "not listed", title, loc, src])

L.append("END:VCALENDAR")
with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("\r\n".join(fold(x) for x in L) + "\r\n")

with open("holiday_events_check.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

print(len(E), "events;", sum(1 for e in E if not e[2]), "all-day")
