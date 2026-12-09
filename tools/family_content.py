"""
Family story content: അരുൺ, അഖില, അമ്പു (ആരുഷ്), ആദു (അമ്മയിക)
Pallippuram · Kaniyapuram (MGM School) · Vembayam / Thekkada · Trinity Technologies, Trivandrum

പേരുകൾ മാറ്റണമെങ്കിൽ ഈ ഫയലിൽ find & replace ചെയ്ത് build_lessons.py വീണ്ടും റൺ ചെയ്യുക.
"""
from build_lessons_helpers import w, c, lesson

# ------------------------------------------------------------------ characters
characters = [
    {"name": "Arun", "aliases": ["Achan"], "nameMl": "അരുൺ", "role": "Father", "roleMl": "അച്ഛൻ",
     "emoji": "👨", "pitch": 0.85, "main": True,
     "bio": "I am Arun. I am Ambu and Aadhu's father. I did my MCA. I work at Trinity Technologies in Trivandrum.",
     "bioMl": "ഞാൻ അരുൺ. അമ്പുവിന്റെയും ആദുവിന്റെയും അച്ഛനാണ്. ഞാൻ MCA പൂർത്തിയാക്കി. തിരുവനന്തപുരത്തെ ട്രിനിറ്റി ടെക്നോളജീസിൽ ജോലി ചെയ്യുന്നു."},
    {"name": "Akhila", "aliases": ["Amma"], "nameMl": "അഖില", "role": "Mother", "roleMl": "അമ്മ",
     "emoji": "👩", "pitch": 1.2, "main": True,
     "bio": "I am Akhila. I am Arun's wife and the mother of Ambu and Aadhu. I did my M.Com. My home town is Thekkada, near Vembayam.",
     "bioMl": "ഞാൻ അഖില. അരുണിന്റെ ഭാര്യയും അമ്പുവിന്റെയും ആദുവിന്റെയും അമ്മയുമാണ്. ഞാൻ M.Com പൂർത്തിയാക്കി. എന്റെ നാട് വെമ്പായത്തിനടുത്തുള്ള തേക്കടയാണ്."},
    {"name": "Arush", "aliases": ["Ambu"], "nameMl": "ആരുഷ് (അമ്പു)", "role": "Son", "roleMl": "മകൻ",
     "emoji": "👦", "pitch": 1.5, "main": True,
     "bio": "I am Arush. Everyone calls me Ambu. I am three and a half years old. I study at MGM School, Kaniyapuram.",
     "bioMl": "ഞാൻ ആരുഷ്. എല്ലാവരും എന്നെ അമ്പു എന്ന് വിളിക്കും. എനിക്ക് മൂന്നര വയസ്സായി. ഞാൻ കണിയാപുരം എംജിഎം സ്കൂളിൽ പഠിക്കുന്നു."},
    {"name": "Amayika", "aliases": ["Aadhu"], "nameMl": "അമ്മയിക (ആദു)", "role": "Daughter", "roleMl": "മകൾ",
     "emoji": "👶", "pitch": 1.65, "main": True,
     "bio": "This is Amayika. We call her Aadhu. She is one year old. She is Ambu's little sister.",
     "bioMl": "ഇത് അമ്മയിക. ഞങ്ങൾ അവളെ ആദു എന്ന് വിളിക്കും. അവൾക്ക് ഒരു വയസ്സായി. അമ്പുവിന്റെ കുഞ്ഞനിയത്തിയാണ്."},
    # supporting roles (voice pitch only)
    {"name": "Ammamma", "nameMl": "അമ്മാമ്മ", "role": "Grandmother", "roleMl": "അമ്മയുടെ അമ്മ", "emoji": "👵", "pitch": 1.05},
    {"name": "Teacher", "nameMl": "ടീച്ചർ", "role": "Teacher", "roleMl": "ടീച്ചർ", "emoji": "👩‍🏫", "pitch": 1.15},
    {"name": "Doctor", "nameMl": "ഡോക്ടർ", "role": "Doctor", "roleMl": "ഡോക്ടർ", "emoji": "🧑‍⚕️", "pitch": 0.95},
    {"name": "Student", "nameMl": "വിദ്യാർത്ഥി", "role": "Student", "roleMl": "വിദ്യാർത്ഥി", "emoji": "🧑‍🎓", "pitch": 1.1},
    {"name": "HR Manager", "nameMl": "എച്ച്ആർ മാനേജർ", "role": "HR Manager", "roleMl": "എച്ച്ആർ മാനേജർ", "emoji": "👔", "pitch": 0.95},
    {"name": "Agent", "nameMl": "കസ്റ്റമർ കെയർ", "role": "Customer care", "roleMl": "കസ്റ്റമർ കെയർ", "emoji": "🎧", "pitch": 1.15},
]

# ================================================================== LEVEL 0
meet_family = [
    w("This is Arun.", "ദിസ് ഈസ് അരുൺ", "ഇത് അരുൺ – അച്ഛൻ.", "👨", "Arun is Ambu's father.", "അരുൺ അമ്പുവിന്റെ അച്ഛനാണ്."),
    w("This is Akhila.", "ദിസ് ഈസ് അഖില", "ഇത് അഖില – അമ്മ.", "👩", "Akhila is Ambu's mother.", "അഖില അമ്പുവിന്റെ അമ്മയാണ്."),
    w("This is Arush.", "ദിസ് ഈസ് ആരുഷ്", "ഇത് ആരുഷ് – മകൻ.", "👦", "We call him Ambu.", "ഞങ്ങൾ അവനെ അമ്പു എന്ന് വിളിക്കും."),
    w("This is Amayika.", "ദിസ് ഈസ് അമ്മയിക", "ഇത് അമ്മയിക – മകൾ.", "👶", "We call her Aadhu.", "ഞങ്ങൾ അവളെ ആദു എന്ന് വിളിക്കും."),
    w("Ambu is a boy.", "അമ്പു ഈസ് എ ബോയ്", "അമ്പു ഒരു ആൺകുട്ടിയാണ്.", "👦", "Ambu is three and a half years old.", "അമ്പുവിന് മൂന്നര വയസ്സായി."),
    w("Aadhu is a baby girl.", "ആദു ഈസ് എ ബേബി ഗേൾ", "ആദു ഒരു പെൺകുഞ്ഞാണ്.", "👧", "Aadhu is one year old.", "ആദുവിന് ഒരു വയസ്സായി."),
    w("Ambu is Aadhu's big brother.", "അമ്പു ഈസ് ആദൂസ് ബിഗ് ബ്രദർ", "അമ്പു ആദുവിന്റെ ചേട്ടനാണ്.", "🧒"),
    w("Aadhu is Ambu's little sister.", "ആദു ഈസ് അമ്പൂസ് ലിറ്റിൽ സിസ്റ്റർ", "ആദു അമ്പുവിന്റെ കുഞ്ഞനിയത്തിയാണ്.", "👶"),
    w("We live in Pallippuram.", "വീ ലിവ് ഇൻ പള്ളിപ്പുറം", "ഞങ്ങൾ പള്ളിപ്പുറത്താണ് താമസിക്കുന്നത്.", "🏡"),
    w("We are a happy family.", "വീ ആർ എ ഹാപ്പി ഫാമിലി", "ഞങ്ങൾ ഒരു സന്തോഷമുള്ള കുടുംബമാണ്.", "👨‍👩‍👦‍👦"),
]

home_things = [
    w("Chair", "ചെയർ", "കസേര", "🪑", "Ambu sits on the chair.", "അമ്പു കസേരയിൽ ഇരിക്കുന്നു."),
    w("Table", "ടേബിൾ", "മേശ", "🍽️", "The food is on the table.", "ഭക്ഷണം മേശയിലുണ്ട്."),
    w("Bed", "ബെഡ്", "കട്ടിൽ", "🛏️", "Aadhu is sleeping on the bed.", "ആദു കട്ടിലിൽ ഉറങ്ങുകയാണ്."),
    w("Door", "ഡോർ", "വാതിൽ", "🚪", "Close the door, Ambu.", "വാതിൽ അടയ്ക്കൂ അമ്പൂ."),
    w("Window", "വിൻഡോ", "ജനൽ", "🪟"),
    w("Fan", "ഫാൻ", "ഫാൻ", "🌀", "Achan, please turn on the fan.", "അച്ഛാ, ഫാൻ ഇടാമോ?"),
    w("Light", "ലൈറ്റ്", "വെളിച്ചം / ലൈറ്റ്", "💡"),
    w("Cup", "കപ്പ്", "കപ്പ്", "☕", "Amma drinks tea in a cup.", "അമ്മ കപ്പിൽ ചായ കുടിക്കുന്നു."),
    w("Plate", "പ്ലേറ്റ്", "പാത്രം / പ്ലേറ്റ്", "🍽️"),
    w("Spoon", "സ്പൂൺ", "സ്പൂൺ / കരണ്ടി", "🥄", "Aadhu eats with a spoon.", "ആദു സ്പൂൺ കൊണ്ട് കഴിക്കുന്നു."),
    w("Bottle", "ബോട്ടിൽ", "കുപ്പി", "🍼", "This is Aadhu's milk bottle.", "ഇത് ആദുവിന്റെ പാൽക്കുപ്പിയാണ്."),
    w("Toy", "ടോയ്", "കളിപ്പാട്ടം", "🧸", "Ambu has many toys.", "അമ്പുവിന് ഒരുപാട് കളിപ്പാട്ടങ്ങൾ ഉണ്ട്."),
    w("Pillow", "പില്ലോ", "തലയിണ", "🛌"),
    w("Clock", "ക്ലോക്ക്", "ക്ലോക്ക്", "🕰️"),
    w("Mirror", "മിറർ", "കണ്ണാടി", "🪞"),
    w("Bag", "ബാഗ്", "ബാഗ്", "🎒", "Ambu's school bag is blue.", "അമ്പുവിന്റെ സ്കൂൾ ബാഗ് നീലയാണ്."),
]

talk_to_kids = [
    w("Good morning, Ambu!", "ഗുഡ് മോർണിംഗ് അമ്പു!", "സുപ്രഭാതം അമ്പൂ!", "🌅"),
    w("Wake up, sweetheart.", "വേക്ക് അപ്പ്, സ്വീറ്റ്ഹാർട്ട്", "എഴുന്നേൽക്ക് മോനേ / മോളേ.", "⏰"),
    w("Come to Amma.", "കം ടു അമ്മ", "അമ്മയുടെ അടുത്ത് വാ.", "🤗"),
    w("Come to Achan.", "കം ടു അച്ചൻ", "അച്ഛന്റെ അടുത്ത് വാ.", "🙌"),
    w("Let's brush your teeth.", "ലെറ്റ്സ് ബ്രഷ് യുവർ ടീത്ത്", "വാ, പല്ല് തേക്കാം.", "🪥"),
    w("Bath time!", "ബാത്ത് ടൈം!", "കുളിക്കാൻ സമയമായി!", "🛁"),
    w("Drink your milk.", "ഡ്രിങ്ക് യുവർ മിൽക്ക്", "പാൽ കുടിക്ക്.", "🥛"),
    w("Open your mouth. Aaa!", "ഓപ്പൺ യുവർ മൗത്ത്. ആ!", "വായ തുറക്ക്. ആ!", "😮"),
    w("Sit down, please.", "സിറ്റ് ഡൗൺ, പ്ലീസ്", "ഇവിടെ ഇരിക്ക്.", "🪑"),
    w("Don't touch that. It's hot!", "ഡോണ്ട് ടച്ച് ദാറ്റ്. ഇറ്റ്സ് ഹോട്ട്!", "അത് തൊടരുത്. ചൂടാണ്!", "🔥"),
    w("Be careful!", "ബി കെയർഫുൾ!", "സൂക്ഷിച്ച്!", "⚠️"),
    w("Well done! Good boy!", "വെൽ ഡൺ! ഗുഡ് ബോയ്!", "മിടുക്കൻ!", "👏"),
    w("Good girl, Aadhu!", "ഗുഡ് ഗേൾ, ആദു!", "മിടുക്കി ആദു!", "🌟"),
    w("Say thank you.", "സേ താങ്ക് യൂ", "താങ്ക് യൂ എന്ന് പറ.", "🙏"),
    w("Give the ball to Aadhu.", "ഗിവ് ദ ബോൾ ടു ആദു", "പന്ത് ആദുവിന് കൊടുക്ക്.", "⚽"),
    w("Let's share.", "ലെറ്റ്സ് ഷെയർ", "നമുക്ക് പങ്കിടാം.", "🤝"),
    w("Put your toys in the box.", "പുട്ട് യുവർ ടോയ്സ് ഇൻ ദ ബോക്സ്", "കളിപ്പാട്ടങ്ങൾ പെട്ടിയിൽ വെക്ക്.", "📦"),
    w("Time to sleep.", "ടൈം ടു സ്ലീപ്പ്", "ഉറങ്ങാൻ സമയമായി.", "😴"),
    w("I love you, Ambu.", "ഐ ലവ് യൂ, അമ്പു", "അമ്പൂ, അമ്മയ്ക്ക് നിന്നെ ഒരുപാട് ഇഷ്ടമാണ്.", "❤️"),
]

feelings = [
    w("Happy", "ഹാപ്പി", "സന്തോഷം", "😀", "Ambu is happy today.", "അമ്പു ഇന്ന് സന്തോഷത്തിലാണ്."),
    w("Sad", "സാഡ്", "സങ്കടം", "😢", "Aadhu is sad. She is crying.", "ആദുവിന് സങ്കടമാണ്. അവൾ കരയുന്നു."),
    w("Angry", "ആംഗ്രി", "ദേഷ്യം", "😠", "Don't be angry, Ambu.", "ദേഷ്യപ്പെടല്ലേ അമ്പൂ."),
    w("Hungry", "ഹംഗ്രി", "വിശപ്പ്", "🍽️", "Ambu is hungry.", "അമ്പുവിന് വിശക്കുന്നു."),
    w("Sleepy", "സ്ലീപ്പി", "ഉറക്കം വരുന്നു", "😴", "Aadhu is sleepy.", "ആദുവിന് ഉറക്കം വരുന്നു."),
    w("Scared", "സ്കെയേർഡ്", "പേടി", "😨", "Ambu is scared of the dog.", "അമ്പുവിന് നായയെ പേടിയാണ്."),
    w("Tired", "ടയേർഡ്", "ക്ഷീണം", "😩", "Achan is tired after work.", "ജോലി കഴിഞ്ഞ് അച്ഛന് ക്ഷീണമാണ്."),
    w("Sick", "സിക്ക്", "സുഖമില്ല", "🤒", "Aadhu is sick today.", "ആദുവിന് ഇന്ന് സുഖമില്ല."),
    w("Excited", "എക്സൈറ്റഡ്", "ആവേശം", "🤩", "Ambu is excited about the trip.", "യാത്രയെ കുറിച്ച് അമ്പുവിന് വലിയ ആവേശമാണ്."),
    w("Shy", "ഷൈ", "നാണം", "🙈", "Aadhu is shy with new people.", "പുതിയ ആളുകളെ കാണുമ്പോൾ ആദുവിന് നാണമാണ്."),
]

L0_FAMILY = [
    lesson("f0_meet_family", "Meet Our Family", "നമ്മുടെ കുടുംബം", "cards", "🏡", meet_family,
           intro="ഈ ആപ്പിലെ കൂട്ടുകാർ: അച്ഛൻ അരുൺ, അമ്മ അഖില, മകൻ ആരുഷ് (അമ്പു), മകൾ അമ്മയിക (ആദു). ഇവരുടെ ദിവസങ്ങളിലൂടെ നമുക്ക് ഇംഗ്ലീഷ് പഠിക്കാം.",
           tips=["അമ്പുവിനോടൊപ്പം അച്ഛനും അമ്മയും കൂടി ഉറക്കെ പറഞ്ഞു പഠിക്കൂ.", "പേര് മാത്രം മാറ്റി സ്വന്തം വീട്ടുകാരെ കുറിച്ചും പറഞ്ഞു നോക്കാം."]),
    lesson("f0_home_things", "Things at Home", "വീട്ടിലെ സാധനങ്ങൾ", "cards", "🏠", home_things,
           intro="വീട്ടിൽ ദിവസവും കാണുന്ന സാധനങ്ങളുടെ പേരുകൾ. സാധനം തൊട്ടുകാണിച്ച് കുട്ടിയോട് ഇംഗ്ലീഷ് പേര് ചോദിക്കൂ – 'What is this, Ambu?'"),
    lesson("f0_talk_to_kids", "Talking to Little Ones", "കുഞ്ഞുങ്ങളോട് ഇംഗ്ലീഷിൽ", "cards", "👶", talk_to_kids,
           intro="അച്ഛനും അമ്മയ്ക്കും അമ്പുവിനോടും ആദുവിനോടും ദിവസവും പറയാവുന്ന ചെറിയ വാക്യങ്ങൾ. കുട്ടികൾ ആദ്യം കേട്ടാണ് പഠിക്കുന്നത് – വീട്ടിൽ ദിവസവും ഇവ ഉപയോഗിക്കൂ.",
           tips=["ഒരു ദിവസം 3–4 വാക്യങ്ങൾ മാത്രം തിരഞ്ഞെടുത്ത് ദിവസം മുഴുവൻ ഉപയോഗിക്കുക.", "കുട്ടി മലയാളത്തിൽ മറുപടി പറഞ്ഞാലും കുഴപ്പമില്ല – അതേ കാര്യം ഇംഗ്ലീഷിൽ ആവർത്തിച്ചുകൊടുക്കുക."]),
    lesson("f0_feelings", "Feelings", "വികാരങ്ങൾ", "cards", "😀", feelings),
]

# ================================================================== LEVEL 1
family_story = [
    w("My name is Arun.", "മൈ നെയിം ഈസ് അരുൺ", "എന്റെ പേര് അരുൺ.", "👨"),
    w("I live in Pallippuram with my family.", "ഐ ലിവ് ഇൻ പള്ളിപ്പുറം വിത്ത് മൈ ഫാമിലി", "ഞാൻ കുടുംബത്തോടൊപ്പം പള്ളിപ്പുറത്ത് താമസിക്കുന്നു.", "🏡"),
    w("I work at Trinity Technologies in Trivandrum.", "ഐ വർക്ക് ആറ്റ് ട്രിനിറ്റി ടെക്നോളജീസ് ഇൻ ട്രിവാൻഡ്രം", "ഞാൻ തിരുവനന്തപുരത്തെ ട്രിനിറ്റി ടെക്നോളജീസിൽ ജോലി ചെയ്യുന്നു.", "💻"),
    w("I did my MCA.", "ഐ ഡിഡ് മൈ എം.സി.എ", "ഞാൻ MCA പൂർത്തിയാക്കി.", "🎓"),
    w("My wife's name is Akhila.", "മൈ വൈഫ്സ് നെയിം ഈസ് അഖില", "എന്റെ ഭാര്യയുടെ പേര് അഖില.", "👩"),
    w("Akhila did her M.Com.", "അഖില ഡിഡ് ഹെർ എം.കോം", "അഖില M.Com പൂർത്തിയാക്കി.", "📊"),
    w("Akhila's home is in Thekkada, near Vembayam.", "അഖിലാസ് ഹോം ഈസ് ഇൻ തേക്കട, നിയർ വെമ്പായം", "അഖിലയുടെ വീട് വെമ്പായത്തിനടുത്ത് തേക്കടയിലാണ്.", "🏠"),
    w("We have two children.", "വീ ഹാവ് ടു ചിൽഡ്രൻ", "ഞങ്ങൾക്ക് രണ്ട് മക്കളുണ്ട്.", "👦"),
    w("Our son is Arush. We call him Ambu.", "", "ഞങ്ങളുടെ മകന്റെ പേര് ആരുഷ്. ഞങ്ങൾ അവനെ അമ്പു എന്ന് വിളിക്കും.", "👦"),
    w("Our daughter is Amayika. We call her Aadhu.", "", "ഞങ്ങളുടെ മകളുടെ പേര് അമ്മയിക. ഞങ്ങൾ അവളെ ആദു എന്ന് വിളിക്കും.", "👶"),
    w("Ambu studies at MGM School, Kaniyapuram.", "", "അമ്പു കണിയാപുരം എംജിഎം സ്കൂളിൽ പഠിക്കുന്നു.", "🏫"),
    w("Aadhu is too small for school.", "", "ആദു സ്കൂളിൽ പോകാൻ മാത്രം വലുതായിട്ടില്ല.", "🍼"),
    w("She stays at home with Amma.", "", "അവൾ അമ്മയോടൊപ്പം വീട്ടിലാണ്.", "🏡"),
]

ambu_day = [
    w("Ambu wakes up at seven.", "", "അമ്പു ഏഴു മണിക്ക് എഴുന്നേൽക്കും.", "⏰"),
    w("He brushes his teeth.", "", "അവൻ പല്ല് തേക്കും.", "🪥"),
    w("Amma gives him a bath.", "", "അമ്മ അവനെ കുളിപ്പിക്കും.", "🛁"),
    w("He wears his school uniform.", "", "അവൻ സ്കൂൾ യൂണിഫോം ഇടും.", "👕"),
    w("He eats idli for breakfast.", "", "പ്രാതലിന് അവൻ ഇഡ്ഡലി കഴിക്കും.", "🍚"),
    w("The school van comes at eight.", "", "എട്ടു മണിക്ക് സ്കൂൾ വാൻ വരും.", "🚐"),
    w("He plays with his friends at school.", "", "സ്കൂളിൽ അവൻ കൂട്ടുകാരുമായി കളിക്കും.", "🧒"),
    w("The van brings him home in the afternoon.", "", "ഉച്ചകഴിഞ്ഞ് വാൻ അവനെ വീട്ടിൽ കൊണ്ടുവരും.", "🏡"),
    w("In the evening, he plays with Aadhu.", "", "വൈകുന്നേരം അവൻ ആദുവിന്റെ കൂടെ കളിക്കും.", "🧸"),
    w("He watches cartoons for a short time.", "", "കുറച്ചു നേരം അവൻ കാർട്ടൂൺ കാണും.", "📺"),
    w("Achan comes home at seven.", "", "അച്ഛൻ ഏഴു മണിക്ക് വീട്ടിലെത്തും.", "👨"),
    w("The family has dinner together.", "", "കുടുംബം ഒരുമിച്ച് അത്താഴം കഴിക്കും.", "🍛"),
    w("Amma tells him a story, and he sleeps.", "", "അമ്മ ഒരു കഥ പറഞ്ഞുകൊടുക്കും, അവൻ ഉറങ്ങും.", "🌙"),
]

conv_good_morning = [
    c("Akhila", "Good morning, Ambu! Wake up.", "സുപ്രഭാതം അമ്പൂ! എഴുന്നേൽക്ക്."),
    c("Ambu", "Good morning, Amma. I am sleepy.", "ഗുഡ് മോർണിംഗ് അമ്മേ. എനിക്ക് ഉറക്കം വരുന്നു."),
    c("Akhila", "It's time for school. Come, let's brush.", "സ്കൂളിൽ പോകാൻ സമയമായി. വാ, പല്ല് തേക്കാം."),
    c("Ambu", "Where is my toothbrush?", "എന്റെ ടൂത്ത്ബ്രഷ് എവിടെ?"),
    c("Akhila", "It is in the bathroom.", "അത് ബാത്ത്റൂമിലുണ്ട്."),
    c("Ambu", "Amma, Aadhu is crying.", "അമ്മേ, ആദു കരയുന്നു."),
    c("Akhila", "She is hungry. I will give her milk.", "അവൾക്ക് വിശക്കുന്നുണ്ട്. ഞാൻ അവൾക്ക് പാൽ കൊടുക്കാം."),
    c("Ambu", "Can I have milk too?", "എനിക്കും പാൽ തരുമോ?"),
    c("Akhila", "Yes, of course!", "തീർച്ചയായും!"),
    c("Ambu", "Thank you, Amma.", "താങ്ക് യൂ അമ്മേ."),
]

L1_FAMILY = [
    lesson("f1_family_story", "Our Family Story", "ഞങ്ങളുടെ കുടുംബ കഥ", "cards", "📖", family_story,
           intro="അരുൺ സ്വന്തം കുടുംബത്തെ ഇംഗ്ലീഷിൽ പരിചയപ്പെടുത്തുന്നു. ഇതേ രീതിയിൽ നിങ്ങളും നിങ്ങളെ കുറിച്ച് പറഞ്ഞു പഠിക്കൂ – ഇന്റർവ്യൂവിനും പുതിയ ആളുകളെ കാണുമ്പോഴും ഉപകാരപ്പെടും."),
    lesson("f1_ambu_day", "Ambu's Day", "അമ്പുവിന്റെ ഒരു ദിവസം", "cards", "⏰", ambu_day,
           intro="ദിവസവും ചെയ്യുന്ന കാര്യങ്ങൾ പറയാൻ Simple Present ഉപയോഗിക്കുന്നു. He / She ആണെങ്കിൽ verb-ന്റെ അവസാനം s / es ചേരും: he wakes, he brushes, he plays.",
           tips=["I wake up → He wakes up", "I brush → He brushes", "I watch → He watches"]),
    lesson("f1_conv_good_morning", "Good Morning, Ambu!", "സുപ്രഭാതം അമ്പൂ!", "conversation", "🌅", conv_good_morning,
           intro="രാവിലെ അമ്മ അഖിലയും അമ്പുവും തമ്മിലുള്ള ചെറിയ സംസാരം. അമ്മയും അമ്പുവും ഓരോരുത്തരുടെ വരി എടുത്ത് റോൾ പ്ലേ ചെയ്യൂ."),
]

# ================================================================== LEVEL 2
where_is = [
    w("Aadhu's doll is on the bed.", "", "ആദുവിന്റെ പാവ കട്ടിലിന്റെ മുകളിലാണ്.", "🧸"),
    w("Ambu's ball is under the table.", "", "അമ്പുവിന്റെ പന്ത് മേശയുടെ അടിയിലാണ്.", "⚽"),
    w("The school bag is behind the door.", "", "സ്കൂൾ ബാഗ് വാതിലിന്റെ പുറകിലാണ്.", "🎒"),
    w("Achan's phone is in his pocket.", "", "അച്ഛന്റെ ഫോൺ പോക്കറ്റിലാണ്.", "📱"),
    w("Aadhu is sitting between Amma and Ambu.", "", "ആദു അമ്മയുടെയും അമ്പുവിന്റെയും ഇടയിൽ ഇരിക്കുന്നു.", "👨‍👩‍👧"),
    w("The clock is above the TV.", "", "ക്ലോക്ക് ടിവിയുടെ മുകളിലാണ്.", "🕰️"),
    w("The school van stops in front of our house.", "", "സ്കൂൾ വാൻ ഞങ്ങളുടെ വീടിന്റെ മുന്നിൽ നിർത്തും.", "🚐"),
    w("Ambu's school is in Kaniyapuram.", "", "അമ്പുവിന്റെ സ്കൂൾ കണിയാപുരത്താണ്.", "🏫"),
    w("Pallippuram is near Kaniyapuram.", "", "പള്ളിപ്പുറം കണിയാപുരത്തിന്റെ അടുത്താണ്.", "📍"),
    w("Achan goes to office at nine.", "", "അച്ഛൻ ഒൻപത് മണിക്ക് ഓഫീസിൽ പോകും.", "🕘"),
    w("We go to Vembayam on Sundays.", "", "ഞായറാഴ്ചകളിൽ ഞങ്ങൾ വെമ്പായത്തേക്ക് പോകും.", "📅"),
    w("Ambu comes back from school in the afternoon.", "", "ഉച്ചകഴിഞ്ഞ് അമ്പു സ്കൂളിൽ നിന്ന് തിരിച്ചുവരും.", "🏡"),
]

conv_school_gate = [
    c("Teacher", "Good morning! Is this Arush?", "ഗുഡ് മോർണിംഗ്! ഇത് ആരുഷ് ആണോ?"),
    c("Akhila", "Yes, Miss. This is Arush. We call him Ambu.", "അതെ മിസ്സ്. ഇത് ആരുഷ്. ഞങ്ങൾ അവനെ അമ്പു എന്ന് വിളിക്കും."),
    c("Teacher", "Hello, Ambu! How are you today?", "ഹലോ അമ്പൂ! ഇന്ന് സുഖമാണോ?"),
    c("Ambu", "I am fine, Miss.", "സുഖമാണ് മിസ്സ്."),
    c("Teacher", "Did he have his breakfast?", "അവൻ പ്രാതൽ കഴിച്ചോ?"),
    c("Akhila", "Yes, he ate two idlis. His snack is in the bag.", "കഴിച്ചു, രണ്ട് ഇഡ്ഡലി. സ്നാക്സ് ബാഗിലുണ്ട്."),
    c("Teacher", "Good. Please send a water bottle every day.", "നല്ലത്. ദിവസവും ഒരു വാട്ടർ ബോട്ടിൽ കൊടുത്തയക്കണേ."),
    c("Akhila", "Sure, Miss. What time does school end?", "തീർച്ചയായും മിസ്സ്. സ്കൂൾ എത്ര മണിക്ക് കഴിയും?"),
    c("Teacher", "At half past twelve.", "പന്ത്രണ്ടര മണിക്ക്."),
    c("Akhila", "Okay. Bye, Ambu! Be a good boy.", "ശരി. ബൈ അമ്പൂ! നല്ല കുട്ടിയായിരിക്കണം."),
    c("Ambu", "Bye, Amma!", "ബൈ അമ്മേ!"),
]

conv_office_call = [
    c("Arun", "Hello Akhila, I reached the office.", "ഹലോ അഖില, ഞാൻ ഓഫീസിൽ എത്തി."),
    c("Akhila", "Good. Was there traffic on the way?", "നന്നായി. വഴിയിൽ ട്രാഫിക് ഉണ്ടായിരുന്നോ?"),
    c("Arun", "Yes, a little near Kazhakkoottam. Did Ambu go to school?", "ഉണ്ടായിരുന്നു, കഴക്കൂട്ടത്തിനടുത്ത് കുറച്ച്. അമ്പു സ്കൂളിൽ പോയോ?"),
    c("Akhila", "Yes, he went in the school van.", "പോയി, സ്കൂൾ വാനിൽ."),
    c("Arun", "How is Aadhu?", "ആദു എങ്ങനെയുണ്ട്?"),
    c("Akhila", "She is playing with her toys.", "അവൾ കളിപ്പാട്ടങ്ങൾ വെച്ച് കളിക്കുന്നു."),
    c("Arun", "I have classes till five. I will be home by seven.", "എനിക്ക് അഞ്ചു മണി വരെ ക്ലാസ്സുണ്ട്. ഏഴു മണിയോടെ വീട്ടിലെത്തും."),
    c("Akhila", "Can you buy some milk and bread on the way?", "വരുന്ന വഴി കുറച്ച് പാലും ബ്രെഡും വാങ്ങാമോ?"),
    c("Arun", "Sure. Anything else?", "തീർച്ചയായും. വേറെ എന്തെങ്കിലും?"),
    c("Akhila", "Diapers for Aadhu, please.", "ആദുവിന് ഡയപ്പർ കൂടി വേണം."),
    c("Arun", "Okay. See you in the evening.", "ശരി. വൈകുന്നേരം കാണാം."),
]

conv_vembayam = [
    c("Ammamma", "Come in, come in! How was the journey?", "കയറി വാ! യാത്ര എങ്ങനെയുണ്ടായിരുന്നു?"),
    c("Akhila", "It was fine, Amma. It's not far from Pallippuram.", "നന്നായിരുന്നു അമ്മേ. പള്ളിപ്പുറത്ത് നിന്ന് അധികം ദൂരമില്ലല്ലോ."),
    c("Ammamma", "Ambu, come to Ammamma! You have grown so tall!", "അമ്പൂ, അമ്മാമ്മയുടെ അടുത്ത് വാ! നീ നല്ല വലുതായല്ലോ!"),
    c("Ambu", "Ammamma, I go to school now!", "അമ്മാമ്മേ, ഞാൻ ഇപ്പോൾ സ്കൂളിൽ പോകുന്നുണ്ട്!"),
    c("Ammamma", "Very good! Which school?", "മിടുക്കൻ! ഏത് സ്കൂളിൽ?"),
    c("Ambu", "MGM School, Kaniyapuram.", "കണിയാപുരം എംജിഎം സ്കൂൾ."),
    c("Ammamma", "And where is my little Aadhu?", "എന്റെ കുഞ്ഞു ആദു എവിടെ?"),
    c("Arun", "She is sleeping on my shoulder.", "അവൾ എന്റെ തോളിൽ കിടന്ന് ഉറങ്ങുകയാണ്."),
    c("Ammamma", "Lunch is ready. I made fish curry and payasam.", "ഊണ് റെഡിയാണ്. മീൻകറിയും പായസവും ഉണ്ടാക്കിയിട്ടുണ്ട്."),
    c("Ambu", "Yay! I love payasam!", "ഹായ്! എനിക്ക് പായസം ഒരുപാട് ഇഷ്ടമാണ്!"),
    c("Akhila", "First, wash your hands, Ambu.", "ആദ്യം കൈ കഴുകൂ അമ്പൂ."),
]

conv_evening = [
    c("Akhila", "Ambu, put your toys back in the box.", "അമ്പൂ, കളിപ്പാട്ടങ്ങൾ തിരികെ പെട്ടിയിൽ വെക്ക്."),
    c("Ambu", "Five more minutes, Amma, please!", "അഞ്ചു മിനിറ്റ് കൂടി അമ്മേ, പ്ലീസ്!"),
    c("Akhila", "Okay, five minutes. Then homework.", "ശരി, അഞ്ചു മിനിറ്റ്. പിന്നെ ഹോംവർക്ക്."),
    c("Arun", "I'm home!", "ഞാൻ എത്തി!"),
    c("Ambu", "Achan! Achan is here!", "അച്ഛാ! അച്ഛൻ വന്നു!"),
    c("Arun", "Hello, Ambu! What did you learn at school today?", "ഹലോ അമ്പൂ! ഇന്ന് സ്കൂളിൽ എന്ത് പഠിച്ചു?"),
    c("Ambu", "A for Apple and B for Ball!", "A for Apple, B for Ball!"),
    c("Arun", "Wow! What is C for?", "കൊള്ളാം! C for എന്താ?"),
    c("Ambu", "C for Cat!", "C for Cat!"),
    c("Arun", "Very good! Where is Aadhu?", "മിടുക്കൻ! ആദു എവിടെ?"),
    c("Akhila", "She is in the kitchen with me. Dinner is ready. Everyone, wash your hands.", "അവൾ എന്റെ കൂടെ അടുക്കളയിലുണ്ട്. അത്താഴം റെഡി. എല്ലാവരും കൈ കഴുകി വാ."),
]

conv_bedtime = [
    c("Ambu", "Achan, tell me a story.", "അച്ഛാ, ഒരു കഥ പറഞ്ഞുതാ."),
    c("Arun", "Okay. Once upon a time, there was a little elephant.", "ശരി. പണ്ട് പണ്ട് ഒരു കുട്ടിയാന ഉണ്ടായിരുന്നു."),
    c("Ambu", "What was his name?", "അവന്റെ പേര് എന്തായിരുന്നു?"),
    c("Arun", "His name was Kuttan. He lived in a big forest.", "അവന്റെ പേര് കുട്ടൻ. അവൻ ഒരു വലിയ കാട്ടിലാണ് താമസിച്ചിരുന്നത്."),
    c("Ambu", "Did he have a sister?", "അവന് ഒരു അനിയത്തി ഉണ്ടായിരുന്നോ?"),
    c("Arun", "Yes! A little sister, just like Aadhu.", "ഉണ്ട്! ആദുവിനെ പോലെ ഒരു കുഞ്ഞനിയത്തി."),
    c("Ambu", "I am sleepy now.", "എനിക്ക് ഇപ്പോൾ ഉറക്കം വരുന്നു."),
    c("Arun", "Close your eyes. Good night, Ambu.", "കണ്ണടച്ചോ. ഗുഡ് നൈറ്റ് അമ്പൂ."),
    c("Ambu", "Good night, Achan. I love you.", "ഗുഡ് നൈറ്റ് അച്ഛാ. ഐ ലവ് യൂ."),
    c("Arun", "I love you too. Sweet dreams!", "അച്ഛനും നിന്നെ ഒരുപാട് ഇഷ്ടമാണ്. നല്ല സ്വപ്നങ്ങൾ കാണ്!"),
]

L2_FAMILY = [
    lesson("f2_where_is", "Where Is Aadhu's Doll?", "എവിടെയാണ്? – വീട്ടിലെ Prepositions", "grammar", "🔎", where_is,
           intro="Prepositions (in, on, under, behind, between, at...) നമ്മുടെ വീട്ടിലെയും നാട്ടിലെയും കാര്യങ്ങൾ വെച്ച് പരിശീലിക്കാം. സാധനങ്ങൾ ഒളിപ്പിച്ചുവെച്ച് 'Where is the ball?' എന്ന് അമ്പുവിനോട് ചോദിച്ചു കളിക്കൂ!",
           tips=["സ്ഥലം: in the box, on the bed, under the table", "സമയം: at nine, on Sundays, in the afternoon", "സ്ഥലപ്പേര്: in Kaniyapuram, near Pallippuram"]),
    lesson("f2_conv_school_gate", "At MGM School Gate", "സ്കൂൾ ഗേറ്റിൽ", "conversation", "🏫", conv_school_gate,
           intro="അഖില അമ്പുവിനെ കണിയാപുരം എംജിഎം സ്കൂളിൽ ആക്കുമ്പോൾ ടീച്ചറോട് സംസാരിക്കുന്നു."),
    lesson("f2_conv_office_call", "Achan Calls from Office", "ഓഫീസിൽ നിന്ന് അച്ഛന്റെ ഫോൺ", "conversation", "📞", conv_office_call,
           intro="അരുൺ ട്രിനിറ്റിയിൽ എത്തിയ ശേഷം അഖിലയെ വിളിക്കുന്നു. വീട്ടുകാര്യങ്ങളും വാങ്ങേണ്ട സാധനങ്ങളും."),
    lesson("f2_conv_vembayam", "Sunday at Vembayam", "ഞായറാഴ്ച വെമ്പായത്ത്", "conversation", "🏡", conv_vembayam,
           intro="കുടുംബം തേക്കടയിലെ (വെമ്പായം) അഖിലയുടെ വീട്ടിൽ അമ്മാമ്മയെ കാണാൻ പോകുന്നു."),
    lesson("f2_conv_evening", "Evening at Home", "വൈകുന്നേരം വീട്ടിൽ", "conversation", "🍽️", conv_evening,
           intro="കളി, ഹോംവർക്ക്, അച്ഛൻ ഓഫീസിൽ നിന്ന് വരുന്നത്, അത്താഴം."),
    lesson("f2_conv_bedtime", "Bedtime Story", "ഉറക്കസമയത്തെ കഥ", "conversation", "🌙", conv_bedtime,
           intro="അച്ഛൻ അമ്പുവിന് ഒരു കുട്ടിയാനയുടെ കഥ പറഞ്ഞുകൊടുക്കുന്നു."),
]

# ================================================================== LEVEL 3
last_sunday = [
    w("Last Sunday, we went to Vembayam.", "", "കഴിഞ്ഞ ഞായറാഴ്ച ഞങ്ങൾ വെമ്പായത്ത് പോയി.", "🚗"),
    w("Ammamma made payasam for us.", "", "അമ്മാമ്മ ഞങ്ങൾക്ക് പായസം ഉണ്ടാക്കി.", "🍮"),
    w("Ambu played in the garden.", "", "അമ്പു തോട്ടത്തിൽ കളിച്ചു.", "🌳"),
    w("Aadhu slept in the afternoon.", "", "ആദു ഉച്ചയ്ക്ക് ഉറങ്ങി.", "😴"),
    w("Arun and Akhila talked with the family.", "", "അരുണും അഖിലയും വീട്ടുകാരുമായി സംസാരിച്ചു.", "💬"),
    w("We came back home at night.", "", "രാത്രി ഞങ്ങൾ വീട്ടിൽ തിരിച്ചെത്തി.", "🌙"),
    w("Ambu was very happy.", "", "അമ്പുവിന് വലിയ സന്തോഷമായിരുന്നു.", "😀"),
    w("Did Aadhu cry on the way?", "", "വഴിയിൽ ആദു കരഞ്ഞോ?", "❓"),
    w("No, she didn't. She slept all the way.", "", "ഇല്ല, കരഞ്ഞില്ല. വഴി മുഴുവൻ അവൾ ഉറങ്ങി.", "👶"),
    w("What did Ambu eat? He ate payasam!", "", "അമ്പു എന്ത് കഴിച്ചു? അവൻ പായസം കഴിച്ചു!", "🥣"),
]

birthday_plan = [
    w("Ambu will turn four soon.", "", "അമ്പുവിന് ഉടൻ നാല് വയസ്സാകും.", "🎂"),
    w("We are going to have a party at home.", "", "ഞങ്ങൾ വീട്ടിൽ ഒരു പാർട്ടി നടത്താൻ പോകുന്നു.", "🎉"),
    w("Akhila is going to bake a cake.", "", "അഖില ഒരു കേക്ക് ഉണ്ടാക്കാൻ പോകുന്നു.", "🍰"),
    w("Arun will invite his friends from Trinity.", "", "അരുൺ ട്രിനിറ്റിയിലെ കൂട്ടുകാരെ ക്ഷണിക്കും.", "✉️"),
    w("Ammamma will come from Vembayam.", "", "അമ്മാമ്മ വെമ്പായത്ത് നിന്ന് വരും.", "👵"),
    w("Ambu's friends from MGM School will come too.", "", "എംജിഎം സ്കൂളിലെ അമ്പുവിന്റെ കൂട്ടുകാരും വരും.", "🧒"),
    w("Aadhu will wear a pink frock.", "", "ആദു ഒരു പിങ്ക് ഉടുപ്പ് ഇടും.", "👗"),
    w("We will decorate the house with balloons.", "", "ഞങ്ങൾ ബലൂണുകൾ കൊണ്ട് വീട് അലങ്കരിക്കും.", "🎈"),
    w("Will it rain on that day?", "", "അന്ന് മഴ പെയ്യുമോ?", "🌦️"),
    w("It is going to be a lot of fun!", "", "നല്ല രസമായിരിക്കും!", "🥳"),
]

conv_vaccination = [
    c("Doctor", "Good morning. Who is this little girl?", "ഗുഡ് മോർണിംഗ്. ഈ കുഞ്ഞ് ആരാണ്?"),
    c("Akhila", "This is Amayika, doctor. She is one year old. She is here for her vaccination.", "ഇത് അമ്മയിക, ഡോക്ടർ. അവൾക്ക് ഒരു വയസ്സായി. കുത്തിവെപ്പിന് വന്നതാണ്."),
    c("Doctor", "Let me check her weight and height first.", "ആദ്യം ഭാരവും ഉയരവും നോക്കട്ടെ."),
    c("Doctor", "She is growing well. Is she eating properly?", "അവൾ നന്നായി വളരുന്നുണ്ട്. നന്നായി ഭക്ഷണം കഴിക്കുന്നുണ്ടോ?"),
    c("Akhila", "Yes, she eats rice and banana. But she doesn't like vegetables.", "ഉണ്ട്, ചോറും പഴവും കഴിക്കും. പക്ഷേ പച്ചക്കറി ഇഷ്ടമല്ല."),
    c("Doctor", "Mash the vegetables and give them slowly. She will get used to them.", "പച്ചക്കറി ഉടച്ച് കുറേശ്ശെ കൊടുക്കൂ. പതുക്കെ ശീലമാകും."),
    c("Akhila", "Will the injection hurt her?", "കുത്തിവെപ്പ് അവൾക്ക് വേദനിക്കുമോ?"),
    c("Doctor", "Only a little. She may have a mild fever tonight.", "കുറച്ച് മാത്രം. ഇന്ന് രാത്രി ചെറിയ പനി വന്നേക്കാം."),
    c("Akhila", "What should I do if she gets a fever?", "പനി വന്നാൽ ഞാൻ എന്ത് ചെയ്യണം?"),
    c("Doctor", "Give the medicine as written on the prescription. Call me if the fever continues.", "കുറിപ്പടിയിൽ എഴുതിയതുപോലെ മരുന്ന് കൊടുക്കൂ. പനി മാറിയില്ലെങ്കിൽ എന്നെ വിളിക്കൂ."),
    c("Akhila", "When is the next vaccination?", "അടുത്ത കുത്തിവെപ്പ് എപ്പോഴാണ്?"),
    c("Doctor", "I have written the date on her vaccination card.", "തീയതി അവളുടെ വാക്സിനേഷൻ കാർഡിൽ എഴുതിയിട്ടുണ്ട്."),
    c("Akhila", "Thank you, doctor.", "നന്ദി ഡോക്ടർ."),
]

conv_trinity = [
    c("Student", "Good morning, sir. I want to join a cloud computing course.", "ഗുഡ് മോർണിംഗ് സാർ. എനിക്ക് ഒരു ക്ലൗഡ് കമ്പ്യൂട്ടിംഗ് കോഴ്സിൽ ചേരണം."),
    c("Arun", "Good morning. Please sit down. What is your qualification?", "ഗുഡ് മോർണിംഗ്. ഇരിക്കൂ. നിങ്ങളുടെ വിദ്യാഭ്യാസ യോഗ്യത എന്താണ്?"),
    c("Student", "I have a B.Sc in Computer Science.", "എനിക്ക് കമ്പ്യൂട്ടർ സയൻസിൽ ബി.എസ്‌സി ഉണ്ട്."),
    c("Arun", "Good. Do you know basic networking?", "നല്ലത്. ബേസിക് നെറ്റ്‌വർക്കിംഗ് അറിയാമോ?"),
    c("Student", "A little, sir.", "കുറച്ച് അറിയാം സാർ."),
    c("Arun", "Then you can start with networking, and then move to AWS or Azure.", "എങ്കിൽ ആദ്യം നെറ്റ്‌വർക്കിംഗ് പഠിച്ച്, പിന്നെ AWS അല്ലെങ്കിൽ Azure-ലേക്ക് പോകാം."),
    c("Student", "Will I get practical training?", "പ്രാക്ടിക്കൽ ട്രെയിനിംഗ് കിട്ടുമോ?"),
    c("Arun", "Yes, every class has hands-on labs.", "കിട്ടും, ഓരോ ക്ലാസ്സിലും ഹാൻഡ്സ്-ഓൺ ലാബുകൾ ഉണ്ട്."),
    c("Student", "Do you have weekend batches?", "വീക്കെൻഡ് ബാച്ചുകൾ ഉണ്ടോ?"),
    c("Arun", "Our front office will give you the batch details and fees.", "ബാച്ചിന്റെ വിവരങ്ങളും ഫീസും ഫ്രണ്ട് ഓഫീസിൽ നിന്ന് പറഞ്ഞുതരും."),
    c("Student", "Thank you, sir. How can I register?", "നന്ദി സാർ. എങ്ങനെ രജിസ്റ്റർ ചെയ്യാം?"),
    c("Arun", "Fill in this form. Welcome to Trinity Technologies!", "ഈ ഫോം പൂരിപ്പിക്കൂ. ട്രിനിറ്റി ടെക്നോളജീസിലേക്ക് സ്വാഗതം!"),
]

L3_FAMILY = [
    lesson("f3_last_sunday", "Last Sunday (Past Tense)", "കഴിഞ്ഞ ഞായറാഴ്ച – Past", "grammar", "⏪", last_sunday,
           intro="കഴിഞ്ഞ ഞായറാഴ്ച വെമ്പായത്ത് പോയ കാര്യം Past Tense-ൽ പറയാം. ഓരോ verb-ഉം ശ്രദ്ധിക്കൂ: go → went, make → made, come → came, eat → ate.",
           tips=["play → played, talk → talked (-ed ചേർക്കുന്നവ)", "go → went, make → made, sleep → slept (പ്രത്യേക രൂപം)", "ചോദ്യം: Did + verb? (Did Aadhu cry?)"]),
    lesson("f3_birthday_plan", "Ambu's Birthday Plan (Future)", "അമ്പുവിന്റെ പിറന്നാൾ – Future", "grammar", "🎂", birthday_plan,
           intro="അമ്പുവിന്റെ പിറന്നാൾ ആഘോഷം പ്ലാൻ ചെയ്യുമ്പോൾ will, going to എന്നിവ ഉപയോഗിക്കുന്നു.",
           tips=["going to – നേരത്തെ തീരുമാനിച്ചത് (We are going to have a party.)", "will – പ്രതീക്ഷ / വാഗ്ദാനം (Ammamma will come.)"]),
    lesson("f3_conv_vaccination", "Aadhu's Vaccination", "ആദുവിന്റെ കുത്തിവെപ്പ്", "conversation", "💉", conv_vaccination,
           intro="അഖില ആദുവിനെ കുത്തിവെപ്പിനായി ഡോക്ടറുടെ അടുത്ത് കൊണ്ടുപോകുന്നു. (ഭാഷ പഠിക്കാനുള്ള സംഭാഷണം മാത്രമാണ് – മരുന്നിന്റെ കാര്യങ്ങൾക്ക് സ്വന്തം ഡോക്ടറുടെ നിർദ്ദേശം പാലിക്കുക.)"),
    lesson("f3_conv_trinity", "At Trinity Technologies", "ട്രിനിറ്റി ടെക്നോളജീസിൽ", "conversation", "💻", conv_trinity,
           intro="അരുൺ ഓഫീസിൽ ഒരു പുതിയ വിദ്യാർത്ഥിയോട് കോഴ്സിനെ കുറിച്ച് സംസാരിക്കുന്നു."),
]

# ================================================================== LEVEL 4 – Advanced
present_perfect = [
    w("Ambu has finished his homework.", "", "അമ്പു ഹോംവർക്ക് ചെയ്തുതീർത്തു.", "✅"),
    w("Aadhu has just woken up.", "", "ആദു ഇപ്പോൾ ഉണർന്നതേയുള്ളൂ.", "👶"),
    w("I have already eaten.", "", "ഞാൻ ഇതിനകം കഴിച്ചുകഴിഞ്ഞു.", "🍽️"),
    w("Have you seen my keys?", "", "എന്റെ താക്കോൽ കണ്ടോ?", "🔑"),
    w("Akhila has lived in Pallippuram since her marriage.", "", "കല്യാണം കഴിഞ്ഞത് മുതൽ അഖില പള്ളിപ്പുറത്താണ് താമസിക്കുന്നത്.", "🏡"),
    w("Arun has worked at Trinity for many years.", "", "അരുൺ കുറേ വർഷങ്ങളായി ട്രിനിറ്റിയിൽ ജോലി ചെയ്യുന്നു.", "💻"),
    w("Have you ever been to Munnar?", "", "നീ എപ്പോഴെങ്കിലും മൂന്നാറിൽ പോയിട്ടുണ്ടോ?", "⛰️"),
    w("I have never seen snow.", "", "ഞാൻ ഇതുവരെ മഞ്ഞ് കണ്ടിട്ടില്ല.", "❄️"),
    w("The school van hasn't come yet.", "", "സ്കൂൾ വാൻ ഇതുവരെ വന്നിട്ടില്ല.", "🚐"),
    w("Aadhu has learned to walk.", "", "ആദു നടക്കാൻ പഠിച്ചു.", "🚶"),
]

conditionals = [
    w("If it rains, we will stay at home.", "", "മഴ പെയ്താൽ ഞങ്ങൾ വീട്ടിൽ ഇരിക്കും.", "🌧️"),
    w("If you eat your food, you will grow strong.", "", "ഭക്ഷണം കഴിച്ചാൽ നീ ശക്തനാകും.", "💪"),
    w("If Aadhu sleeps early, Amma can rest.", "", "ആദു നേരത്തെ ഉറങ്ങിയാൽ അമ്മയ്ക്ക് വിശ്രമിക്കാം.", "😴"),
    w("If you finish your homework, we will go to the park.", "", "ഹോംവർക്ക് തീർത്താൽ നമുക്ക് പാർക്കിൽ പോകാം.", "🛝"),
    w("If you need help, call me.", "", "സഹായം വേണമെങ്കിൽ എന്നെ വിളിക്കൂ.", "📞"),
    w("Unless you hurry, you will miss the school van.", "", "വേഗം ആയില്ലെങ്കിൽ സ്കൂൾ വാൻ പോകും.", "🏃"),
    w("If I had more time, I would learn music.", "", "കൂടുതൽ സമയം ഉണ്ടായിരുന്നെങ്കിൽ ഞാൻ സംഗീതം പഠിച്ചേനെ.", "🎵"),
    w("If I were you, I would talk to the teacher.", "", "ഞാൻ നിന്റെ സ്ഥാനത്തായിരുന്നെങ്കിൽ ടീച്ചറോട് സംസാരിച്ചേനെ.", "👩‍🏫"),
    w("What will you do if the shop is closed?", "", "കട അടച്ചിട്ടുണ്ടെങ്കിൽ നീ എന്ത് ചെയ്യും?", "🏪"),
]

passive = [
    w("The rice was cooked by Amma.", "", "ചോറ് ഉണ്ടാക്കിയത് അമ്മയാണ്.", "🍚"),
    w("English is spoken all over the world.", "", "ലോകം മുഴുവൻ ഇംഗ്ലീഷ് സംസാരിക്കുന്നു.", "🌍"),
    w("The children are taken to school by van.", "", "കുട്ടികളെ വാനിലാണ് സ്കൂളിൽ കൊണ്ടുപോകുന്നത്.", "🚐"),
    w("The fees must be paid before Friday.", "", "വെള്ളിയാഴ്ചയ്ക്ക് മുമ്പ് ഫീസ് അടയ്ക്കണം.", "💳"),
    w("The house was cleaned in the morning.", "", "രാവിലെ വീട് വൃത്തിയാക്കി.", "🧹"),
    w("Ambu's class photo will be taken tomorrow.", "", "നാളെ അമ്പുവിന്റെ ക്ലാസ്സ് ഫോട്ടോ എടുക്കും.", "📸"),
    w("The parcel was delivered this morning.", "", "ഇന്ന് രാവിലെ പാഴ്സൽ എത്തിച്ചു.", "📦"),
    w("Coconuts are grown all over Kerala.", "", "കേരളം മുഴുവൻ തെങ്ങ് കൃഷി ചെയ്യുന്നു.", "🥥"),
    w("The meeting has been postponed.", "", "മീറ്റിംഗ് മാറ്റിവെച്ചു.", "📅"),
]

phrasal = [
    w("wake up", "വേക്ക് അപ്പ്", "ഉറക്കമുണരുക", "⏰", "Ambu wakes up at seven.", "അമ്പു ഏഴു മണിക്ക് ഉണരും."),
    w("get ready", "ഗെറ്റ് റെഡി", "തയ്യാറാകുക", "👕", "Get ready for school.", "സ്കൂളിൽ പോകാൻ റെഡിയാക്."),
    w("put on", "പുട്ട് ഓൺ", "ധരിക്കുക / ഇടുക", "👟", "Put on your shoes.", "ഷൂ ഇട്."),
    w("take off", "ടേക്ക് ഓഫ്", "അഴിക്കുക / ഊരുക", "👕", "Take off your wet shirt.", "നനഞ്ഞ ഷർട്ട് ഊര്."),
    w("pick up", "പിക്ക് അപ്പ്", "(ഒരാളെ) കൂട്ടിക്കൊണ്ടുവരിക", "🚗", "I will pick up Ambu from school.", "ഞാൻ അമ്പുവിനെ സ്കൂളിൽ നിന്ന് കൂട്ടിക്കൊണ്ടുവരാം."),
    w("drop off", "ഡ്രോപ്പ് ഓഫ്", "കൊണ്ടുവിടുക", "🚏", "Please drop me off at Kaniyapuram.", "എന്നെ കണിയാപുരത്ത് ഇറക്കിവിടാമോ?"),
    w("look after", "ലുക്ക് ആഫ്റ്റർ", "നോക്കുക / പരിപാലിക്കുക", "👵", "Ammamma looks after Aadhu.", "അമ്മാമ്മ ആദുവിനെ നോക്കും."),
    w("look for", "ലുക്ക് ഫോർ", "തിരയുക", "🔍", "I am looking for my keys.", "ഞാൻ എന്റെ താക്കോൽ തിരയുകയാണ്."),
    w("turn on", "ടേൺ ഓൺ", "ഓൺ ചെയ്യുക", "💡", "Turn on the light.", "ലൈറ്റ് ഇട്."),
    w("turn off", "ടേൺ ഓഫ്", "ഓഫ് ചെയ്യുക", "📺", "Turn off the TV and go to sleep.", "ടിവി ഓഫ് ചെയ്ത് ഉറങ്ങാൻ പോ."),
    w("run out of", "റൺ ഔട്ട് ഓഫ്", "തീർന്നുപോകുക", "🥛", "We have run out of milk.", "പാൽ തീർന്നുപോയി."),
    w("calm down", "കാം ഡൗൺ", "ശാന്തമാകുക", "😌", "Calm down, Ambu. Don't cry.", "സമാധാനമായിരിക്ക് അമ്പൂ. കരയല്ലേ."),
    w("grow up", "ഗ്രോ അപ്പ്", "വലുതാകുക", "🌱", "What do you want to be when you grow up?", "വലുതാകുമ്പോൾ നിനക്ക് ആരാകണം?"),
    w("give up", "ഗിവ് അപ്പ്", "ശ്രമം ഉപേക്ഷിക്കുക", "💪", "Don't give up. Try again!", "തോറ്റുകൊടുക്കരുത്. വീണ്ടും ശ്രമിക്ക്!"),
    w("find out", "ഫൈൻഡ് ഔട്ട്", "കണ്ടുപിടിക്കുക / അറിയുക", "🕵️", "Let's find out the answer.", "നമുക്ക് ഉത്തരം കണ്ടുപിടിക്കാം."),
]

idioms = [
    w("Take it easy.", "", "ടെൻഷൻ വേണ്ട, സമാധാനമായിരിക്ക്.", "😌"),
    w("It's a piece of cake.", "", "അത് വളരെ എളുപ്പമാണ്.", "🍰"),
    w("Better late than never.", "", "ഒരിക്കലും ചെയ്യാത്തതിനേക്കാൾ നല്ലത് വൈകിയെങ്കിലും ചെയ്യുന്നതാണ്.", "⏰"),
    w("Practice makes perfect.", "", "പരിശീലനം കൊണ്ടാണ് മികവ് വരുന്നത്.", "🏅"),
    w("I'm all ears.", "", "ഞാൻ ശ്രദ്ധിച്ച് കേൾക്കുന്നുണ്ട്, പറഞ്ഞോളൂ.", "👂"),
    w("Let's call it a day.", "", "ഇന്നത്തേക്ക് മതി, നിർത്താം.", "🌆"),
    w("Time flies!", "", "സമയം പോകുന്നത് അറിയുന്നേയില്ല!", "🕊️"),
    w("No pain, no gain.", "", "കഷ്ടപ്പെടാതെ നേട്ടമില്ല.", "💪"),
    w("Keep in touch.", "", "ബന്ധപ്പെടുന്നത് നിർത്തരുത്.", "📱"),
    w("I'm on my way.", "", "ഞാൻ വന്നുകൊണ്ടിരിക്കുകയാണ്.", "🚶"),
    w("Fingers crossed!", "", "നല്ലത് സംഭവിക്കട്ടെ!", "🤞"),
    w("Ambu was over the moon.", "", "അമ്പുവിന് സന്തോഷം അടക്കാനായില്ല.", "🌙"),
]

conv_ptm = [
    c("Teacher", "Good afternoon. Please have a seat.", "ഗുഡ് ആഫ്റ്റർനൂൺ. ഇരിക്കൂ."),
    c("Arun", "Good afternoon, Miss. How is Arush doing in class?", "ഗുഡ് ആഫ്റ്റർനൂൺ മിസ്സ്. ക്ലാസ്സിൽ ആരുഷ് എങ്ങനെയുണ്ട്?"),
    c("Teacher", "He is doing well. He has learned all the letters and the numbers up to twenty.", "അവൻ നന്നായി പഠിക്കുന്നുണ്ട്. എല്ലാ അക്ഷരങ്ങളും ഇരുപത് വരെയുള്ള അക്കങ്ങളും പഠിച്ചു."),
    c("Akhila", "That's wonderful! Is there anything he needs to improve?", "വളരെ സന്തോഷം! അവൻ ഇനിയും മെച്ചപ്പെടേണ്ട എന്തെങ്കിലും ഉണ്ടോ?"),
    c("Teacher", "He is a little shy to speak in English. If you speak English with him at home, it will help a lot.", "ഇംഗ്ലീഷിൽ സംസാരിക്കാൻ അവന് കുറച്ച് മടിയുണ്ട്. വീട്ടിൽ അവനോട് ഇംഗ്ലീഷിൽ സംസാരിച്ചാൽ ഒരുപാട് ഉപകാരപ്പെടും."),
    c("Arun", "Actually, we have started using an English learning app at home. We practise every evening.", "ഞങ്ങൾ വീട്ടിൽ ഒരു ഇംഗ്ലീഷ് പഠന ആപ്പ് ഉപയോഗിച്ചുതുടങ്ങി. എല്ലാ വൈകുന്നേരവും പരിശീലിക്കുന്നുണ്ട്."),
    c("Teacher", "That's a great idea! Also, read picture books with him before bed.", "അത് നല്ല കാര്യം! ഉറങ്ങുന്നതിന് മുമ്പ് ചിത്രപുസ്തകങ്ങളും അവനോടൊപ്പം വായിക്കൂ."),
    c("Akhila", "Does he eat his snacks properly?", "അവൻ സ്നാക്സ് ശരിക്ക് കഴിക്കുന്നുണ്ടോ?"),
    c("Teacher", "Mostly yes, but sometimes he shares them with his friends!", "മിക്കവാറും കഴിക്കും, പക്ഷേ ചിലപ്പോൾ കൂട്ടുകാർക്ക് പങ്കിട്ടുകൊടുക്കും!"),
    c("Arun", "That sounds like Ambu!", "അത് അമ്പുവിന്റെ സ്വഭാവം തന്നെ!"),
    c("Teacher", "He is a kind boy. Keep encouraging him.", "അവൻ നല്ല മനസ്സുള്ള കുട്ടിയാണ്. പ്രോത്സാഹിപ്പിച്ചുകൊണ്ടിരിക്കൂ."),
    c("Akhila", "Thank you, Miss. We will.", "നന്ദി മിസ്സ്. തീർച്ചയായും."),
]

conv_interview_akhila = [
    c("HR Manager", "Good morning, Ms. Akhila. Please tell me about yourself.", "ഗുഡ് മോർണിംഗ് അഖില. നിങ്ങളെ കുറിച്ച് പറയൂ."),
    c("Akhila", "Good morning. I am Akhila from Pallippuram. I have a Master's degree in Commerce, and I am interested in accounts and finance.", "ഗുഡ് മോർണിംഗ്. ഞാൻ പള്ളിപ്പുറത്ത് നിന്നുള്ള അഖില. എനിക്ക് കൊമേഴ്സിൽ ബിരുദാനന്തര ബിരുദമുണ്ട്. അക്കൗണ്ട്സിലും ഫിനാൻസിലും താൽപ്പര്യമുണ്ട്."),
    c("HR Manager", "Why do you want this job?", "എന്തുകൊണ്ടാണ് ഈ ജോലി വേണമെന്ന് തോന്നുന്നത്?"),
    c("Akhila", "I want to use my knowledge of accounts and restart my career.", "അക്കൗണ്ട്സിലുള്ള എന്റെ അറിവ് ഉപയോഗിച്ച് കരിയർ വീണ്ടും തുടങ്ങണം എന്നാണ് ആഗ്രഹം."),
    c("HR Manager", "How will you manage work and family?", "ജോലിയും കുടുംബവും എങ്ങനെ ഒരുമിച്ച് കൊണ്ടുപോകും?"),
    c("Akhila", "My family supports me. My mother can look after my daughter, and my son goes to school.", "എന്റെ കുടുംബം എന്നെ പിന്തുണയ്ക്കുന്നുണ്ട്. മകളെ എന്റെ അമ്മ നോക്കും, മകൻ സ്കൂളിൽ പോകുന്നുണ്ട്."),
    c("HR Manager", "Where do you see yourself in five years?", "അഞ്ചു വർഷം കഴിഞ്ഞ് നിങ്ങൾ എവിടെ എത്തണം എന്നാണ് ആഗ്രഹം?"),
    c("Akhila", "I see myself as a senior accountant with bigger responsibilities.", "കൂടുതൽ ഉത്തരവാദിത്തങ്ങളുള്ള ഒരു സീനിയർ അക്കൗണ്ടന്റ് ആകണം."),
    c("HR Manager", "Do you have any questions for us?", "ഞങ്ങളോട് എന്തെങ്കിലും ചോദിക്കാനുണ്ടോ?"),
    c("Akhila", "Yes. What are the working hours, and is there any training for new staff?", "ഉണ്ട്. ജോലി സമയം എങ്ങനെയാണ്? പുതിയ ജീവനക്കാർക്ക് ട്രെയിനിംഗ് ഉണ്ടോ?"),
    c("HR Manager", "We work from nine to five, and we give two weeks of training.", "ഒൻപത് മുതൽ അഞ്ചു വരെയാണ് ജോലി. രണ്ടാഴ്ച ട്രെയിനിംഗ് ഉണ്ട്."),
    c("Akhila", "Thank you for the opportunity. I look forward to hearing from you.", "ഈ അവസരത്തിന് നന്ദി. നിങ്ങളുടെ മറുപടിക്കായി കാത്തിരിക്കുന്നു."),
]

conv_customer_care = [
    c("Agent", "Thank you for calling. How may I help you?", "വിളിച്ചതിന് നന്ദി. ഞാൻ എങ്ങനെ സഹായിക്കണം?"),
    c("Arun", "Hi, my internet connection has not been working since morning.", "ഹായ്, രാവിലെ മുതൽ എന്റെ ഇന്റർനെറ്റ് കണക്ഷൻ പ്രവർത്തിക്കുന്നില്ല."),
    c("Agent", "I'm sorry for the trouble. May I have your customer ID?", "ബുദ്ധിമുട്ടിൽ ക്ഷമിക്കണം. നിങ്ങളുടെ കസ്റ്റമർ ഐഡി പറയാമോ?"),
    c("Arun", "Sure. It is on my bill. Let me check.", "തീർച്ചയായും. ബില്ലിലുണ്ട്. ഒന്ന് നോക്കട്ടെ."),
    c("Agent", "Thank you. Have you tried restarting the router?", "നന്ദി. റൗട്ടർ റീസ്റ്റാർട്ട് ചെയ്തു നോക്കിയോ?"),
    c("Arun", "Yes, I have restarted it twice, but the red light is still blinking.", "ഉവ്വ്, രണ്ടു തവണ റീസ്റ്റാർട്ട് ചെയ്തു. പക്ഷേ ചുവന്ന ലൈറ്റ് ഇപ്പോഴും മിന്നുന്നു."),
    c("Agent", "There is a technical issue in the Pallippuram area. Our team is working on it.", "പള്ളിപ്പുറം ഭാഗത്ത് ഒരു സാങ്കേതിക പ്രശ്നമുണ്ട്. ഞങ്ങളുടെ ടീം അത് ശരിയാക്കുന്നുണ്ട്."),
    c("Arun", "How long will it take to fix?", "ശരിയാക്കാൻ എത്ര സമയം എടുക്കും?"),
    c("Agent", "It should be fixed within four hours.", "നാലു മണിക്കൂറിനുള്ളിൽ ശരിയാകും."),
    c("Arun", "I need it for work. Could you please send a technician if it isn't fixed by then?", "എനിക്ക് ജോലിക്ക് ആവശ്യമുണ്ട്. അപ്പോഴേക്കും ശരിയായില്ലെങ്കിൽ ഒരു ടെക്നീഷ്യനെ അയക്കാമോ?"),
    c("Agent", "Certainly. I have registered a complaint. You will get an SMS with the complaint number.", "തീർച്ചയായും. ഞാൻ ഒരു പരാതി രജിസ്റ്റർ ചെയ്തു. പരാതി നമ്പർ SMS ആയി വരും."),
    c("Arun", "Thank you for your help.", "സഹായത്തിന് നന്ദി."),
    c("Agent", "You're welcome. Have a nice day!", "സന്തോഷം. നല്ല ഒരു ദിവസം ആശംസിക്കുന്നു!"),
]

level4 = {
    "id": 4, "title": "Level 4", "titleMl": "അഡ്വാൻസ്ഡ് ഇംഗ്ലീഷ്",
    "subtitle": "Present Perfect, If, Passive, Phrasal verbs, Idioms – ഒഴുക്കോടെ സംസാരിക്കാൻ",
    "color": "#00897B",
    "lessons": [
        lesson("f4_present_perfect", "Present Perfect", "Present Perfect – has / have + V3", "grammar", "✅", present_perfect,
               intro="ഇപ്പോൾ തന്നെ കഴിഞ്ഞതോ, ഇതുവരെയുള്ള അനുഭവമോ, ഇപ്പോഴും തുടരുന്നതോ ആയ കാര്യങ്ങൾ പറയാൻ Present Perfect. ഫലം ഇപ്പോഴും പ്രധാനമാണ്: 'Ambu has finished his homework' – ഇനി കളിക്കാം!",
               tips=["I / You / We / They → have + V3 (have eaten)", "He / She / It → has + V3 (has gone)", "just – ഇപ്പോൾ തന്നെ, already – ഇതിനകം, yet – ഇതുവരെ (ചോദ്യത്തിലും ഇല്ല എന്നതിലും)", "ever – എപ്പോഴെങ്കിലും, never – ഒരിക്കലും", "since – എന്ന് മുതൽ, for – എത്ര കാലമായി"]),
        lesson("f4_conditionals", "If Sentences", "If – ആണെങ്കിൽ / ആയാൽ", "grammar", "🔀", conditionals,
               intro="ഒരു കാര്യം നടന്നാൽ എന്ത് സംഭവിക്കും എന്ന് പറയാൻ If ഉപയോഗിക്കുന്നു. നടക്കാൻ സാധ്യതയുള്ളതും വെറും സങ്കൽപ്പവും വ്യത്യസ്തമായാണ് പറയുന്നത്.",
               tips=["If + present, will + verb – സാധ്യതയുള്ളത് (If it rains, we will stay home.)", "If + past, would + verb – സങ്കൽപ്പം (If I had time, I would learn music.)", "If I were you… – ഉപദേശം കൊടുക്കാൻ", "unless = if not"]),
        lesson("f4_passive", "Passive Voice", "Passive Voice – ചെയ്യപ്പെടുന്നത്", "grammar", "🔄", passive,
               intro="ആര് ചെയ്തു എന്നതിനേക്കാൾ എന്ത് സംഭവിച്ചു എന്നതിന് പ്രാധാന്യം കൊടുക്കുമ്പോൾ Passive Voice. ഓഫീസ് അറിയിപ്പുകളിലും വാർത്തകളിലും ഇത് ധാരാളം കാണും.",
               tips=["Active: Amma cooked the rice. → Passive: The rice was cooked by Amma.", "is / are + V3 (ഇപ്പോൾ), was / were + V3 (കഴിഞ്ഞത്), will be + V3 (വരാനിരിക്കുന്നത്)", "has been + V3 (The meeting has been postponed.)", "ചെയ്ത ആളെ പറയാൻ by"]),
        lesson("f4_phrasal", "Everyday Phrasal Verbs", "ദിവസവും വേണ്ട Phrasal Verbs", "grammar", "🧩", phrasal,
               intro="ഒരു verb-ഉം up, off, on, out, after പോലുള്ള ചെറിയ വാക്കും ചേർന്ന് പുതിയ അർത്ഥം വരുന്നതാണ് Phrasal verbs. സാധാരണ സംസാരത്തിൽ ഇവ ധാരാളം വരും.",
               tips=["pick up / drop off – കൂട്ടിക്കൊണ്ടുവരിക / കൊണ്ടുവിടുക", "put on / take off – ഇടുക / ഊരുക", "turn on / turn off – ഓൺ / ഓഫ്"]),
        lesson("f4_idioms", "Idioms & Expressions", "ശൈലികളും പ്രയോഗങ്ങളും", "cards", "💡", idioms,
               intro="വാക്കിന്റെ നേരിട്ടുള്ള അർത്ഥമല്ല, മൊത്തത്തിലുള്ള അർത്ഥമാണ് Idioms-ന്. 'It's a piece of cake' എന്നാൽ കേക്കിനെ കുറിച്ചല്ല – 'വളരെ എളുപ്പം' എന്നാണ്."),
        lesson("f4_conv_ptm", "Parent–Teacher Meeting", "പേരന്റ്–ടീച്ചർ മീറ്റിംഗ്", "conversation", "🏫", conv_ptm,
               intro="അരുണും അഖിലയും എംജിഎം സ്കൂളിൽ അമ്പുവിന്റെ ടീച്ചറെ കാണുന്നു. കുട്ടിയുടെ പഠനത്തെ കുറിച്ച് സംസാരിക്കാൻ ഉപകരിക്കുന്ന ഭാഷ."),
        lesson("f4_conv_interview", "Akhila's Job Interview", "അഖിലയുടെ ജോബ് ഇന്റർവ്യൂ", "conversation", "💼", conv_interview_akhila,
               intro="ഒരു പരിശീലന സാഹചര്യം: M.Com കഴിഞ്ഞ അഖില ഒരു അക്കൗണ്ടന്റ് ജോലിക്കുള്ള ഇന്റർവ്യൂവിൽ. ഇന്റർവ്യൂവിൽ സാധാരണ വരുന്ന ചോദ്യങ്ങൾ."),
        lesson("f4_conv_customer_care", "Calling Customer Care", "കസ്റ്റമർ കെയറിൽ വിളിക്കുമ്പോൾ", "conversation", "🎧", conv_customer_care,
               intro="ഇന്റർനെറ്റ് കണക്ഷൻ പോയപ്പോൾ അരുൺ കസ്റ്റമർ കെയറിൽ വിളിക്കുന്നു. പരാതി പറയാനും സഹായം ചോദിക്കാനുമുള്ള മര്യാദയുള്ള ഇംഗ്ലീഷ്."),
    ],
}
