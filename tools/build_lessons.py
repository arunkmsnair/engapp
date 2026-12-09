#!/usr/bin/env python3
"""
Generates app/src/main/assets/lessons.json

പുതിയ പാഠങ്ങൾ ചേർക്കാൻ: ഈ ഫയലിൽ ചേർത്ത ശേഷം
    python3 tools/build_lessons.py
റൺ ചെയ്യുക. (അല്ലെങ്കിൽ lessons.json നേരിട്ട് എഡിറ്റ് ചെയ്യാം.)

w(en, pron, ml, emoji, ex, exMl)  -> word / sentence card
c(speaker, en, ml, pron)          -> conversation line
"""
import json, os

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lessons_helpers import w, c, lesson
import family_content as fam
import spoken_grammar_content as sg

# =====================================================================
# LEVEL 0 – തുടക്കം
# =====================================================================
alphabet = [
    w("A", "എ", "എ", "🍎", "A for Apple", "ആപ്പിൾ"),
    w("B", "ബി", "ബി", "⚽", "B for Ball", "ബോൾ – പന്ത്"),
    w("C", "സി", "സി", "🐱", "C for Cat", "ക്യാറ്റ് – പൂച്ച"),
    w("D", "ഡി", "ഡി", "🐶", "D for Dog", "ഡോഗ് – നായ"),
    w("E", "ഇ", "ഇ", "🐘", "E for Elephant", "എലിഫന്റ് – ആന"),
    w("F", "എഫ്", "എഫ്", "🐟", "F for Fish", "ഫിഷ് – മീൻ"),
    w("G", "ജി", "ജി", "🐐", "G for Goat", "ഗോട്ട് – ആട്"),
    w("H", "എച്ച്", "എച്ച്", "🐔", "H for Hen", "ഹെൻ – കോഴി"),
    w("I", "ഐ", "ഐ", "🍦", "I for Ice cream", "ഐസ്ക്രീം"),
    w("J", "ജെ", "ജെ", "🧃", "J for Juice", "ജ്യൂസ്"),
    w("K", "കെ", "കെ", "🪁", "K for Kite", "കൈറ്റ് – പട്ടം"),
    w("L", "എൽ", "എൽ", "🦁", "L for Lion", "ലയൺ – സിംഹം"),
    w("M", "എം", "എം", "🥭", "M for Mango", "മാംഗോ – മാങ്ങ"),
    w("N", "എൻ", "എൻ", "👃", "N for Nose", "നോസ് – മൂക്ക്"),
    w("O", "ഒ", "ഒ", "🍊", "O for Orange", "ഓറഞ്ച്"),
    w("P", "പി", "പി", "🦜", "P for Parrot", "പാരറ്റ് – തത്ത"),
    w("Q", "ക്യൂ", "ക്യൂ", "👸", "Q for Queen", "ക്വീൻ – രാജ്ഞി"),
    w("R", "ആർ", "ആർ", "🐰", "R for Rabbit", "റാബിറ്റ് – മുയൽ"),
    w("S", "എസ്", "എസ്", "☀️", "S for Sun", "സൺ – സൂര്യൻ"),
    w("T", "ടി", "ടി", "🐯", "T for Tiger", "ടൈഗർ – കടുവ"),
    w("U", "യു", "യു", "☂️", "U for Umbrella", "അംബ്രല്ല – കുട"),
    w("V", "വി", "വി", "🚐", "V for Van", "വാൻ"),
    w("W", "ഡബ്ല്യു", "ഡബ്ല്യു", "⌚", "W for Watch", "വാച്ച്"),
    w("X", "എക്സ്", "എക്സ്", "🎄", "X for X-mas tree", "എക്സ്-മസ് ട്രീ – ക്രിസ്മസ് ട്രീ"),
    w("Y", "വൈ", "വൈ", "💛", "Y for Yellow", "യെല്ലോ – മഞ്ഞ"),
    w("Z", "സെഡ്", "സെഡ്", "🦓", "Z for Zebra", "സീബ്ര"),
]

numbers = [
    w("One", "വൺ", "ഒന്ന് (1)", "1"), w("Two", "ടു", "രണ്ട് (2)", "2"),
    w("Three", "ത്രീ", "മൂന്ന് (3)", "3"), w("Four", "ഫോർ", "നാല് (4)", "4"),
    w("Five", "ഫൈവ്", "അഞ്ച് (5)", "5"), w("Six", "സിക്സ്", "ആറ് (6)", "6"),
    w("Seven", "സെവൻ", "ഏഴ് (7)", "7"), w("Eight", "എയ്റ്റ്", "എട്ട് (8)", "8"),
    w("Nine", "നൈൻ", "ഒൻപത് (9)", "9"), w("Ten", "ടെൻ", "പത്ത് (10)", "10"),
    w("Eleven", "ഇലവൻ", "പതിനൊന്ന് (11)", "11"), w("Twelve", "ട്വെൽവ്", "പന്ത്രണ്ട് (12)", "12"),
    w("Thirteen", "തേർട്ടീൻ", "പതിമൂന്ന് (13)", "13"), w("Fourteen", "ഫോർട്ടീൻ", "പതിനാല് (14)", "14"),
    w("Fifteen", "ഫിഫ്റ്റീൻ", "പതിനഞ്ച് (15)", "15"), w("Sixteen", "സിക്സ്റ്റീൻ", "പതിനാറ് (16)", "16"),
    w("Seventeen", "സെവന്റീൻ", "പതിനേഴ് (17)", "17"), w("Eighteen", "എയ്റ്റീൻ", "പതിനെട്ട് (18)", "18"),
    w("Nineteen", "നൈന്റീൻ", "പത്തൊൻപത് (19)", "19"), w("Twenty", "ട്വന്റി", "ഇരുപത് (20)", "20"),
]

colours = [
    w("Red", "റെഡ്", "ചുവപ്പ്", "🔴", "The apple is red.", "ആപ്പിൾ ചുവന്നതാണ്."),
    w("Blue", "ബ്ലൂ", "നീല", "🔵", "The sky is blue.", "ആകാശം നീലയാണ്."),
    w("Green", "ഗ്രീൻ", "പച്ച", "🟢", "The leaf is green.", "ഇല പച്ചയാണ്."),
    w("Yellow", "യെല്ലോ", "മഞ്ഞ", "🟡", "The banana is yellow.", "പഴം മഞ്ഞയാണ്."),
    w("Orange", "ഓറഞ്ച്", "ഓറഞ്ച് നിറം", "🟠", "I have an orange shirt.", "എനിക്ക് ഒരു ഓറഞ്ച് ഷർട്ട് ഉണ്ട്."),
    w("Black", "ബ്ലാക്ക്", "കറുപ്പ്", "⚫", "My bag is black.", "എന്റെ ബാഗ് കറുപ്പാണ്."),
    w("White", "വൈറ്റ്", "വെള്ള", "⚪", "Milk is white.", "പാൽ വെള്ളയാണ്."),
    w("Pink", "പിങ്ക്", "പിങ്ക് (റോസ് നിറം)", "🌸", "Her dress is pink.", "അവളുടെ ഉടുപ്പ് പിങ്ക് നിറമാണ്."),
    w("Brown", "ബ്രൗൺ", "തവിട്ട് നിറം", "🟤", "The table is brown.", "മേശ തവിട്ട് നിറമാണ്."),
    w("Purple", "പർപ്പിൾ", "വയലറ്റ് / പർപ്പിൾ", "🟣", "I like purple.", "എനിക്ക് പർപ്പിൾ നിറം ഇഷ്ടമാണ്."),
]

animals = [
    w("Cow", "കൗ", "പശു", "🐄", "The cow gives milk.", "പശു പാൽ തരുന്നു."),
    w("Dog", "ഡോഗ്", "നായ", "🐶", "The dog barks.", "നായ കുരയ്ക്കുന്നു."),
    w("Cat", "ക്യാറ്റ്", "പൂച്ച", "🐱", "The cat drinks milk.", "പൂച്ച പാൽ കുടിക്കുന്നു."),
    w("Elephant", "എലിഫന്റ്", "ആന", "🐘", "The elephant is big.", "ആന വലുതാണ്."),
    w("Monkey", "മങ്കി", "കുരങ്ങ്", "🐒", "The monkey climbs the tree.", "കുരങ്ങ് മരത്തിൽ കയറുന്നു."),
    w("Lion", "ലയൺ", "സിംഹം", "🦁", "The lion is the king of the forest.", "സിംഹം കാട്ടിലെ രാജാവാണ്."),
    w("Horse", "ഹോഴ്സ്", "കുതിര", "🐴", "The horse runs fast.", "കുതിര വേഗത്തിൽ ഓടുന്നു."),
    w("Goat", "ഗോട്ട്", "ആട്", "🐐", "The goat eats grass.", "ആട് പുല്ല് തിന്നുന്നു."),
    w("Hen", "ഹെൻ", "കോഴി", "🐔", "The hen lays eggs.", "കോഴി മുട്ടയിടുന്നു."),
    w("Bird", "ബേർഡ്", "പക്ഷി", "🐦", "The bird is flying.", "പക്ഷി പറക്കുന്നു."),
    w("Parrot", "പാരറ്റ്", "തത്ത", "🦜", "The parrot is green.", "തത്ത പച്ചയാണ്."),
    w("Fish", "ഫിഷ്", "മീൻ", "🐟", "Fish live in water.", "മീൻ വെള്ളത്തിൽ ജീവിക്കുന്നു."),
    w("Duck", "ഡക്ക്", "താറാവ്", "🦆", "The duck swims.", "താറാവ് നീന്തുന്നു."),
]

fruits = [
    w("Banana", "ബനാന", "പഴം", "🍌", "I eat a banana every day.", "ഞാൻ ദിവസവും ഒരു പഴം കഴിക്കും."),
    w("Mango", "മാംഗോ", "മാങ്ങ", "🥭", "Mangoes are sweet.", "മാങ്ങയ്ക്ക് മധുരമാണ്."),
    w("Apple", "ആപ്പിൾ", "ആപ്പിൾ", "🍎"),
    w("Grapes", "ഗ്രേപ്സ്", "മുന്തിരി", "🍇"),
    w("Coconut", "കോക്കനട്ട്", "തേങ്ങ", "🥥", "Kerala has many coconut trees.", "കേരളത്തിൽ ധാരാളം തെങ്ങുകൾ ഉണ്ട്."),
    w("Pineapple", "പൈനാപ്പിൾ", "കൈതച്ചക്ക", "🍍"),
    w("Watermelon", "വാട്ടർമെലൺ", "തണ്ണിമത്തൻ", "🍉"),
    w("Tomato", "ടൊമാറ്റോ", "തക്കാളി", "🍅"),
    w("Potato", "പൊട്ടറ്റോ", "ഉരുളക്കിഴങ്ങ്", "🥔"),
    w("Onion", "അനിയൻ", "ഉള്ളി / സവാള", "🧅", "Cutting onions makes me cry.", "ഉള്ളി അരിയുമ്പോൾ എനിക്ക് കണ്ണീര് വരും."),
    w("Carrot", "ക്യാരറ്റ്", "ക്യാരറ്റ്", "🥕"),
    w("Brinjal", "ബ്രിൻജാൾ", "വഴുതനങ്ങ", "🍆"),
]

body = [
    w("Head", "ഹെഡ്", "തല", "🙆"),
    w("Face", "ഫേസ്", "മുഖം", "🙂", "Wash your face.", "മുഖം കഴുകൂ."),
    w("Eyes", "ഐസ്", "കണ്ണുകൾ", "👀", "I see with my eyes.", "ഞാൻ കണ്ണുകൾ കൊണ്ട് കാണുന്നു."),
    w("Ears", "ഇയേഴ്സ്", "ചെവികൾ", "👂", "I hear with my ears.", "ഞാൻ ചെവികൾ കൊണ്ട് കേൾക്കുന്നു."),
    w("Nose", "നോസ്", "മൂക്ക്", "👃", "I smell with my nose.", "ഞാൻ മൂക്ക് കൊണ്ട് മണക്കുന്നു."),
    w("Mouth", "മൗത്ത്", "വായ", "👄", "Open your mouth.", "വായ തുറക്കൂ."),
    w("Teeth", "ടീത്ത്", "പല്ലുകൾ", "🦷", "Brush your teeth.", "പല്ല് തേക്കൂ."),
    w("Hair", "ഹെയർ", "മുടി", "💇", "Comb your hair.", "മുടി ചീകൂ."),
    w("Hand", "ഹാൻഡ്", "കൈ", "✋", "Wash your hands.", "കൈ കഴുകൂ."),
    w("Fingers", "ഫിംഗേഴ്സ്", "വിരലുകൾ", "🖐️", "I have ten fingers.", "എനിക്ക് പത്ത് വിരലുകൾ ഉണ്ട്."),
    w("Leg", "ലെഗ്", "കാൽ", "🦵"),
    w("Foot", "ഫുട്ട്", "പാദം", "🦶"),
]

family = [
    w("Father", "ഫാദർ", "അച്ഛൻ", "👨", "This is my father.", "ഇത് എന്റെ അച്ഛനാണ്."),
    w("Mother", "മദർ", "അമ്മ", "👩", "I love my mother.", "എനിക്ക് അമ്മയെ ഒരുപാട് ഇഷ്ടമാണ്."),
    w("Brother", "ബ്രദർ", "സഹോദരൻ (ചേട്ടൻ / അനിയൻ)", "👦", "My brother is tall.", "എന്റെ ചേട്ടന് നല്ല ഉയരമുണ്ട്."),
    w("Sister", "സിസ്റ്റർ", "സഹോദരി (ചേച്ചി / അനിയത്തി)", "👧", "My sister is a nurse.", "എന്റെ ചേച്ചി ഒരു നഴ്സാണ്."),
    w("Grandfather", "ഗ്രാൻഡ്ഫാദർ", "അപ്പൂപ്പൻ / മുത്തച്ഛൻ", "👴"),
    w("Grandmother", "ഗ്രാൻഡ്മദർ", "അമ്മൂമ്മ / മുത്തശ്ശി", "👵", "My grandmother tells stories.", "എന്റെ അമ്മൂമ്മ കഥകൾ പറഞ്ഞുതരും."),
    w("Uncle", "അങ്കിൾ", "അമ്മാവൻ / ഇളയച്ഛൻ", "🧔"),
    w("Aunt", "ആന്റ്", "അമ്മായി / ഇളയമ്മ", "👩‍🦱"),
    w("Son", "സൺ", "മകൻ", "👦"),
    w("Daughter", "ഡോട്ടർ", "മകൾ", "👧"),
    w("Husband", "ഹസ്ബൻഡ്", "ഭർത്താവ്", "🤵"),
    w("Wife", "വൈഫ്", "ഭാര്യ", "👰"),
    w("Baby", "ബേബി", "കുഞ്ഞ്", "👶", "The baby is sleeping.", "കുഞ്ഞ് ഉറങ്ങുകയാണ്."),
]

level0 = {
    "id": 0, "title": "Level 0", "titleMl": "തുടക്കം",
    "subtitle": "കുട്ടികൾക്കും ആദ്യമായി പഠിക്കുന്നവർക്കും – അക്ഷരങ്ങൾ, അക്കങ്ങൾ, ആദ്യ വാക്കുകൾ",
    "color": "#FF7043",
    "lessons": [
        lesson("l0_alphabet", "Alphabet A–Z", "ഇംഗ്ലീഷ് അക്ഷരങ്ങൾ", "cards", "🔤", alphabet,
               intro="ഇംഗ്ലീഷിൽ 26 അക്ഷരങ്ങൾ ഉണ്ട്. ഓരോ അക്ഷരവും കേട്ട്, ഉറക്കെ പറഞ്ഞു പഠിക്കാം. ഓരോ അക്ഷരത്തിനും ഒരു വാക്കും ഉണ്ട്.",
               tips=["🔊 അമർത്തി കേൾക്കുക, 🎤 അമർത്തി നിങ്ങളും പറഞ്ഞു നോക്കുക.", "ചെറിയ കുട്ടികൾക്ക് ദിവസം 5 അക്ഷരം വീതം മതി."]),
        lesson("l0_numbers", "Numbers 1–20", "അക്കങ്ങൾ 1–20", "cards", "🔢", numbers),
        lesson("l0_colours", "Colours", "നിറങ്ങൾ", "cards", "🎨", colours),
        lesson("l0_animals", "Animals & Birds", "മൃഗങ്ങളും പക്ഷികളും", "cards", "🐾", animals),
        lesson("l0_fruits", "Fruits & Vegetables", "പഴങ്ങളും പച്ചക്കറികളും", "cards", "🍎", fruits),
        lesson("l0_body", "Parts of the Body", "ശരീരഭാഗങ്ങൾ", "cards", "🧍", body),
        lesson("l0_family", "My Family", "എന്റെ കുടുംബം", "cards", "👨‍👩‍👧", family),
    ],
}

# =====================================================================
# LEVEL 1 – അടിസ്ഥാനം
# =====================================================================
greetings = [
    w("Hello", "ഹലോ", "നമസ്കാരം / ഹലോ", "👋"),
    w("Good morning", "ഗുഡ് മോർണിംഗ്", "സുപ്രഭാതം (രാവിലെ പറയുന്നത്)", "🌅"),
    w("Good afternoon", "ഗുഡ് ആഫ്റ്റർനൂൺ", "ഉച്ചയ്ക്ക് ശേഷം പറയുന്ന ആശംസ", "☀️"),
    w("Good evening", "ഗുഡ് ഈവനിംഗ്", "വൈകുന്നേരം പറയുന്ന ആശംസ", "🌆"),
    w("Good night", "ഗുഡ് നൈറ്റ്", "ശുഭരാത്രി (ഉറങ്ങാൻ പോകുമ്പോൾ)", "🌙"),
    w("How are you?", "ഹൗ ആർ യൂ?", "സുഖമാണോ?", "🙂"),
    w("I am fine, thank you.", "ഐ ആം ഫൈൻ, താങ്ക് യൂ", "എനിക്ക് സുഖമാണ്, നന്ദി.", "😊"),
    w("Thank you", "താങ്ക് യൂ", "നന്ദി", "🙏"),
    w("You are welcome.", "യൂ ആർ വെൽക്കം", "സാരമില്ല (നന്ദി പറയുമ്പോഴുള്ള മറുപടി)", "🤝"),
    w("Sorry", "സോറി", "ക്ഷമിക്കണം", "😔"),
    w("Please", "പ്ലീസ്", "ദയവായി", "🥺"),
    w("Excuse me", "എക്സ്ക്യൂസ് മീ", "ഒന്ന് ശ്രദ്ധിക്കാമോ? (ആരെയെങ്കിലും വിളിക്കാൻ)", "🙋"),
    w("Bye. See you!", "ബൈ. സീ യൂ!", "പോട്ടെ. പിന്നെ കാണാം!", "👋"),
    w("Take care.", "ടേക്ക് കെയർ", "ശ്രദ്ധിക്കണേ.", "💙"),
]

introduce = [
    w("What is your name?", "വാട്ട് ഈസ് യുവർ നെയിം?", "നിങ്ങളുടെ പേര് എന്താണ്?", "❓"),
    w("My name is Anu.", "മൈ നെയിം ഈസ് അനു", "എന്റെ പേര് അനു എന്നാണ്.", "🙋‍♀️"),
    w("How old are you?", "ഹൗ ഓൾഡ് ആർ യൂ?", "നിനക്ക് എത്ര വയസ്സായി?", "🎂"),
    w("I am ten years old.", "ഐ ആം ടെൻ ഇയേഴ്സ് ഓൾഡ്", "എനിക്ക് പത്ത് വയസ്സായി.", "🔟"),
    w("Where are you from?", "വേർ ആർ യൂ ഫ്രം?", "നിങ്ങൾ എവിടെ നിന്നാണ്?", "🗺️"),
    w("I am from Kerala.", "ഐ ആം ഫ്രം കേരള", "ഞാൻ കേരളത്തിൽ നിന്നാണ്.", "🌴"),
    w("Where do you live?", "വേർ ഡു യൂ ലിവ്?", "നിങ്ങൾ എവിടെയാണ് താമസിക്കുന്നത്?", "🏠"),
    w("I live in Thiruvananthapuram.", "ഐ ലിവ് ഇൻ തിരുവനന്തപുരം", "ഞാൻ തിരുവനന്തപുരത്താണ് താമസിക്കുന്നത്.", "🏙️"),
    w("What do you do?", "വാട്ട് ഡു യൂ ഡു?", "നിങ്ങൾ എന്ത് ചെയ്യുന്നു? (ജോലി / പഠനം)", "💼"),
    w("I am a student.", "ഐ ആം എ സ്റ്റുഡന്റ്", "ഞാൻ ഒരു വിദ്യാർത്ഥിയാണ്.", "🎒"),
    w("I work in a shop.", "ഐ വർക്ക് ഇൻ എ ഷോപ്പ്", "ഞാൻ ഒരു കടയിൽ ജോലി ചെയ്യുന്നു.", "🏪"),
    w("Nice to meet you.", "നൈസ് ടു മീറ്റ് യൂ", "പരിചയപ്പെട്ടതിൽ സന്തോഷം.", "🤝"),
]

verbs = [
    w("Eat", "ഈറ്റ്", "കഴിക്കുക", "🍽️", "I eat rice.", "ഞാൻ ചോറ് കഴിക്കുന്നു."),
    w("Drink", "ഡ്രിങ്ക്", "കുടിക്കുക", "🥤", "I drink water.", "ഞാൻ വെള്ളം കുടിക്കുന്നു."),
    w("Sleep", "സ്ലീപ്പ്", "ഉറങ്ങുക", "😴", "I sleep at ten.", "ഞാൻ പത്തു മണിക്ക് ഉറങ്ങും."),
    w("Walk", "വാക്ക്", "നടക്കുക", "🚶", "I walk to school.", "ഞാൻ സ്കൂളിലേക്ക് നടന്നു പോകും."),
    w("Run", "റൺ", "ഓടുക", "🏃", "He runs fast.", "അവൻ വേഗത്തിൽ ഓടും."),
    w("Read", "റീഡ്", "വായിക്കുക", "📖", "She reads a book.", "അവൾ ഒരു പുസ്തകം വായിക്കുന്നു."),
    w("Write", "റൈറ്റ്", "എഴുതുക", "✍️", "Write your name.", "നിന്റെ പേര് എഴുതൂ."),
    w("Sit", "സിറ്റ്", "ഇരിക്കുക", "🪑", "Please sit down.", "ദയവായി ഇരിക്കൂ."),
    w("Stand", "സ്റ്റാൻഡ്", "നിൽക്കുക", "🧍", "Stand up.", "എഴുന്നേറ്റ് നിൽക്കൂ."),
    w("Come", "കം", "വരിക", "🙌", "Come here.", "ഇവിടെ വരൂ."),
    w("Go", "ഗോ", "പോകുക", "🚶‍♂️", "Go home.", "വീട്ടിലേക്ക് പോകൂ."),
    w("Open", "ഓപ്പൺ", "തുറക്കുക", "🚪", "Open the door.", "വാതിൽ തുറക്കൂ."),
    w("Close", "ക്ലോസ്", "അടയ്ക്കുക", "🔒", "Close the window.", "ജനൽ അടയ്ക്കൂ."),
    w("Give", "ഗിവ്", "കൊടുക്കുക / തരുക", "🎁", "Give me the pen.", "എനിക്ക് പേന തരൂ."),
    w("Take", "ടേക്ക്", "എടുക്കുക", "🤲", "Take this book.", "ഈ പുസ്തകം എടുക്കൂ."),
    w("Speak", "സ്പീക്ക്", "സംസാരിക്കുക", "🗣️", "I can speak English.", "എനിക്ക് ഇംഗ്ലീഷ് സംസാരിക്കാൻ കഴിയും."),
    w("Listen", "ലിസൺ", "കേൾക്കുക / ശ്രദ്ധിക്കുക", "👂", "Listen to me.", "ഞാൻ പറയുന്നത് കേൾക്കൂ."),
]

pronouns = [
    w("I", "ഐ", "ഞാൻ", "🙋", "I am happy.", "ഞാൻ സന്തോഷത്തിലാണ്."),
    w("You", "യൂ", "നീ / നിങ്ങൾ", "👉", "You are my friend.", "നീ എന്റെ കൂട്ടുകാരനാണ്."),
    w("He", "ഹീ", "അവൻ / അദ്ദേഹം", "👨", "He is a doctor.", "അദ്ദേഹം ഒരു ഡോക്ടറാണ്."),
    w("She", "ഷീ", "അവൾ / അവർ (ഒരു സ്ത്രീ)", "👩", "She is a teacher.", "അവർ ഒരു ടീച്ചറാണ്."),
    w("It", "ഇറ്റ്", "അത് (മൃഗം / വസ്തു)", "🐱", "It is a cat.", "അത് ഒരു പൂച്ചയാണ്."),
    w("We", "വീ", "ഞങ്ങൾ / നമ്മൾ", "👨‍👩‍👧", "We are from Kerala.", "ഞങ്ങൾ കേരളത്തിൽ നിന്നാണ്."),
    w("They", "ദേ", "അവർ (പലർ)", "👥", "They are playing.", "അവർ കളിക്കുകയാണ്."),
    w("This", "ദിസ്", "ഇത് (അടുത്തുള്ളത്)", "👇", "This is my bag.", "ഇത് എന്റെ ബാഗാണ്."),
    w("That", "ദാറ്റ്", "അത് (ദൂരെയുള്ളത്)", "👉", "That is a bus.", "അത് ഒരു ബസ്സാണ്."),
    w("These", "ദീസ്", "ഇവ (അടുത്തുള്ള പലത്)", "📚", "These are my books.", "ഇവ എന്റെ പുസ്തകങ്ങളാണ്."),
    w("Those", "ദോസ്", "അവ (ദൂരെയുള്ള പലത്)", "🌴", "Those are coconut trees.", "അവ തെങ്ങുകളാണ്."),
    w("My", "മൈ", "എന്റെ", "🏠", "My house is small.", "എന്റെ വീട് ചെറുതാണ്."),
    w("Your", "യുവർ", "നിന്റെ / നിങ്ങളുടെ", "👕", "Your shirt is nice.", "നിന്റെ ഷർട്ട് നന്നായിട്ടുണ്ട്."),
    w("His", "ഹിസ്", "അവന്റെ", "👦", "His name is Ravi.", "അവന്റെ പേര് രവി എന്നാണ്."),
    w("Her", "ഹെർ", "അവളുടെ", "👜", "Her bag is red.", "അവളുടെ ബാഗ് ചുവപ്പാണ്."),
    w("Our", "അവർ", "ഞങ്ങളുടെ / നമ്മുടെ", "🏫", "Our school is big.", "ഞങ്ങളുടെ സ്കൂൾ വലുതാണ്."),
]

am_is_are = [
    w("I am a teacher.", "ഐ ആം എ ടീച്ചർ", "ഞാൻ ഒരു അധ്യാപകനാണ്.", "👨‍🏫"),
    w("She is my sister.", "ഷീ ഈസ് മൈ സിസ്റ്റർ", "അവൾ എന്റെ സഹോദരിയാണ്.", "👧"),
    w("He is at home.", "ഹീ ഈസ് ആറ്റ് ഹോം", "അവൻ വീട്ടിലുണ്ട്.", "🏠"),
    w("It is hot today.", "ഇറ്റ് ഈസ് ഹോട്ട് ടുഡേ", "ഇന്ന് നല്ല ചൂടാണ്.", "🥵"),
    w("You are very kind.", "യൂ ആർ വെരി കൈൻഡ്", "നിങ്ങൾ വളരെ നല്ല മനസ്സുള്ളയാളാണ്.", "💖"),
    w("We are ready.", "വീ ആർ റെഡി", "ഞങ്ങൾ തയ്യാറാണ്.", "✅"),
    w("They are in the hall.", "ദേ ആർ ഇൻ ദ ഹാൾ", "അവർ ഹാളിലുണ്ട്.", "🛋️"),
    w("Are you hungry?", "ആർ യൂ ഹംഗ്രി?", "നിനക്ക് വിശക്കുന്നുണ്ടോ?", "🍛"),
    w("Is he your brother?", "ഈസ് ഹീ യുവർ ബ്രദർ?", "അവൻ നിന്റെ സഹോദരനാണോ?", "👦"),
    w("I am not tired.", "ഐ ആം നോട്ട് ടയേർഡ്", "എനിക്ക് ക്ഷീണമില്ല.", "💪"),
    w("She is not here.", "ഷീ ഈസ് നോട്ട് ഹിയർ", "അവൾ ഇവിടെ ഇല്ല.", "🚫"),
    w("The food is ready.", "ദ ഫുഡ് ഈസ് റെഡി", "ഭക്ഷണം തയ്യാറാണ്.", "🍲"),
]

days = [
    w("Monday", "മണ്ടേ", "തിങ്കളാഴ്ച", "1️⃣"),
    w("Tuesday", "ട്യൂസ്ഡേ", "ചൊവ്വാഴ്ച", "2️⃣"),
    w("Wednesday", "വെനസ്ഡേ", "ബുധനാഴ്ച", "3️⃣"),
    w("Thursday", "തേഴ്സ്ഡേ", "വ്യാഴാഴ്ച", "4️⃣"),
    w("Friday", "ഫ്രൈഡേ", "വെള്ളിയാഴ്ച", "5️⃣"),
    w("Saturday", "സാറ്റർഡേ", "ശനിയാഴ്ച", "6️⃣"),
    w("Sunday", "സൺഡേ", "ഞായറാഴ്ച", "7️⃣"),
    w("Today", "ടുഡേ", "ഇന്ന്", "📅", "Today is Monday.", "ഇന്ന് തിങ്കളാഴ്ചയാണ്."),
    w("Tomorrow", "ടുമോറോ", "നാളെ", "➡️", "See you tomorrow.", "നാളെ കാണാം."),
    w("Yesterday", "യെസ്റ്റർഡേ", "ഇന്നലെ", "⬅️", "I was at home yesterday.", "ഇന്നലെ ഞാൻ വീട്ടിലായിരുന്നു."),
    w("Morning", "മോർണിംഗ്", "രാവിലെ", "🌅"),
    w("Night", "നൈറ്റ്", "രാത്രി", "🌙"),
    w("Week", "വീക്ക്", "ആഴ്ച", "🗓️"),
    w("Month", "മന്ത്", "മാസം", "📆"),
    w("Year", "ഇയർ", "വർഷം", "🎆"),
]

questions = [
    w("What", "വാട്ട്", "എന്ത്", "❓", "What is this?", "ഇത് എന്താണ്?"),
    w("Where", "വേർ", "എവിടെ", "📍", "Where is my phone?", "എന്റെ ഫോൺ എവിടെ?"),
    w("When", "വെൻ", "എപ്പോൾ", "⏰", "When is the bus?", "ബസ് എപ്പോഴാണ്?"),
    w("Who", "ഹൂ", "ആര്", "🧑", "Who is he?", "അവൻ ആരാണ്?"),
    w("Why", "വൈ", "എന്തുകൊണ്ട് / എന്തിന്", "🤔", "Why are you late?", "നീ എന്താ വൈകിയത്?"),
    w("How", "ഹൗ", "എങ്ങനെ", "🛠️", "How do you go to school?", "നീ എങ്ങനെയാണ് സ്കൂളിൽ പോകുന്നത്?"),
    w("Which", "വിച്ച്", "ഏത്", "👆", "Which colour do you like?", "നിനക്ക് ഏത് നിറമാണ് ഇഷ്ടം?"),
    w("Whose", "ഹൂസ്", "ആരുടെ", "🎒", "Whose bag is this?", "ഇത് ആരുടെ ബാഗാണ്?"),
    w("How much", "ഹൗ മച്ച്", "എത്ര (വില / അളവ്)", "💰", "How much is this?", "ഇതിന് എത്രയാണ് വില?"),
    w("How many", "ഹൗ മെനി", "എത്ര എണ്ണം", "🔢", "How many children are there?", "എത്ര കുട്ടികളുണ്ട്?"),
]

level1 = {
    "id": 1, "title": "Level 1", "titleMl": "അടിസ്ഥാനം",
    "subtitle": "ആശംസകൾ, സ്വയം പരിചയപ്പെടുത്തൽ, ചെറിയ വാക്യങ്ങൾ",
    "color": "#1E88E5",
    "lessons": [
        lesson("l1_greetings", "Greetings", "ആശംസകൾ", "cards", "👋", greetings,
               intro="ആളുകളെ കാണുമ്പോഴും പിരിയുമ്പോഴും പറയുന്ന വാക്കുകൾ. ഇവ ദിവസവും ഉപയോഗിച്ചാൽ ഇംഗ്ലീഷ് സംസാരം എളുപ്പമാകും."),
        lesson("l1_introduce", "Introduce Yourself", "സ്വയം പരിചയപ്പെടുത്താം", "cards", "🙋", introduce,
               intro="പുതിയ ഒരാളെ പരിചയപ്പെടുമ്പോൾ ചോദിക്കുന്ന ചോദ്യങ്ങളും ഉത്തരങ്ങളും. 'Anu', 'Kerala' എന്നിവയ്ക്ക് പകരം നിങ്ങളുടെ പേരും സ്ഥലവും ചേർത്ത് പറഞ്ഞു നോക്കൂ."),
        lesson("l1_verbs", "Action Words", "ചെയ്യുന്ന കാര്യങ്ങൾ (Verbs)", "cards", "🏃", verbs,
               intro="ഒരു പ്രവൃത്തി കാണിക്കുന്ന വാക്കുകളാണ് Verbs (ക്രിയകൾ). ഓരോ verb-ഉം ഒരു ചെറിയ വാക്യത്തിൽ പഠിക്കാം."),
        lesson("l1_pronouns", "I, You, He, She…", "ഞാൻ, നീ, അവൻ, അവൾ… (Pronouns)", "grammar", "👤", pronouns,
               intro="ആളുകളുടെയോ സാധനങ്ങളുടെയോ പേരിന് പകരം ഉപയോഗിക്കുന്ന വാക്കുകളാണ് Pronouns (സർവ്വനാമങ്ങൾ). ഉദാ: 'Ravi is my friend. He is kind.' – ഇവിടെ Ravi എന്ന് വീണ്ടും പറയാതെ He എന്ന് പറയുന്നു.",
               tips=["He – ഒരു പുരുഷൻ / ആൺകുട്ടി", "She – ഒരു സ്ത്രീ / പെൺകുട്ടി", "It – മൃഗം, സാധനം", "You – ഒരാളോ പലരോ ആകാം (നീ / നിങ്ങൾ)", "This / These – അടുത്ത്, That / Those – ദൂരെ"]),
        lesson("l1_am_is_are", "am / is / are", "am, is, are – എപ്പോൾ ഏത്?", "grammar", "🧩", am_is_are,
               intro="'ആകുന്നു', 'ഉണ്ട്' എന്ന അർത്ഥത്തിൽ ഇംഗ്ലീഷിൽ am, is, are ഉപയോഗിക്കുന്നു. ആരെ കുറിച്ചാണ് പറയുന്നത് എന്നതിനനുസരിച്ച് ഇവ മാറും.",
               tips=["I → am (I am happy)", "He / She / It / ഒരാൾ / ഒരു സാധനം → is", "You / We / They / പലർ → are", "ചോദ്യം: am/is/are മുന്നിൽ വെക്കുക – You are hungry → Are you hungry?", "ഇല്ല എന്ന് പറയാൻ not ചേർക്കുക – I am not tired."]),
        lesson("l1_days", "Days & Time Words", "ദിവസങ്ങളും സമയവും", "cards", "📅", days),
        lesson("l1_questions", "Question Words", "ചോദ്യ വാക്കുകൾ (WH Words)", "grammar", "❓", questions,
               intro="ചോദ്യം ചോദിക്കാൻ ഉപയോഗിക്കുന്ന വാക്കുകൾ. ഇവ മിക്കവാറും W, H എന്നീ അക്ഷരങ്ങൾ കൊണ്ടാണ് തുടങ്ങുന്നത്, അതുകൊണ്ട് 'WH words' എന്ന് പറയുന്നു. ഇവ വാക്യത്തിന്റെ തുടക്കത്തിൽ വരും.",
               tips=["How much – എണ്ണാൻ പറ്റാത്തവ / വില (How much water? How much money?)", "How many – എണ്ണാൻ പറ്റുന്നവ (How many books?)"]),
    ],
}

# =====================================================================
# LEVEL 2 – ദിവസവും സംസാരിക്കാം
# =====================================================================
prep_place = [
    w("in", "ഇൻ", "ഉള്ളിൽ / അകത്ത്", "📦", "The cat is in the box.", "പൂച്ച പെട്ടിയുടെ ഉള്ളിലാണ്."),
    w("on", "ഓൺ", "മുകളിൽ (തൊട്ടുകൊണ്ട്)", "📚", "The book is on the table.", "പുസ്തകം മേശയുടെ മുകളിലാണ്."),
    w("under", "അണ്ടർ", "അടിയിൽ / കീഴെ", "⚽", "The ball is under the chair.", "പന്ത് കസേരയുടെ അടിയിലാണ്."),
    w("at", "ആറ്റ്", "-ൽ (ഒരു കൃത്യമായ സ്ഥലത്ത്)", "🚏", "I am at the bus stop.", "ഞാൻ ബസ് സ്റ്റോപ്പിലാണ്."),
    w("near", "നിയർ", "അടുത്ത്", "🛕", "My house is near the temple.", "എന്റെ വീട് അമ്പലത്തിന്റെ അടുത്താണ്."),
    w("next to", "നെക്സ്റ്റ് ടു", "തൊട്ടടുത്ത്", "🪑", "Sit next to me.", "എന്റെ തൊട്ടടുത്ത് ഇരിക്കൂ."),
    w("behind", "ബിഹൈൻഡ്", "പുറകിൽ", "🚗", "The car is behind the house.", "കാർ വീടിന്റെ പുറകിലാണ്."),
    w("in front of", "ഇൻ ഫ്രണ്ട് ഓഫ്", "മുന്നിൽ", "🏫", "The bus stopped in front of the school.", "ബസ് സ്കൂളിന്റെ മുന്നിൽ നിർത്തി."),
    w("between", "ബിറ്റ്വീൻ", "ഇടയിൽ (രണ്ടെണ്ണത്തിന്)", "🏦", "The bank is between the hospital and the school.", "ബാങ്ക് ആശുപത്രിയുടെയും സ്കൂളിന്റെയും ഇടയിലാണ്."),
    w("above", "അബവ്", "മുകളിൽ (തൊടാതെ)", "🌀", "The fan is above the bed.", "ഫാൻ കട്ടിലിന് മുകളിലാണ്."),
    w("below", "ബിലോ", "താഴെ (തൊടാതെ)", "✏️", "Write your name below the line.", "വരയുടെ താഴെ നിന്റെ പേര് എഴുതൂ."),
    w("inside", "ഇൻസൈഡ്", "അകത്ത്", "🏠", "Come inside.", "അകത്തേക്ക് വരൂ."),
    w("outside", "ഔട്ട്സൈഡ്", "പുറത്ത്", "🌳", "The children are playing outside.", "കുട്ടികൾ പുറത്ത് കളിക്കുകയാണ്."),
    w("opposite", "ഓപ്പസിറ്റ്", "എതിർവശത്ത്", "⛪", "The shop is opposite the church.", "കട പള്ളിയുടെ എതിർവശത്താണ്."),
]

prep_time = [
    w("at", "ആറ്റ്", "-ന് (കൃത്യ സമയം)", "🕘", "The class starts at 9 o'clock.", "ക്ലാസ്സ് 9 മണിക്ക് തുടങ്ങും."),
    w("on", "ഓൺ", "-ന് (ദിവസം / തീയതി)", "📅", "We have a holiday on Sunday.", "ഞായറാഴ്ച ഞങ്ങൾക്ക് അവധിയാണ്."),
    w("in", "ഇൻ", "-ൽ (മാസം / വർഷം)", "🗓️", "My birthday is in May.", "എന്റെ പിറന്നാൾ മെയ് മാസത്തിലാണ്."),
    w("in the morning", "ഇൻ ദ മോർണിംഗ്", "രാവിലെ", "🌅", "I drink tea in the morning.", "ഞാൻ രാവിലെ ചായ കുടിക്കും."),
    w("at night", "ആറ്റ് നൈറ്റ്", "രാത്രിയിൽ", "🌙", "I read at night.", "ഞാൻ രാത്രിയിൽ വായിക്കും."),
    w("before", "ബിഫോർ", "മുമ്പ്", "⏮️", "Wash your hands before eating.", "കഴിക്കുന്നതിന് മുമ്പ് കൈ കഴുകൂ."),
    w("after", "ആഫ്റ്റർ", "ശേഷം / കഴിഞ്ഞ്", "⏭️", "Let's play after school.", "സ്കൂൾ കഴിഞ്ഞ് നമുക്ക് കളിക്കാം."),
    w("for", "ഫോർ", "(എത്ര) നേരത്തേക്ക്", "⏳", "I waited for two hours.", "ഞാൻ രണ്ട് മണിക്കൂർ കാത്തിരുന്നു."),
    w("since", "സിൻസ്", "മുതൽ (തുടങ്ങിയ സമയം)", "🌧️", "It has been raining since morning.", "രാവിലെ മുതൽ മഴ പെയ്യുകയാണ്."),
    w("until", "അൺടിൽ", "വരെ", "🏪", "The shop is open until 9 PM.", "കട രാത്രി 9 മണി വരെ തുറന്നിരിക്കും."),
    w("during", "ഡ്യൂറിംഗ്", "നടക്കുന്ന സമയത്ത്", "🤫", "Don't talk during the class.", "ക്ലാസ്സ് നടക്കുമ്പോൾ സംസാരിക്കരുത്."),
    w("by", "ബൈ", "-നുള്ളിൽ (അതിന് മുമ്പ്)", "✅", "Finish the work by Friday.", "വെള്ളിയാഴ്ചയ്ക്കുള്ളിൽ ജോലി തീർക്കണം."),
]

prep_move = [
    w("to", "ടു", "-ലേക്ക്", "➡️", "I am going to the market.", "ഞാൻ ചന്തയിലേക്ക് പോവുകയാണ്."),
    w("from", "ഫ്രം", "-ൽ നിന്ന്", "⬅️", "He came from Kochi.", "അവൻ കൊച്ചിയിൽ നിന്ന് വന്നു."),
    w("into", "ഇൻടു", "-ന്റെ ഉള്ളിലേക്ക്", "🐸", "The frog jumped into the pond.", "തവള കുളത്തിലേക്ക് ചാടി."),
    w("out of", "ഔട്ട് ഓഫ്", "-ൽ നിന്ന് പുറത്തേക്ക്", "👜", "Take the clothes out of the bag.", "ബാഗിൽ നിന്ന് തുണികൾ പുറത്തെടുക്കൂ."),
    w("up", "അപ്പ്", "മുകളിലേക്ക്", "⬆️", "Climb up the stairs.", "പടികൾ കയറി മുകളിലേക്ക് പോകൂ."),
    w("down", "ഡൗൺ", "താഴേക്ക്", "⬇️", "Come down slowly.", "പതുക്കെ താഴേക്ക് ഇറങ്ങി വരൂ."),
    w("across", "അക്രോസ്", "കുറുകെ / അപ്പുറത്തേക്ക്", "🚸", "Walk across the road carefully.", "ശ്രദ്ധിച്ച് റോഡ് മുറിച്ചുകടക്കൂ."),
    w("through", "ത്രൂ", "-ലൂടെ", "🚇", "The train goes through a tunnel.", "ട്രെയിൻ ഒരു തുരങ്കത്തിലൂടെ പോകുന്നു."),
    w("along", "അലോംഗ്", "-ന്റെ അരികിലൂടെ", "🏖️", "We walked along the beach.", "ഞങ്ങൾ കടൽത്തീരത്തുകൂടി നടന്നു."),
    w("towards", "ടുവേർഡ്സ്", "-ന്റെ നേരെ", "🐕", "The dog ran towards me.", "നായ എന്റെ നേരെ ഓടി വന്നു."),
    w("with", "വിത്ത്", "കൂടെ / കൊണ്ട്", "👫", "I went with my friend.", "ഞാൻ എന്റെ കൂട്ടുകാരന്റെ കൂടെ പോയി."),
    w("without", "വിത്തൗട്ട്", "ഇല്ലാതെ", "☂️", "Don't go out without an umbrella.", "കുടയില്ലാതെ പുറത്ത് പോകരുത്."),
    w("by", "ബൈ", "(വാഹനം) വഴി", "🚌", "I go to work by bus.", "ഞാൻ ബസ്സിലാണ് ജോലിക്ക് പോകുന്നത്."),
    w("about", "എബൗട്ട്", "-നെ കുറിച്ച്", "💬", "Tell me about your family.", "നിന്റെ കുടുംബത്തെ കുറിച്ച് പറയൂ."),
    w("for", "ഫോർ", "-ന് വേണ്ടി", "🎁", "This gift is for you.", "ഈ സമ്മാനം നിനക്ക് വേണ്ടിയാണ്."),
    w("of", "ഓഫ്", "-ന്റെ / -ന്റെ ഒരു", "☕", "A cup of tea, please.", "ഒരു കപ്പ് ചായ തരൂ."),
]

useful = [
    w("Can you help me?", "ക്യാൻ യൂ ഹെൽപ്പ് മീ?", "എന്നെ ഒന്ന് സഹായിക്കാമോ?", "🆘"),
    w("I don't understand.", "ഐ ഡോണ്ട് അണ്ടർസ്റ്റാൻഡ്", "എനിക്ക് മനസ്സിലായില്ല.", "😕"),
    w("Please speak slowly.", "പ്ലീസ് സ്പീക്ക് സ്ലോലി", "ദയവായി പതുക്കെ സംസാരിക്കൂ.", "🐢"),
    w("Can you say that again?", "ക്യാൻ യൂ സേ ദാറ്റ് എഗെയ്ൻ?", "ഒന്നുകൂടി പറയാമോ?", "🔁"),
    w("What does this mean?", "വാട്ട് ഡസ് ദിസ് മീൻ?", "ഇതിന്റെ അർത്ഥം എന്താണ്?", "📖"),
    w("I am hungry.", "ഐ ആം ഹംഗ്രി", "എനിക്ക് വിശക്കുന്നു.", "🍛"),
    w("I am thirsty.", "ഐ ആം തേർസ്റ്റി", "എനിക്ക് ദാഹിക്കുന്നു.", "💧"),
    w("I am tired.", "ഐ ആം ടയേർഡ്", "എനിക്ക് ക്ഷീണമാണ്.", "😩"),
    w("I am not feeling well.", "ഐ ആം നോട്ട് ഫീലിംഗ് വെൽ", "എനിക്ക് സുഖമില്ല.", "🤒"),
    w("Wait a minute.", "വെയ്റ്റ് എ മിനിറ്റ്", "ഒരു മിനിറ്റ് നിൽക്കൂ.", "✋"),
    w("No problem.", "നോ പ്രോബ്ലം", "കുഴപ്പമില്ല.", "👌"),
    w("I am coming.", "ഐ ആം കമിംഗ്", "ഞാൻ വരുന്നു.", "🏃"),
    w("Let's go.", "ലെറ്റ്സ് ഗോ", "നമുക്ക് പോകാം.", "🚶‍♀️"),
    w("Where is the toilet?", "വേർ ഈസ് ദ ടോയ്‌ലറ്റ്?", "ടോയ്‌ലറ്റ് എവിടെയാണ്?", "🚻"),
    w("What time is it?", "വാട്ട് ടൈം ഈസ് ഇറ്റ്?", "സമയം എത്രയായി?", "⌚"),
    w("Sorry, I am late.", "സോറി, ഐ ആം ലേറ്റ്", "ക്ഷമിക്കണം, ഞാൻ വൈകി.", "⏰"),
]

conv_home = [
    c("Amma", "Good morning, Anu. Wake up!", "സുപ്രഭാതം അനു. എഴുന്നേൽക്കൂ!"),
    c("Anu", "Good morning, Amma. What time is it?", "സുപ്രഭാതം അമ്മേ. സമയം എത്രയായി?"),
    c("Amma", "It is seven o'clock. You are late.", "ഏഴു മണിയായി. നീ വൈകി."),
    c("Anu", "Oh no! I will get ready quickly.", "അയ്യോ! ഞാൻ വേഗം റെഡിയാകാം."),
    c("Amma", "Brush your teeth and take a bath.", "പല്ല് തേച്ച് കുളിക്കൂ."),
    c("Anu", "Okay. What is for breakfast?", "ശരി. പ്രാതലിന് എന്താണ്?"),
    c("Amma", "Puttu and kadala curry.", "പുട്ടും കടലക്കറിയും."),
    c("Anu", "Wow, my favourite!", "ഹായ്, എനിക്ക് ഏറ്റവും ഇഷ്ടമുള്ളത്!"),
    c("Amma", "Don't forget your lunch box.", "ചോറ്റുപാത്രം എടുക്കാൻ മറക്കരുത്."),
    c("Anu", "I won't. Bye, Amma!", "ഇല്ല, മറക്കില്ല. പോട്ടെ അമ്മേ!"),
    c("Amma", "Bye. Take care.", "ശരി. ശ്രദ്ധിച്ച് പോണേ."),
]

conv_shop = [
    c("Customer", "Good morning. Do you have fresh tomatoes?", "സുപ്രഭാതം. നല്ല ഫ്രഷ് തക്കാളി ഉണ്ടോ?"),
    c("Shopkeeper", "Yes, sir. They are very fresh.", "ഉണ്ട് സാർ. നല്ല ഫ്രഷ് ആണ്."),
    c("Customer", "How much is one kilo?", "ഒരു കിലോയ്ക്ക് എത്രയാണ്?"),
    c("Shopkeeper", "Forty rupees a kilo.", "കിലോയ്ക്ക് നാൽപ്പത് രൂപ."),
    c("Customer", "Give me one kilo, please.", "ഒരു കിലോ തരൂ."),
    c("Shopkeeper", "Anything else?", "വേറെ എന്തെങ്കിലും വേണോ?"),
    c("Customer", "Yes. Half a kilo of onions and some green chillies.", "വേണം. അര കിലോ സവാളയും കുറച്ച് പച്ചമുളകും."),
    c("Shopkeeper", "Here you are.", "ഇതാ."),
    c("Customer", "How much is the total?", "ആകെ എത്രയായി?"),
    c("Shopkeeper", "Seventy rupees.", "എഴുപത് രൂപ."),
    c("Customer", "Here is a hundred rupees.", "ഇതാ നൂറ് രൂപ."),
    c("Shopkeeper", "Here is your change, thirty rupees. Thank you!", "ഇതാ ബാക്കി, മുപ്പത് രൂപ. നന്ദി!"),
]

conv_bus = [
    c("Ravi", "Excuse me, does this bus go to Kollam?", "ക്ഷമിക്കണം, ഈ ബസ് കൊല്ലത്തേക്ക് പോകുമോ?"),
    c("Conductor", "Yes, it does. Get in quickly.", "പോകും. വേഗം കയറൂ."),
    c("Ravi", "One ticket to Kollam, please.", "കൊല്ലത്തേക്ക് ഒരു ടിക്കറ്റ്."),
    c("Conductor", "That's eighty rupees.", "എൺപത് രൂപ."),
    c("Ravi", "Here you are. How long will it take?", "ഇതാ. എത്ര സമയം എടുക്കും?"),
    c("Conductor", "About one and a half hours.", "ഏകദേശം ഒന്നര മണിക്കൂർ."),
    c("Ravi", "Can you tell me when we reach Kollam?", "കൊല്ലം എത്തുമ്പോൾ ഒന്ന് പറയാമോ?"),
    c("Conductor", "Sure. Please sit down.", "തീർച്ചയായും. ഇരുന്നോളൂ."),
    c("Ravi", "Thank you very much.", "വളരെ നന്ദി."),
    c("Conductor", "Kollam! Kollam! Get down here.", "കൊല്ലം! കൊല്ലം! ഇവിടെ ഇറങ്ങിക്കോളൂ."),
]

conv_doctor = [
    c("Doctor", "Good morning. Please sit down. What is the problem?", "സുപ്രഭാതം. ഇരിക്കൂ. എന്താണ് പ്രശ്നം?"),
    c("Patient", "Doctor, I have a fever and a headache.", "ഡോക്ടർ, എനിക്ക് പനിയും തലവേദനയും ഉണ്ട്."),
    c("Doctor", "Since when?", "എപ്പോൾ മുതൽ?"),
    c("Patient", "Since last night.", "ഇന്നലെ രാത്രി മുതൽ."),
    c("Doctor", "Do you have a cough or cold?", "ചുമയോ ജലദോഷമോ ഉണ്ടോ?"),
    c("Patient", "Yes, I have a little cough.", "ഉണ്ട്, ചെറിയ ചുമയുണ്ട്."),
    c("Doctor", "Let me check. Open your mouth.", "ഞാൻ നോക്കട്ടെ. വായ തുറക്കൂ."),
    c("Doctor", "It is a viral fever. Don't worry.", "ഇത് വൈറൽ പനിയാണ്. പേടിക്കേണ്ട."),
    c("Patient", "Do I need to take medicine?", "മരുന്ന് കഴിക്കണോ?"),
    c("Doctor", "Yes. Take these tablets after food, three times a day.", "വേണം. ഈ ഗുളികകൾ ഭക്ഷണത്തിന് ശേഷം ദിവസം മൂന്നു നേരം കഴിക്കൂ."),
    c("Patient", "Okay, doctor. Thank you.", "ശരി ഡോക്ടർ. നന്ദി."),
    c("Doctor", "Drink plenty of water and take rest.", "ധാരാളം വെള്ളം കുടിക്കൂ, വിശ്രമിക്കൂ."),
]

conv_phone = [
    c("Arjun", "Hello, who is speaking?", "ഹലോ, ആരാണ് സംസാരിക്കുന്നത്?"),
    c("Meera", "Hi Arjun, this is Meera.", "ഹായ് അർജുൻ, ഇത് മീരയാണ്."),
    c("Arjun", "Oh, hi Meera! How are you?", "ഓ, ഹായ് മീര! സുഖമാണോ?"),
    c("Meera", "I am fine. Are you free this evening?", "സുഖമാണ്. ഇന്ന് വൈകുന്നേരം നീ ഫ്രീ ആണോ?"),
    c("Arjun", "Yes, I am free after five. Why?", "അതെ, അഞ്ചു മണി കഴിഞ്ഞാൽ ഫ്രീയാണ്. എന്താ?"),
    c("Meera", "Let's go to the beach.", "നമുക്ക് ബീച്ചിൽ പോകാം."),
    c("Arjun", "Good idea! Where shall we meet?", "നല്ല ഐഡിയ! നമ്മൾ എവിടെ വെച്ച് കാണും?"),
    c("Meera", "Let's meet at the bus stand at six.", "ആറു മണിക്ക് ബസ് സ്റ്റാൻഡിൽ വെച്ച് കാണാം."),
    c("Arjun", "Okay. I will be there.", "ശരി. ഞാൻ അവിടെ ഉണ്ടാകും."),
    c("Meera", "Please don't be late.", "വൈകരുതേ."),
    c("Arjun", "Sorry, I can't hear you. The signal is weak.", "ക്ഷമിക്കണം, നീ പറയുന്നത് കേൾക്കുന്നില്ല. സിഗ്നൽ കുറവാണ്."),
    c("Meera", "I said, don't be late! See you.", "വൈകരുത് എന്ന് പറഞ്ഞതാ! പിന്നെ കാണാം."),
]

level2 = {
    "id": 2, "title": "Level 2", "titleMl": "ദിവസവും സംസാരിക്കാം",
    "subtitle": "Prepositions-ഉം വീട്, കട, ബസ്, ആശുപത്രി, ഫോൺ സംഭാഷണങ്ങളും",
    "color": "#43A047",
    "lessons": [
        lesson("l2_prep_place", "Prepositions of Place", "സ്ഥലം കാണിക്കുന്ന Prepositions", "grammar", "📦", prep_place,
               intro="ഒരു വസ്തു എവിടെയാണ് എന്ന് പറയാൻ ഉപയോഗിക്കുന്ന ചെറിയ വാക്കുകളാണ് Prepositions. മലയാളത്തിൽ ഇവ വാക്കിന്റെ അവസാനം ചേരുന്നു (പെട്ടി-യിൽ, മേശ-യുടെ മുകളിൽ). ഇംഗ്ലീഷിൽ ഇവ വാക്കിന് മുന്നിൽ വരും (in the box, on the table).",
               tips=["in – ഉള്ളിൽ, on – മുകളിൽ തൊട്ട്, above – മുകളിൽ തൊടാതെ", "പട്ടണം, സംസ്ഥാനം, രാജ്യം → in (in Kochi, in India)", "ഒരു കൃത്യമായ സ്ഥലം → at (at home, at the bus stop)", "between – രണ്ടെണ്ണത്തിന്റെ ഇടയിൽ"]),
        lesson("l2_prep_time", "Prepositions of Time", "സമയം കാണിക്കുന്ന Prepositions", "grammar", "⏰", prep_time,
               intro="സമയം പറയുമ്പോൾ at, on, in എന്നിവയാണ് ഏറ്റവും കൂടുതൽ ഉപയോഗിക്കുന്നത്. ഓർക്കാൻ എളുപ്പവഴി: ചെറിയ സമയം → at, ദിവസം → on, വലിയ സമയം → in.",
               tips=["at – കൃത്യ സമയം: at 7 o'clock, at night", "on – ദിവസം, തീയതി: on Monday, on 15th August", "in – മാസം, വർഷം, ദിവസത്തിന്റെ ഭാഗം: in May, in 2025, in the morning", "for – എത്ര നേരം (for two hours), since – എന്ന് മുതൽ (since Monday)"]),
        lesson("l2_prep_move", "Prepositions of Movement & More", "ചലനം കാണിക്കുന്നവയും മറ്റുള്ളവയും", "grammar", "🚶", prep_move,
               intro="ഒരിടത്ത് നിന്ന് മറ്റൊരിടത്തേക്ക് നീങ്ങുന്നതിനെ കുറിച്ച് പറയാനും 'കൂടെ', 'കൊണ്ട്', 'വേണ്ടി' പോലുള്ള അർത്ഥങ്ങൾക്കും ഈ prepositions ഉപയോഗിക്കുന്നു.",
               tips=["to – -ലേക്ക് (go to school)", "from – -ൽ നിന്ന് (from Kochi)", "with – കൂടെ / കൊണ്ട് (with my friend, with a pen)", "by – വാഹനം: by bus, by train (നടന്ന് പോകുമ്പോൾ on foot)"]),
        lesson("l2_useful", "Useful Daily Sentences", "ദിവസവും വേണ്ട വാക്യങ്ങൾ", "cards", "💬", useful,
               intro="എവിടെയും ഏത് സമയത്തും ഉപയോഗിക്കാവുന്ന ചെറിയ വാക്യങ്ങൾ. ഇവ മനഃപാഠമാക്കിയാൽ ഇംഗ്ലീഷ് സംസാരിക്കാനുള്ള പേടി മാറും."),
        lesson("l2_conv_home", "At Home in the Morning", "രാവിലെ വീട്ടിൽ", "conversation", "🏠", conv_home,
               intro="രാവിലെ അമ്മയും മകൾ അനുവും തമ്മിലുള്ള സംസാരം. ഓരോ വരിയിലും തൊട്ടാൽ ശബ്ദം കേൾക്കാം."),
        lesson("l2_conv_shop", "At the Vegetable Shop", "പച്ചക്കറിക്കടയിൽ", "conversation", "🥬", conv_shop,
               intro="കടയിൽ സാധനങ്ങൾ വാങ്ങുമ്പോൾ ഉപയോഗിക്കുന്ന ഇംഗ്ലീഷ്: വില ചോദിക്കൽ, അളവ് പറയൽ, ബാക്കി വാങ്ങൽ."),
        lesson("l2_conv_bus", "In the Bus", "ബസ് യാത്രയിൽ", "conversation", "🚌", conv_bus,
               intro="രവി ബസ്സിൽ കയറി കണ്ടക്ടറോട് സംസാരിക്കുന്നു."),
        lesson("l2_conv_doctor", "At the Doctor's", "ഡോക്ടറുടെ അടുത്ത്", "conversation", "🏥", conv_doctor,
               intro="ആശുപത്രിയിൽ ഡോക്ടറോട് അസുഖ വിവരങ്ങൾ പറയുന്നത് എങ്ങനെ എന്ന് പഠിക്കാം."),
        lesson("l2_conv_phone", "On the Phone", "ഫോണിൽ സംസാരിക്കുമ്പോൾ", "conversation", "📞", conv_phone,
               intro="അർജുനും മീരയും ഫോണിൽ ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നു."),
    ],
}

# =====================================================================
# LEVEL 3 – ആത്മവിശ്വാസത്തോടെ
# =====================================================================
present = [
    w("I drink tea every morning.", "", "ഞാൻ എല്ലാ ദിവസവും രാവിലെ ചായ കുടിക്കും.", "☕"),
    w("She goes to office by bus.", "", "അവൾ ബസ്സിലാണ് ഓഫീസിൽ പോകുന്നത്.", "🚌"),
    w("He works in a bank.", "", "അദ്ദേഹം ഒരു ബാങ്കിൽ ജോലി ചെയ്യുന്നു.", "🏦"),
    w("We don't watch TV at night.", "", "ഞങ്ങൾ രാത്രി ടിവി കാണാറില്ല.", "📺"),
    w("Do you speak English?", "", "നിങ്ങൾ ഇംഗ്ലീഷ് സംസാരിക്കുമോ?", "🗣️"),
    w("Does he live here?", "", "അവൻ ഇവിടെയാണോ താമസിക്കുന്നത്?", "🏠"),
    w("I am cooking now.", "", "ഞാൻ ഇപ്പോൾ പാചകം ചെയ്യുകയാണ്.", "🍳"),
    w("The children are playing in the yard.", "", "കുട്ടികൾ മുറ്റത്ത് കളിക്കുകയാണ്.", "⚽"),
    w("It is raining outside.", "", "പുറത്ത് മഴ പെയ്യുകയാണ്.", "🌧️"),
    w("What are you doing?", "", "നീ എന്ത് ചെയ്യുകയാണ്?", "🤔"),
    w("I am not watching TV.", "", "ഞാൻ ടിവി കാണുന്നില്ല.", "🚫"),
]

past = [
    w("I walked to the temple yesterday.", "", "ഞാൻ ഇന്നലെ അമ്പലത്തിലേക്ക് നടന്നു പോയി.", "🛕"),
    w("She cooked fish curry.", "", "അവൾ മീൻകറി ഉണ്ടാക്കി.", "🐟"),
    w("We went to Munnar last week.", "", "ഞങ്ങൾ കഴിഞ്ഞ ആഴ്ച മൂന്നാറിൽ പോയി.", "⛰️"),
    w("He ate two dosas.", "", "അവൻ രണ്ട് ദോശ കഴിച്ചു.", "🥞"),
    w("I saw an elephant.", "", "ഞാൻ ഒരു ആനയെ കണ്ടു.", "🐘"),
    w("They came home late.", "", "അവർ വൈകിയാണ് വീട്ടിൽ വന്നത്.", "🌃"),
    w("I was tired yesterday.", "", "ഇന്നലെ എനിക്ക് ക്ഷീണമായിരുന്നു.", "😩"),
    w("They were at the wedding.", "", "അവർ കല്യാണത്തിന് ഉണ്ടായിരുന്നു.", "💒"),
    w("Did you call me?", "", "നീ എന്നെ വിളിച്ചോ?", "📞"),
    w("I didn't sleep well.", "", "എനിക്ക് നന്നായി ഉറങ്ങാൻ കഴിഞ്ഞില്ല.", "😴"),
    w("What did you buy?", "", "നീ എന്താണ് വാങ്ങിയത്?", "🛍️"),
]

future = [
    w("I will call you tonight.", "", "ഞാൻ ഇന്ന് രാത്രി നിന്നെ വിളിക്കാം.", "📞"),
    w("It will rain tomorrow.", "", "നാളെ മഴ പെയ്യും.", "🌧️"),
    w("Will you help me?", "", "നീ എന്നെ സഹായിക്കുമോ?", "🤝"),
    w("I won't be late.", "", "ഞാൻ വൈകില്ല.", "⏰"),
    w("We are going to visit our grandparents.", "", "ഞങ്ങൾ അപ്പൂപ്പനെയും അമ്മൂമ്മയെയും കാണാൻ പോകുന്നു.", "👴"),
    w("She is going to start a new job.", "", "അവൾ ഒരു പുതിയ ജോലിയിൽ ചേരാൻ പോകുന്നു.", "💼"),
    w("What are you going to do?", "", "നീ എന്ത് ചെയ്യാൻ പോകുന്നു?", "🤔"),
    w("I will learn English.", "", "ഞാൻ ഇംഗ്ലീഷ് പഠിക്കും.", "📘"),
    w("The train will arrive at 10 AM.", "", "ട്രെയിൻ രാവിലെ 10 മണിക്ക് എത്തും.", "🚆"),
    w("I think he will win.", "", "അവൻ ജയിക്കും എന്ന് ഞാൻ കരുതുന്നു.", "🏆"),
]

modals = [
    w("I can swim.", "", "എനിക്ക് നീന്താൻ അറിയാം.", "🏊"),
    w("Can you drive a car?", "", "നിനക്ക് കാർ ഓടിക്കാൻ അറിയാമോ?", "🚗"),
    w("I can't hear you.", "", "നീ പറയുന്നത് എനിക്ക് കേൾക്കാൻ പറ്റുന്നില്ല.", "🙉"),
    w("Could you open the window?", "", "ജനൽ ഒന്ന് തുറക്കാമോ?", "🪟"),
    w("You should drink more water.", "", "നീ കൂടുതൽ വെള്ളം കുടിക്കണം.", "💧"),
    w("You shouldn't eat too much sugar.", "", "നീ ഒരുപാട് പഞ്ചസാര കഴിക്കരുത്.", "🍬"),
    w("You must wear a helmet.", "", "നിർബന്ധമായും ഹെൽമെറ്റ് ധരിക്കണം.", "⛑️"),
    w("We must not waste water.", "", "നമ്മൾ വെള്ളം പാഴാക്കരുത്.", "🚰"),
    w("May I come in?", "", "ഞാൻ അകത്തേക്ക് വന്നോട്ടെ?", "🚪"),
    w("It may rain today.", "", "ഇന്ന് മഴ പെയ്തേക്കാം.", "🌦️"),
    w("I have to go now.", "", "എനിക്ക് ഇപ്പോൾ പോകണം.", "🏃"),
]

polite = [
    w("Could you please help me?", "", "ദയവായി എന്നെ ഒന്ന് സഹായിക്കാമോ?", "🙏"),
    w("Would you like some tea?", "", "നിങ്ങൾക്ക് കുറച്ച് ചായ വേണോ?", "☕"),
    w("I would like a glass of water.", "", "എനിക്ക് ഒരു ഗ്ലാസ് വെള്ളം വേണം.", "🥛"),
    w("Would you mind closing the door?", "", "വിരോധമില്ലെങ്കിൽ വാതിൽ ഒന്ന് അടയ്ക്കാമോ?", "🚪"),
    w("May I use your phone?", "", "നിങ്ങളുടെ ഫോൺ ഒന്ന് ഉപയോഗിച്ചോട്ടെ?", "📱"),
    w("Sorry to disturb you.", "", "ശല്യപ്പെടുത്തിയതിൽ ക്ഷമിക്കണം.", "😅"),
    w("Thank you for your help.", "", "സഹായിച്ചതിന് നന്ദി.", "🤝"),
    w("Sorry, I didn't get you.", "", "ക്ഷമിക്കണം, പറഞ്ഞത് മനസ്സിലായില്ല.", "😕"),
    w("After you.", "", "നിങ്ങൾ ആദ്യം പൊയ്ക്കോളൂ.", "🚶"),
    w("Have a nice day!", "", "നല്ല ഒരു ദിവസം ആശംസിക്കുന്നു!", "🌞"),
    w("Congratulations!", "", "അഭിനന്ദനങ്ങൾ!", "🎉"),
    w("Happy birthday!", "", "ജന്മദിനാശംസകൾ!", "🎂"),
]

conv_interview = [
    c("Interviewer", "Good morning. Please have a seat.", "സുപ്രഭാതം. ഇരിക്കൂ."),
    c("Rahul", "Good morning, sir. Thank you.", "സുപ്രഭാതം സാർ. നന്ദി."),
    c("Interviewer", "Tell me about yourself.", "നിങ്ങളെ കുറിച്ച് പറയൂ."),
    c("Rahul", "My name is Rahul. I have a degree in Commerce from Kerala University.", "എന്റെ പേര് രാഹുൽ. ഞാൻ കേരള യൂണിവേഴ്സിറ്റിയിൽ നിന്ന് കോമേഴ്സിൽ ബിരുദം നേടി."),
    c("Interviewer", "Do you have any work experience?", "നിങ്ങൾക്ക് ജോലി പരിചയം ഉണ്ടോ?"),
    c("Rahul", "Yes, I worked as an accountant for two years.", "ഉണ്ട്, ഞാൻ രണ്ടു വർഷം അക്കൗണ്ടന്റ് ആയി ജോലി ചെയ്തു."),
    c("Interviewer", "Why do you want to join our company?", "എന്തുകൊണ്ടാണ് ഞങ്ങളുടെ കമ്പനിയിൽ ചേരാൻ ആഗ്രഹിക്കുന്നത്?"),
    c("Rahul", "Your company is growing fast, and I want to learn and grow with it.", "നിങ്ങളുടെ കമ്പനി വേഗത്തിൽ വളരുകയാണ്. അതിനൊപ്പം പഠിക്കാനും വളരാനും ഞാൻ ആഗ്രഹിക്കുന്നു."),
    c("Interviewer", "What are your strengths?", "നിങ്ങളുടെ കഴിവുകൾ എന്തൊക്കെയാണ്?"),
    c("Rahul", "I am hardworking and honest, and I learn quickly.", "ഞാൻ കഠിനാധ്വാനിയും സത്യസന്ധനുമാണ്, വേഗത്തിൽ പഠിക്കുകയും ചെയ്യും."),
    c("Interviewer", "When can you join?", "എപ്പോൾ ജോയിൻ ചെയ്യാൻ കഴിയും?"),
    c("Rahul", "I can join from next Monday.", "അടുത്ത തിങ്കളാഴ്ച മുതൽ ജോയിൻ ചെയ്യാം."),
    c("Interviewer", "Good. We will inform you soon.", "നല്ലത്. ഞങ്ങൾ ഉടൻ അറിയിക്കാം."),
    c("Rahul", "Thank you for this opportunity, sir.", "ഈ അവസരത്തിന് നന്ദി സാർ."),
]

conv_bank = [
    c("Customer", "Excuse me, I want to open a savings account.", "ക്ഷമിക്കണം, എനിക്ക് ഒരു സേവിംഗ്സ് അക്കൗണ്ട് തുടങ്ങണം."),
    c("Bank Staff", "Sure. Please fill in this form.", "തീർച്ചയായും. ഈ ഫോം പൂരിപ്പിക്കൂ."),
    c("Customer", "What documents do I need?", "എന്തൊക്കെ രേഖകൾ വേണം?"),
    c("Bank Staff", "Your Aadhaar card, PAN card and two photos.", "ആധാർ കാർഡ്, പാൻ കാർഡ്, രണ്ട് ഫോട്ടോ."),
    c("Customer", "I have them with me.", "അവ എന്റെ കയ്യിലുണ്ട്."),
    c("Customer", "What is the minimum balance?", "മിനിമം ബാലൻസ് എത്രയാണ്?"),
    c("Bank Staff", "One thousand rupees.", "ആയിരം രൂപ."),
    c("Customer", "Can I get an ATM card?", "എനിക്ക് എടിഎം കാർഡ് കിട്ടുമോ?"),
    c("Bank Staff", "Yes, you will get it by post within a week.", "കിട്ടും, ഒരാഴ്ചയ്ക്കുള്ളിൽ പോസ്റ്റിൽ എത്തും."),
    c("Customer", "Where should I sign?", "ഞാൻ എവിടെയാണ് ഒപ്പിടേണ്ടത്?"),
    c("Bank Staff", "Please sign here and here.", "ഇവിടെയും ഇവിടെയും ഒപ്പിടൂ."),
    c("Customer", "Thank you for your help.", "സഹായത്തിന് നന്ദി."),
]

conv_restaurant = [
    c("Waiter", "Good evening. A table for how many?", "ശുഭ സായാഹ്നം. എത്ര പേർക്കുള്ള ടേബിൾ ആണ്?"),
    c("Customer", "A table for two, please.", "രണ്ടു പേർക്ക്."),
    c("Waiter", "This way, please. Here is the menu.", "ഇതുവഴി വരൂ. ഇതാ മെനു."),
    c("Customer", "What do you recommend?", "നിങ്ങൾ എന്താണ് നിർദ്ദേശിക്കുന്നത്?"),
    c("Waiter", "Our Kerala meals and fish fry are very popular.", "ഞങ്ങളുടെ കേരള ഊണും മീൻ വറുത്തതും വളരെ പ്രശസ്തമാണ്."),
    c("Customer", "We'll have two meals and one fish fry.", "രണ്ട് ഊണും ഒരു മീൻ വറുത്തതും തരൂ."),
    c("Waiter", "Anything to drink?", "കുടിക്കാൻ എന്തെങ്കിലും?"),
    c("Customer", "Two lime juices, please. Less sugar.", "രണ്ട് നാരങ്ങാവെള്ളം. പഞ്ചസാര കുറച്ച്."),
    c("Waiter", "Sure. It will take ten minutes.", "ശരി. പത്തു മിനിറ്റ് എടുക്കും."),
    c("Customer", "Excuse me, can we have the bill, please?", "ക്ഷമിക്കണം, ബിൽ തരാമോ?"),
    c("Waiter", "Here it is. You can pay by cash or UPI.", "ഇതാ. പണമായോ യുപിഐ വഴിയോ അടയ്ക്കാം."),
    c("Customer", "The food was delicious. Thank you!", "ഭക്ഷണം വളരെ രുചികരമായിരുന്നു. നന്ദി!"),
]

conv_directions = [
    c("Tourist", "Excuse me, how can I get to the railway station?", "ക്ഷമിക്കണം, റെയിൽവേ സ്റ്റേഷനിലേക്ക് എങ്ങനെ പോകാം?"),
    c("Local", "Go straight and take the second left.", "നേരെ പോയി രണ്ടാമത്തെ ഇടത്തേക്ക് തിരിയുക."),
    c("Tourist", "Is it far from here?", "ഇവിടെ നിന്ന് ദൂരമുണ്ടോ?"),
    c("Local", "No, it is about one kilometre.", "ഇല്ല, ഏകദേശം ഒരു കിലോമീറ്റർ."),
    c("Tourist", "Can I walk there?", "അവിടേക്ക് നടന്നു പോകാമോ?"),
    c("Local", "Yes, it will take about fifteen minutes.", "പറ്റും, ഏകദേശം പതിനഞ്ച് മിനിറ്റ് എടുക്കും."),
    c("Tourist", "Is there any landmark?", "എന്തെങ്കിലും അടയാളം ഉണ്ടോ?"),
    c("Local", "You will see a big hospital on your right. The station is opposite it.", "വലതുവശത്ത് ഒരു വലിയ ആശുപത്രി കാണാം. സ്റ്റേഷൻ അതിന്റെ എതിർവശത്താണ്."),
    c("Tourist", "Can I take an auto instead?", "അല്ലെങ്കിൽ ഓട്ടോ പിടിക്കാമോ?"),
    c("Local", "Yes, the auto stand is near the junction.", "പറ്റും, ഓട്ടോ സ്റ്റാൻഡ് ജംഗ്ഷന് അടുത്താണ്."),
    c("Tourist", "Thank you so much!", "വളരെ നന്ദി!"),
    c("Local", "You're welcome.", "സാരമില്ല."),
]

level3 = {
    "id": 3, "title": "Level 3", "titleMl": "ആത്മവിശ്വാസത്തോടെ",
    "subtitle": "Tenses, Modals, മര്യാദയുള്ള ഇംഗ്ലീഷ്, ജോലി – ബാങ്ക് – യാത്ര സംഭാഷണങ്ങൾ",
    "color": "#8E24AA",
    "lessons": [
        lesson("l3_present", "Present Tense", "ഇപ്പോഴത്തെ കാര്യങ്ങൾ (Present)", "grammar", "⏳", present,
               intro="സ്ഥിരമായി ചെയ്യുന്നതും ഇപ്പോൾ നടക്കുന്നതുമായ കാര്യങ്ങൾ പറയാൻ Present Tense. Simple Present – ശീലം / പതിവ് (I drink tea). Present Continuous – ഇപ്പോൾ നടന്നുകൊണ്ടിരിക്കുന്നത് (I am drinking tea).",
               tips=["He / She / It ആണെങ്കിൽ verb-ന് s / es ചേർക്കണം: He drinks, She goes", "ചോദ്യം: Do you…? / Does he…?", "ഇല്ല: I don't…, He doesn't…", "ഇപ്പോൾ നടക്കുന്നത്: am / is / are + verb-ing (I am reading)"]),
        lesson("l3_past", "Past Tense", "കഴിഞ്ഞുപോയ കാര്യങ്ങൾ (Past)", "grammar", "⏪", past,
               intro="കഴിഞ്ഞുപോയ കാര്യങ്ങൾ പറയാൻ Past Tense. മിക്ക verb-കളുടെയും അവസാനം -ed ചേർക്കും (walk → walked, cook → cooked). ചില verb-കൾക്ക് പ്രത്യേക രൂപമാണ് (go → went, eat → ate, see → saw, come → came).",
               tips=["am / is → was, are → were", "ചോദ്യം: Did you…? (Did you eat?)", "ഇല്ല: didn't + verb (I didn't go)", "did / didn't കഴിഞ്ഞാൽ verb സാധാരണ രൂപത്തിൽ: Did you go? (Did you went? എന്നല്ല)"]),
        lesson("l3_future", "Future: will / going to", "വരാനിരിക്കുന്ന കാര്യങ്ങൾ (Future)", "grammar", "⏩", future,
               intro="വരാനിരിക്കുന്ന കാര്യങ്ങൾ പറയാൻ will, going to എന്നിവ ഉപയോഗിക്കുന്നു. will – ഇപ്പോൾ എടുക്കുന്ന തീരുമാനം, വാഗ്ദാനം, ഊഹം. going to – നേരത്തെ തീരുമാനിച്ച പ്ലാൻ.",
               tips=["will + verb: I will call you.", "am / is / are + going to + verb: I am going to buy a car.", "will not = won't", "ചോദ്യം: Will you come?"]),
        lesson("l3_modals", "can, could, should, must, may", "Modals – കഴിവ്, അനുവാദം, ഉപദേശം", "grammar", "🔑", modals,
               intro="കഴിവ്, അനുവാദം, ഉപദേശം, നിർബന്ധം എന്നിവ പറയാൻ ഉപയോഗിക്കുന്ന സഹായ ക്രിയകളാണ് Modals. ഇവയ്ക്ക് ശേഷം verb സാധാരണ രൂപത്തിൽ വരും (can swim, must go).",
               tips=["can – കഴിയും / അറിയാം (കഴിവ്)", "could – മര്യാദയോടെ ചോദിക്കാൻ (Could you…?)", "should – ചെയ്യണം (ഉപദേശം)", "must – ചെയ്തേ പറ്റൂ (നിർബന്ധം)", "may – ആയേക്കാം / അനുവാദം ചോദിക്കാൻ (May I…?)", "have to – ചെയ്യേണ്ടതുണ്ട് (I have to go)"]),
        lesson("l3_polite", "Polite English", "മര്യാദയുള്ള ഇംഗ്ലീഷ്", "cards", "🤝", polite,
               intro="ഓഫീസിലും കടയിലും അപരിചിതരോടും സംസാരിക്കുമ്പോൾ മര്യാദയോടെ പറയാൻ ഉള്ള വാക്യങ്ങൾ. 'Give me' എന്നതിന് പകരം 'Could you please…' / 'I would like…' ഉപയോഗിക്കാം."),
        lesson("l3_conv_interview", "Job Interview", "ജോലി ഇന്റർവ്യൂ", "conversation", "💼", conv_interview,
               intro="രാഹുൽ ഒരു കമ്പനിയിൽ ഇന്റർവ്യൂവിന് പോകുന്നു. സാധാരണ ചോദിക്കുന്ന ചോദ്യങ്ങളും നല്ല ഉത്തരങ്ങളും."),
        lesson("l3_conv_bank", "At the Bank", "ബാങ്കിൽ", "conversation", "🏦", conv_bank,
               intro="ബാങ്കിൽ ഒരു പുതിയ അക്കൗണ്ട് തുടങ്ങുമ്പോൾ ഉള്ള സംസാരം."),
        lesson("l3_conv_restaurant", "At a Restaurant", "ഹോട്ടലിൽ", "conversation", "🍽️", conv_restaurant,
               intro="ഹോട്ടലിൽ ഭക്ഷണം ഓർഡർ ചെയ്യുന്നതും ബിൽ ചോദിക്കുന്നതും."),
        lesson("l3_conv_directions", "Asking for Directions", "വഴി ചോദിക്കൽ", "conversation", "🗺️", conv_directions,
               intro="ഒരു പുതിയ സ്ഥലത്ത് വഴി ചോദിക്കുന്നതും പറഞ്ഞുകൊടുക്കുന്നതും. left – ഇടത്, right – വലത്, straight – നേരെ."),
    ],
}

# --- family story lessons (tools/family_content.py) ---
level0["lessons"] = fam.L0_FAMILY[:1] + level0["lessons"] + fam.L0_FAMILY[1:]
level1["lessons"] = level1["lessons"][:2] + fam.L1_FAMILY + level1["lessons"][2:]
level2["lessons"] = level2["lessons"][:3] + fam.L2_FAMILY[:1] + level2["lessons"][3:] + fam.L2_FAMILY[1:]
level3["lessons"] = level3["lessons"][:3] + fam.L3_FAMILY[:2] + level3["lessons"][3:] + fam.L3_FAMILY[2:]

for _lv in (level0, level1, level2, level3, fam.level4):
    _lv["group"] = "📚 പടിപടിയായി പഠിക്കാം (Levels 0–4)"

data = {"version": 3, "characters": fam.characters,
        "levels": [level0, level1, level2, level3, fam.level4] + sg.SECTIONS}

# --- sanity checks ---
ids = set()
for lv in data["levels"]:
    for ls in lv["lessons"]:
        assert ls["id"] not in ids, ls["id"]
        ids.add(ls["id"])
        assert len(ls["items"]) >= 4, ls["id"]
        for it in ls["items"]:
            assert it["en"].strip() and it["ml"].strip(), (ls["id"], it)

out = os.path.join(os.path.dirname(__file__), "..", "app", "src", "main", "assets", "lessons.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

n_items = sum(len(l["items"]) for lv in data["levels"] for l in lv["lessons"])
print(f"OK: {len(data['levels'])} levels, {len(ids)} lessons, {n_items} items -> {os.path.normpath(out)}")
