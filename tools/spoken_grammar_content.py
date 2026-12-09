"""
Spoken English + Complete Grammar sections (v3)

Item lines:   English | മലയാളം | example (optional) | example മലയാളം (optional)
"""
from build_lessons_helpers import w, lesson


def P(block):
    items = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        en, ml = parts[0], parts[1]
        ex = parts[2] if len(parts) > 2 else ""
        exMl = parts[3] if len(parts) > 3 else ""
        items.append(w(en, "", ml, "", ex, exMl))
    return items


# =====================================================================
# 🗣 SPOKEN ENGLISH – EVERYDAY PHRASES
# =====================================================================
PH = [
 ("sp_small_talk", "Starting a Conversation", "സംസാരം തുടങ്ങാൻ", "👋",
  "ആരെയെങ്കിലും കാണുമ്പോൾ സംസാരം തുടങ്ങാനുള്ള സ്വാഭാവിക വാക്യങ്ങൾ. 'How are you?' മാത്രമല്ല, ഇവയും ഉപയോഗിച്ചു നോക്കൂ.", """
Hi, how's it going? | ഹായ്, എന്തൊക്കെയുണ്ട്?
What's up? | എന്താ വിശേഷം?
Long time no see! | കണ്ടിട്ട് കുറേ നാളായല്ലോ!
How have you been? | ഇത്രയും നാൾ എങ്ങനെയുണ്ടായിരുന്നു?
What's new? | പുതിയ വിശേഷം വല്ലതും?
How's your family? | വീട്ടിൽ എല്ലാവർക്കും സുഖമാണോ?
Nice weather today, isn't it? | ഇന്ന് നല്ല കാലാവസ്ഥയാണ്, അല്ലേ?
Where are you off to? | എങ്ങോട്ടാ പോകുന്നത്?
It's been a while. | കണ്ടിട്ട് കുറച്ചായല്ലോ.
Nice to see you again. | വീണ്ടും കണ്ടതിൽ സന്തോഷം.
I'm doing well, thanks. And you? | സുഖമാണ്, നന്ദി. നിനക്കോ?
Not bad. | കുഴപ്പമില്ല.
"""),
 ("sp_reactions", "Responses & Reactions", "മറുപടികളും പ്രതികരണങ്ങളും", "😮",
  "മറ്റൊരാൾ പറയുന്നത് കേൾക്കുമ്പോൾ ചെറിയ പ്രതികരണങ്ങൾ നൽകുന്നത് സംസാരം സ്വാഭാവികമാക്കും.", """
Really? | ശരിക്കും?
That's great! | അത് കൊള്ളാമല്ലോ!
Oh, I see. | ഓ, മനസ്സിലായി.
That makes sense. | അത് ശരിയാണല്ലോ.
No way! | വിശ്വസിക്കാൻ പറ്റുന്നില്ല!
I'm sorry to hear that. | അത് കേട്ടതിൽ വിഷമമുണ്ട്.
Good for you! | നിനക്ക് നല്ലതുവന്നല്ലോ!
What a surprise! | എന്തൊരു അത്ഭുതം!
That's funny! | അത് രസമായല്ലോ!
Are you serious? | നീ കാര്യമായിട്ടാണോ പറയുന്നത്?
Sounds good. | ശരി, നല്ല കാര്യം.
Never mind. | സാരമില്ല.
"""),
 ("sp_agree", "Agreeing & Disagreeing", "യോജിക്കാനും വിയോജിക്കാനും", "🤝",
  "അഭിപ്രായം പറയുമ്പോൾ മര്യാദയോടെ യോജിക്കാനും വിയോജിക്കാനും പഠിക്കാം.", """
I agree with you. | ഞാൻ നിന്നോട് യോജിക്കുന്നു.
Exactly! | അതുതന്നെ!
You're absolutely right. | നീ പറഞ്ഞത് തീർത്തും ശരിയാണ്.
I think so too. | എനിക്കും അങ്ങനെ തോന്നുന്നു.
Me too. | എനിക്കും.
Me neither. | എനിക്കും ഇല്ല.
I don't think so. | എനിക്ക് അങ്ങനെ തോന്നുന്നില്ല.
I'm not sure about that. | അതിനെ കുറിച്ച് എനിക്ക് ഉറപ്പില്ല.
I see your point, but I have a different idea. | നീ പറയുന്നത് മനസ്സിലായി, പക്ഷേ എനിക്ക് വേറൊരു ആശയമുണ്ട്.
I'm afraid I disagree. | ക്ഷമിക്കണം, എനിക്ക് യോജിക്കാൻ കഴിയില്ല.
That's not true. | അത് ശരിയല്ല.
Maybe you're right. | ഒരുപക്ഷേ നീ പറഞ്ഞത് ശരിയായിരിക്കാം.
"""),
 ("sp_requests", "Requests & Offers", "അപേക്ഷകളും സഹായ വാഗ്ദാനങ്ങളും", "🙏",
  "എന്തെങ്കിലും ചോദിക്കാനും സഹായം വാഗ്ദാനം ചെയ്യാനും. 'Give me' എന്ന് നേരിട്ട് പറയുന്നതിനേക്കാൾ 'Could you…?', 'Can I…?' ആണ് മര്യാദ.", """
Could you do me a favour? | എനിക്ക് ഒരു ഉപകാരം ചെയ്യാമോ?
Can you give me a hand? | ഒന്ന് സഹായിക്കാമോ?
Please pass the salt. | ഉപ്പ് ഒന്ന് എടുത്തുതരാമോ?
Can I borrow your pen? | നിന്റെ പേന ഒന്ന് തരാമോ? (തിരിച്ചുതരാം)
Let me help you with that. | ഞാൻ സഹായിക്കാം.
Do you need anything? | എന്തെങ്കിലും വേണോ?
Shall I get you some water? | കുറച്ച് വെള്ളം എടുക്കട്ടെ?
Leave it to me. | അത് ഞാൻ നോക്കിക്കോളാം.
Help yourself. | വേണ്ടത് എടുത്തോളൂ.
No, thanks. I'm fine. | വേണ്ട, നന്ദി. കുഴപ്പമില്ല.
Yes, please. | വേണം, നന്ദി.
It's very kind of you. | അത് നിങ്ങളുടെ വലിയ മനസ്സാണ്.
"""),
 ("sp_sorry_thanks", "Sorry & Thank You", "ക്ഷമ ചോദിക്കാനും നന്ദി പറയാനും", "💐",
  "ക്ഷമ ചോദിക്കാനും നന്ദി പറയാനും അവയ്ക്ക് മറുപടി പറയാനുമുള്ള വാക്യങ്ങൾ.", """
I'm so sorry. | വളരെ ക്ഷമിക്കണം.
Sorry, my mistake. | ക്ഷമിക്കണം, എന്റെ തെറ്റാണ്.
I didn't mean to hurt you. | നിന്നെ വേദനിപ്പിക്കാൻ ഉദ്ദേശിച്ചില്ല.
Please forgive me. | ദയവായി എന്നോട് ക്ഷമിക്കൂ.
It won't happen again. | ഇനി ഇങ്ങനെ ഉണ്ടാകില്ല.
That's okay. | അത് കുഴപ്പമില്ല.
Don't worry about it. | അതോർത്ത് വിഷമിക്കേണ്ട.
Thank you so much. | വളരെ നന്ദി.
Thanks a lot for your help. | സഹായത്തിന് ഒരുപാട് നന്ദി.
I really appreciate it. | നിങ്ങൾ ചെയ്തത് ഞാൻ ശരിക്കും വിലമതിക്കുന്നു.
You're welcome. | സന്തോഷം.
My pleasure. | അത് എന്റെ സന്തോഷമാണ്.
"""),
 ("sp_feelings", "Feelings & Opinions", "വികാരങ്ങളും അഭിപ്രായങ്ങളും", "💭",
  "സ്വന്തം വികാരങ്ങളും അഭിപ്രായങ്ങളും ഇംഗ്ലീഷിൽ പറയാൻ.", """
I'm so happy for you. | നിന്റെ കാര്യത്തിൽ എനിക്ക് വളരെ സന്തോഷമുണ്ട്.
I'm worried about my exam. | എന്റെ പരീക്ഷയെ കുറിച്ച് എനിക്ക് ടെൻഷനുണ്ട്.
I'm fed up with this traffic. | ഈ ട്രാഫിക് കൊണ്ട് മടുത്തു.
I'm bored. | എനിക്ക് ബോറടിക്കുന്നു.
I'm excited about the trip. | യാത്രയെ കുറിച്ച് എനിക്ക് ആവേശമുണ്ട്.
I'm a bit nervous. | എനിക്ക് ചെറിയ ടെൻഷനുണ്ട്.
I'm proud of you. | നിന്നെ ഓർത്ത് എനിക്ക് അഭിമാനമുണ്ട്.
In my opinion, we should wait. | എന്റെ അഭിപ്രായത്തിൽ നമ്മൾ കാത്തിരിക്കണം.
I feel that he is right. | അവൻ പറയുന്നത് ശരിയാണെന്ന് എനിക്ക് തോന്നുന്നു.
Personally, I prefer tea. | വ്യക്തിപരമായി എനിക്ക് ചായയാണ് ഇഷ്ടം.
I love it! | എനിക്ക് അത് ഒരുപാട് ഇഷ്ടമായി!
I can't stand loud music. | ഉച്ചത്തിലുള്ള പാട്ട് എനിക്ക് സഹിക്കാൻ പറ്റില്ല.
"""),
 ("sp_phone", "On the Phone", "ഫോണിൽ സംസാരിക്കുമ്പോൾ", "📞",
  "ഫോൺ വിളിക്കുമ്പോഴും എടുക്കുമ്പോഴും ആവശ്യമുള്ള വാക്യങ്ങൾ.", """
Hello, who's calling? | ഹലോ, ആരാണ് വിളിക്കുന്നത്?
May I speak to Ravi, please? | രവിയോട് ഒന്ന് സംസാരിക്കാമോ?
Hold on, please. | ഒന്ന് ഹോൾഡ് ചെയ്യൂ.
He's not available right now. | അദ്ദേഹം ഇപ്പോൾ ഇവിടെ ഇല്ല.
Can I take a message? | എന്തെങ്കിലും പറയാനുണ്ടെങ്കിൽ ഞാൻ അറിയിക്കാം.
Could you speak a little louder? | കുറച്ചുകൂടി ഉറക്കെ സംസാരിക്കാമോ?
Sorry, the line is not clear. | ക്ഷമിക്കണം, ലൈൻ ക്ലിയറല്ല.
I'll call you back. | ഞാൻ തിരിച്ചു വിളിക്കാം.
You've got the wrong number. | നിങ്ങൾക്ക് നമ്പർ മാറിപ്പോയി.
My phone's battery is low. | എന്റെ ഫോണിൽ ചാർജ് കുറവാണ്.
Please text me the address. | അഡ്രസ്സ് മെസേജ് അയക്കൂ.
Thanks for calling. | വിളിച്ചതിന് നന്ദി.
"""),
 ("sp_office", "At Work", "ഓഫീസിൽ", "💼",
  "ഓഫീസിലും ജോലിസ്ഥലത്തും ദിവസവും ഉപയോഗിക്കുന്ന വാക്യങ്ങൾ.", """
I have a meeting at ten. | എനിക്ക് പത്തു മണിക്ക് ഒരു മീറ്റിംഗ് ഉണ്ട്.
Can we reschedule the meeting? | മീറ്റിംഗ് മറ്റൊരു സമയത്തേക്ക് മാറ്റാമോ?
I'll send you the details by email. | വിവരങ്ങൾ ഞാൻ ഇമെയിലിൽ അയക്കാം.
I'm working on it. | ഞാൻ അത് ചെയ്തുകൊണ്ടിരിക്കുകയാണ്.
Let me check and get back to you. | ഞാൻ നോക്കിയിട്ട് തിരികെ അറിയിക്കാം.
When is the deadline? | അവസാന തീയതി എപ്പോഴാണ്?
I need one more day. | എനിക്ക് ഒരു ദിവസം കൂടി വേണം.
I'm on leave tomorrow. | നാളെ ഞാൻ ലീവിലാണ്.
Could you explain that again? | അത് ഒന്നുകൂടി വിശദീകരിക്കാമോ?
Good job, everyone! | എല്ലാവരും നന്നായി ചെയ്തു!
I'll be there in five minutes. | അഞ്ചു മിനിറ്റിനുള്ളിൽ ഞാൻ എത്തും.
Please keep me updated. | വിവരങ്ങൾ അറിയിച്ചുകൊണ്ടിരിക്കണേ.
"""),
 ("sp_shopping", "Shopping", "ഷോപ്പിംഗ്", "🛍️",
  "കടയിൽ സാധനങ്ങൾ വാങ്ങുമ്പോൾ ആവശ്യമായ വാക്യങ്ങൾ.", """
How much does this cost? | ഇതിന് എത്ര വിലയാണ്?
Do you have this in a bigger size? | ഇതിന്റെ വലിയ സൈസ് ഉണ്ടോ?
Can I try this on? | ഇത് ഇട്ടുനോക്കാമോ?
It's too expensive. | ഇതിന് വില കൂടുതലാണ്.
Can you give me a discount? | കുറച്ച് ഡിസ്കൗണ്ട് തരാമോ?
I'm just looking. | ഞാൻ വെറുതെ നോക്കുകയാണ്.
Do you accept UPI? | യുപിഐ എടുക്കുമോ?
Can I get a bill, please? | ബിൽ തരാമോ?
Can I exchange this? | ഇത് മാറ്റിയെടുക്കാമോ?
I'll take this one. | എനിക്ക് ഇത് മതി.
Do you have any other colours? | വേറെ നിറങ്ങൾ ഉണ്ടോ?
Please pack it. | ഇത് പാക്ക് ചെയ്തുതരൂ.
"""),
 ("sp_travel", "Travel & Directions", "യാത്രയും വഴിയും", "🚆",
  "യാത്ര ചെയ്യുമ്പോഴും വഴി ചോദിക്കുമ്പോഴും.", """
How far is it from here? | ഇവിടെ നിന്ന് എത്ര ദൂരമുണ്ട്?
Which bus goes to the airport? | ഏത് ബസ്സാണ് എയർപോർട്ടിലേക്ക് പോകുന്നത്?
Turn left at the signal. | സിഗ്നലിൽ നിന്ന് ഇടത്തേക്ക് തിരിയുക.
Go straight for two hundred metres. | ഇരുനൂറ് മീറ്റർ നേരെ പോകുക.
It's on your right. | അത് നിങ്ങളുടെ വലതുവശത്താണ്.
I'm lost. Can you help me? | എനിക്ക് വഴി തെറ്റി. സഹായിക്കാമോ?
What time does the train leave? | ട്രെയിൻ എത്ര മണിക്ക് പുറപ്പെടും?
Is this seat taken? | ഈ സീറ്റിൽ ആളുണ്ടോ?
Please stop here. | ഇവിടെ നിർത്തൂ.
How much is the fare? | ചാർജ് എത്രയാണ്?
I'd like a window seat. | എനിക്ക് വിൻഡോ സീറ്റ് വേണം.
The train is running late. | ട്രെയിൻ വൈകിയാണ് ഓടുന്നത്.
"""),
 ("sp_home", "At Home", "വീട്ടിൽ", "🏠",
  "വീട്ടിൽ കുടുംബാംഗങ്ങളോട് ദിവസവും പറയുന്ന കാര്യങ്ങൾ.", """
What's for dinner? | അത്താഴത്തിന് എന്താണ്?
I'm starving! | എനിക്ക് വല്ലാതെ വിശക്കുന്നു!
Dinner is ready. | അത്താഴം റെഡിയാണ്.
Can you switch off the fan? | ഫാൻ ഒന്ന് ഓഫ് ചെയ്യാമോ?
Who left the light on? | ആരാണ് ലൈറ്റ് ഓഫ് ചെയ്യാതെ പോയത്?
Hurry up, we're getting late! | വേഗം വാ, നമ്മൾ വൈകുന്നു!
Did you lock the door? | വാതിൽ പൂട്ടിയോ?
I'll be back in an hour. | ഒരു മണിക്കൂറിനുള്ളിൽ ഞാൻ തിരിച്ചുവരാം.
Keep your things in order. | സാധനങ്ങൾ അടുക്കിവെക്ക്.
The power is gone. | കറന്റ് പോയി.
Let's watch a movie tonight. | ഇന്ന് രാത്രി നമുക്ക് ഒരു സിനിമ കാണാം.
Good night. Sleep well. | ഗുഡ് നൈറ്റ്. നന്നായി ഉറങ്ങൂ.
"""),
 ("sp_health", "Health", "ആരോഗ്യം", "🩺",
  "അസുഖ വിവരങ്ങൾ പറയാനും ആശംസിക്കാനും.", """
I have a fever. | എനിക്ക് പനിയുണ്ട്.
I have a bad cold. | എനിക്ക് നല്ല ജലദോഷമുണ്ട്.
I have a headache. | എനിക്ക് തലവേദനയുണ്ട്.
I have a stomach ache. | എനിക്ക് വയറുവേദനയുണ്ട്.
I feel dizzy. | എനിക്ക് തലകറക്കം തോന്നുന്നു.
I need to see a doctor. | എനിക്ക് ഡോക്ടറെ കാണണം.
Take care of your health. | ആരോഗ്യം ശ്രദ്ധിക്കൂ.
Get well soon! | വേഗം സുഖമാകട്ടെ!
I'm feeling better now. | ഇപ്പോൾ കുറച്ച് ഭേദമുണ്ട്.
Where is the nearest pharmacy? | അടുത്തുള്ള മെഡിക്കൽ ഷോപ്പ് എവിടെയാണ്?
"""),
 ("sp_fillers", "Sound Natural: Connectors", "സ്വാഭാവികമായി സംസാരിക്കാൻ", "🔗",
  "Actually, By the way, To be honest പോലുള്ള വാക്കുകൾ സംസാരത്തിന് ഒഴുക്ക് നൽകും. ഇംഗ്ലീഷ് സംസാരിക്കുന്നവർ ഇവ ധാരാളം ഉപയോഗിക്കും.", """
Actually, I don't like coffee. | സത്യത്തിൽ, എനിക്ക് കാപ്പി ഇഷ്ടമല്ല.
Well, let me think about it. | ശരി, ഞാൻ ഒന്ന് ആലോചിക്കട്ടെ.
You know, he is a good singer. | അറിയാമോ, അവൻ ഒരു നല്ല പാട്ടുകാരനാണ്.
I mean, it's not too bad. | ഞാൻ ഉദ്ദേശിച്ചത്, അത്ര മോശമല്ല.
By the way, did you call Amma? | പിന്നെ, നീ അമ്മയെ വിളിച്ചോ?
Anyway, let's go home. | എന്തായാലും, നമുക്ക് വീട്ടിൽ പോകാം.
To be honest, I forgot. | സത്യം പറഞ്ഞാൽ, ഞാൻ മറന്നുപോയി.
As far as I know, the shop is closed today. | എനിക്കറിയാവുന്നിടത്തോളം, ഇന്ന് കട അടച്ചിരിക്കുകയാണ്.
Let me see… yes, it's here. | ഒന്ന് നോക്കട്ടെ… ആ, ഇവിടെയുണ്ട്.
In fact, she is the best student in the class. | വാസ്തവത്തിൽ, അവളാണ് ക്ലാസ്സിലെ ഏറ്റവും നല്ല വിദ്യാർത്ഥി.
On the other hand, it is very expensive. | മറുവശത്ത്, അതിന് വലിയ വിലയാണ്.
Basically, we need more time. | ചുരുക്കത്തിൽ, നമുക്ക് കൂടുതൽ സമയം വേണം.
"""),
 ("sp_wishes", "Compliments & Wishes", "അഭിനന്ദനങ്ങളും ആശംസകളും", "🎉",
  "ആരെയെങ്കിലും അഭിനന്ദിക്കാനും വിശേഷ ദിവസങ്ങളിൽ ആശംസിക്കാനും.", """
You look great today! | ഇന്ന് നീ നല്ല ഭംഗിയുണ്ട്!
Well done! | നന്നായി ചെയ്തു!
You did a great job. | നീ ആ ജോലി നന്നായി ചെയ്തു.
This food is delicious. | ഈ ഭക്ഷണം വളരെ രുചികരമാണ്.
What a lovely house! | എന്തൊരു മനോഹരമായ വീട്!
Happy Onam! | ഓണാശംസകൾ!
Merry Christmas! | ക്രിസ്മസ് ആശംസകൾ!
Eid Mubarak! | ഈദ് മുബാറക്!
Happy New Year! | പുതുവത്സരാശംസകൾ!
All the best for your exam! | പരീക്ഷയ്ക്ക് എല്ലാ ആശംസകളും!
Congratulations on your new job! | പുതിയ ജോലിക്ക് അഭിനന്ദനങ്ങൾ!
Have a safe journey. | യാത്ര സുരക്ഷിതമാകട്ടെ.
"""),
 ("sp_learning", "While Learning English", "ഇംഗ്ലീഷ് പഠിക്കുമ്പോൾ", "📝",
  "ക്ലാസ്സിലും പഠിക്കുമ്പോഴും സംശയം ചോദിക്കാൻ.", """
How do you say this in English? | ഇത് ഇംഗ്ലീഷിൽ എങ്ങനെ പറയും?
What is the meaning of this word? | ഈ വാക്കിന്റെ അർത്ഥം എന്താണ്?
How do you spell it? | അതിന്റെ സ്പെല്ലിംഗ് എന്താണ്?
How do you pronounce this word? | ഈ വാക്ക് എങ്ങനെയാണ് ഉച്ചരിക്കുന്നത്?
Can you give me an example? | ഒരു ഉദാഹരണം തരാമോ?
I have a doubt. | എനിക്ക് ഒരു സംശയമുണ്ട്.
Is this correct? | ഇത് ശരിയാണോ?
Please correct me if I'm wrong. | തെറ്റുണ്ടെങ്കിൽ തിരുത്തിത്തരൂ.
I'm still learning. | ഞാൻ ഇപ്പോഴും പഠിച്ചുകൊണ്ടിരിക്കുകയാണ്.
Can we practise together? | നമുക്ക് ഒരുമിച്ച് പരിശീലിക്കാമോ?
I understood. | എനിക്ക് മനസ്സിലായി.
Could you write it down? | അത് എഴുതിത്തരാമോ?
"""),
 ("sp_ending", "Ending a Conversation", "സംസാരം അവസാനിപ്പിക്കാൻ", "👋",
  "സംസാരം മര്യാദയോടെ അവസാനിപ്പിച്ച് യാത്ര പറയാൻ.", """
It was nice talking to you. | നിന്നോട് സംസാരിച്ചതിൽ സന്തോഷം.
I have to go now. | എനിക്ക് ഇപ്പോൾ പോകണം.
Let's meet again soon. | നമുക്ക് ഉടൻ വീണ്ടും കാണാം.
Talk to you later. | പിന്നെ സംസാരിക്കാം.
Catch you later. | പിന്നെ കാണാം.
Say hello to your family. | വീട്ടുകാരോട് എന്റെ അന്വേഷണം പറയണേ.
Take care of yourself. | സ്വയം ശ്രദ്ധിക്കണേ.
See you tomorrow. | നാളെ കാണാം.
Keep in touch. | ബന്ധപ്പെട്ടുകൊണ്ടിരിക്കണേ.
Have a good day! | നല്ല ഒരു ദിവസം ആശംസിക്കുന്നു!
"""),
]

spoken_phrases = {
    "id": 5, "group": "🗣 Spoken English", "title": "Spoken Phrases", "titleMl": "സംസാര വാക്യങ്ങൾ",
    "subtitle": "16 സാഹചര്യങ്ങൾ – സംസാരം തുടങ്ങുന്നത് മുതൽ ഓഫീസ്, ഷോപ്പിംഗ്, യാത്ര വരെ",
    "color": "#F4511E",
    "lessons": [lesson(i, t, tm, "cards", e, P(b), intro=intro) for (i, t, tm, e, intro, b) in PH],
}

# =====================================================================
# 🗣 SENTENCE PATTERNS
# =====================================================================
patterns1 = P("""
I want to … | എനിക്ക് … ചെയ്യണം | I want to talk to you. | എനിക്ക് നിന്നോട് സംസാരിക്കണം.
I don't want to … | എനിക്ക് … ചെയ്യേണ്ട | I don't want to go out today. | ഇന്ന് പുറത്ത് പോകേണ്ട എന്നാണ് എനിക്ക്.
I have to … | എനിക്ക് … ചെയ്യണം (നിർബന്ധം) | I have to pay the bill today. | ഇന്ന് ബിൽ അടയ്ക്കണം.
I am going to … | ഞാൻ … ചെയ്യാൻ പോകുന്നു (പ്ലാൻ) | I am going to start a new business. | ഞാൻ ഒരു പുതിയ ബിസിനസ് തുടങ്ങാൻ പോകുന്നു.
I am trying to … | ഞാൻ … ചെയ്യാൻ ശ്രമിക്കുന്നു | I am trying to call him. | ഞാൻ അവനെ വിളിക്കാൻ ശ്രമിക്കുകയാണ്.
I feel like … | എനിക്ക് … ചെയ്യാൻ തോന്നുന്നു | I feel like eating ice cream. | എനിക്ക് ഐസ്ക്രീം കഴിക്കാൻ തോന്നുന്നു.
I am about to … | ഞാൻ … ചെയ്യാൻ തുടങ്ങുകയാണ് | I am about to leave. | ഞാൻ ഇറങ്ങാൻ തുടങ്ങുകയാണ്.
I am supposed to … | ഞാൻ … ചെയ്യേണ്ടതാണ് | I am supposed to be at the office by nine. | ഒൻപത് മണിക്ക് ഞാൻ ഓഫീസിൽ ഉണ്ടാകേണ്ടതാണ്.
I'd like to … | എനിക്ക് … ചെയ്യണമെന്നുണ്ട് (മര്യാദയോടെ) | I'd like to order a coffee. | എനിക്ക് ഒരു കാപ്പി ഓർഡർ ചെയ്യണം.
I'd rather … | … ചെയ്യാനാണ് എനിക്ക് കൂടുതൽ ഇഷ്ടം | I'd rather walk than take a bus. | ബസ്സിൽ പോകുന്നതിനേക്കാൾ നടക്കാനാണ് എനിക്ക് ഇഷ്ടം.
I can't wait to … | … ചെയ്യാൻ ഇനി കാത്തിരിക്കാൻ വയ്യ | I can't wait to see you. | നിന്നെ കാണാൻ ഇനി കാത്തിരിക്കാൻ വയ്യ.
I'm used to … | എനിക്ക് … ശീലമാണ് | I'm used to the heat. | എനിക്ക് ചൂട് ശീലമാണ്.
I'm afraid … | (മോശം വാർത്ത മര്യാദയോടെ) ക്ഷമിക്കണം… | I'm afraid I can't come. | ക്ഷമിക്കണം, എനിക്ക് വരാൻ പറ്റില്ല.
I'm sure … | … എന്ന് എനിക്ക് ഉറപ്പാണ് | I'm sure you will pass. | നീ ജയിക്കുമെന്ന് എനിക്ക് ഉറപ്പാണ്.
""")
patterns2 = P("""
Do you mind if …? | … ചെയ്യുന്നതിൽ വിരോധമുണ്ടോ? | Do you mind if I sit here? | ഞാൻ ഇവിടെ ഇരിക്കുന്നതിൽ വിരോധമുണ്ടോ?
How about …? | … ആയാലോ? | How about going for a movie? | ഒരു സിനിമയ്ക്ക് പോയാലോ?
Why don't you …? | … ചെയ്തുകൂടേ? (നിർദ്ദേശം) | Why don't you take a break? | കുറച്ചു നേരം വിശ്രമിച്ചുകൂടേ?
What if …? | … ആണെങ്കിലോ? | What if it rains? | മഴ പെയ്താലോ?
Is it okay if …? | … ചെയ്താൽ കുഴപ്പമുണ്ടോ? | Is it okay if I come late? | ഞാൻ വൈകി വന്നാൽ കുഴപ്പമുണ്ടോ?
Are you sure …? | … ഉറപ്പാണോ? | Are you sure about this? | ഇതിനെ കുറിച്ച് നിനക്ക് ഉറപ്പാണോ?
Have you ever …? | എപ്പോഴെങ്കിലും … ചെയ്തിട്ടുണ്ടോ? | Have you ever been to Goa? | നീ എപ്പോഴെങ്കിലും ഗോവയിൽ പോയിട്ടുണ്ടോ?
How long does it take to …? | … ചെയ്യാൻ എത്ര സമയം എടുക്കും? | How long does it take to reach Kochi? | കൊച്ചിയിൽ എത്താൻ എത്ര സമയം എടുക്കും?
What do you think about …? | … നെ കുറിച്ച് എന്ത് തോന്നുന്നു? | What do you think about my plan? | എന്റെ പ്ലാനിനെ കുറിച്ച് എന്ത് തോന്നുന്നു?
Would you mind …? | (വിരോധമില്ലെങ്കിൽ) … ചെയ്യാമോ? | Would you mind waiting a minute? | ഒരു മിനിറ്റ് കാത്തുനിൽക്കാമോ?
Can you tell me …? | … പറഞ്ഞുതരാമോ? | Can you tell me the way to the station? | സ്റ്റേഷനിലേക്കുള്ള വഴി പറഞ്ഞുതരാമോ?
What's the use of …? | … കൊണ്ട് എന്ത് പ്രയോജനം? | What's the use of crying now? | ഇനി കരഞ്ഞിട്ട് എന്ത് കാര്യം?
""")
patterns3 = P("""
It's time to … | … ചെയ്യാൻ സമയമായി | It's time to go to bed. | ഉറങ്ങാൻ സമയമായി.
There is no need to … | … ചെയ്യേണ്ട ആവശ്യമില്ല | There is no need to shout. | ഒച്ചയിടേണ്ട ആവശ്യമില്ല.
It depends on … | … അനുസരിച്ചിരിക്കും | It depends on the weather. | അത് കാലാവസ്ഥ അനുസരിച്ചിരിക്കും.
It seems … | … എന്ന് തോന്നുന്നു | It seems he is busy. | അവൻ തിരക്കിലാണെന്ന് തോന്നുന്നു.
It's not worth … | … ചെയ്തിട്ട് കാര്യമില്ല | It's not worth waiting. | കാത്തിരുന്നിട്ട് കാര്യമില്ല.
No matter what … | എന്തുതന്നെ … ആയാലും | No matter what happens, I will support you. | എന്ത് സംഭവിച്ചാലും ഞാൻ നിന്നോടൊപ്പമുണ്ട്.
The more …, the better … | … കൂടുന്തോറും … മെച്ചപ്പെടും | The more you practise, the better you speak. | കൂടുതൽ പരിശീലിക്കുന്തോറും നിന്റെ സംസാരം മെച്ചപ്പെടും.
As soon as … | … ഉടനെ | Call me as soon as you reach. | എത്തിയ ഉടനെ എന്നെ വിളിക്കൂ.
Thanks to … | … കാരണം (നല്ല ഫലം) | Thanks to you, I got the job. | നീ കാരണം എനിക്ക് ജോലി കിട്ടി.
Instead of … | … ന് പകരം | Drink water instead of soft drinks. | ശീതളപാനീയങ്ങൾക്ക് പകരം വെള്ളം കുടിക്കൂ.
Not only … but also … | … മാത്രമല്ല … ഉം | She is not only smart but also kind. | അവൾ മിടുക്കി മാത്രമല്ല, നല്ല മനസ്സുള്ളവളുമാണ്.
So that … | … വേണ്ടി / … ആകാൻ | Speak loudly so that everyone can hear. | എല്ലാവർക്കും കേൾക്കാൻ ഉറക്കെ സംസാരിക്കൂ.
Even if … | … ആണെങ്കിൽ പോലും | Even if it rains, I will come. | മഴ പെയ്താലും ഞാൻ വരും.
""")

sentence_patterns = {
    "id": 6, "group": "🗣 Spoken English", "title": "Sentence Patterns", "titleMl": "സംസാര വാക്യഘടനകൾ",
    "subtitle": "ഒരു ഘടന പഠിച്ചാൽ നൂറു വാക്യങ്ങൾ – I want to…, How about…?, It's time to…",
    "color": "#C2185B",
    "lessons": [
        lesson("pt_1", "Patterns 1: I want to… / I have to…", "ഘടനകൾ 1 – ഞാൻ…", "cards", "🧩", patterns1,
               intro="ഓരോ കാർഡിലും ഒരു ഘടനയും (pattern) ഉദാഹരണവും ഉണ്ട്. ഉദാഹരണം പറഞ്ഞ ശേഷം, അതേ ഘടന ഉപയോഗിച്ച് സ്വന്തമായി 3 വാക്യങ്ങൾ കൂടി പറഞ്ഞു നോക്കൂ.",
               tips=["I want to + verb (I want to sleep)", "I feel like + verb-ing (I feel like sleeping)", "I'm used to + noun / verb-ing (I'm used to waking up early)"]),
        lesson("pt_2", "Patterns 2: Questions & Suggestions", "ഘടനകൾ 2 – ചോദ്യങ്ങളും നിർദ്ദേശങ്ങളും", "cards", "❓", patterns2,
               intro="ചോദിക്കാനും നിർദ്ദേശിക്കാനും അനുവാദം വാങ്ങാനുമുള്ള ഘടനകൾ. ഇവ ഉപയോഗിച്ചാൽ സംസാരം മര്യാദയുള്ളതും സ്വാഭാവികവുമാകും.",
               tips=["How about + verb-ing? (How about going…?)", "Why don't you + verb? (Why don't you rest?)", "Would you mind + verb-ing? (Would you mind waiting?)"]),
        lesson("pt_3", "Patterns 3: Linking Ideas", "ഘടനകൾ 3 – ആശയങ്ങൾ ബന്ധിപ്പിക്കാൻ", "cards", "🔗", patterns3,
               intro="രണ്ട് ആശയങ്ങൾ ഒരു വാക്യത്തിൽ ബന്ധിപ്പിക്കാനുള്ള ഘടനകൾ. ഇവ ഉപയോഗിച്ചാൽ നീളമുള്ള വാക്യങ്ങൾ ആത്മവിശ്വാസത്തോടെ പറയാം."),
    ],
}

# =====================================================================
# 📘 24 AUXILIARY VERBS
# =====================================================================
aux_overview = P("""
am | ആണ് / ഉണ്ട് – I-ന്റെ കൂടെ മാത്രം
is | ആണ് / ഉണ്ട് – He, She, It, ഒരാൾ / ഒന്ന്
are | ആണ് / ഉണ്ട് – You, We, They, പലർ
was | ആയിരുന്നു – I, He, She, It
were | ആയിരുന്നു – You, We, They
do | Present ചോദ്യം / ഇല്ല – I, You, We, They
does | Present ചോദ്യം / ഇല്ല – He, She, It
did | Past ചോദ്യം / ഇല്ല – എല്ലാവർക്കും
have | ഉണ്ട് / ചെയ്തുകഴിഞ്ഞു – I, You, We, They
has | ഉണ്ട് / ചെയ്തുകഴിഞ്ഞു – He, She, It
had | ഉണ്ടായിരുന്നു / ചെയ്തുകഴിഞ്ഞിരുന്നു
shall | -ട്ടെ? / -ാലോ? (I, We – നിർദ്ദേശം)
will | -ും (ഭാവി) / ചെയ്യാം
should | ചെയ്യണം (ഉപദേശം)
would | -ുമായിരുന്നു / മര്യാദയുള്ള ചോദ്യം
can | കഴിയും / അറിയാം / പറ്റും
could | കഴിഞ്ഞിരുന്നു / -ാമോ? (മര്യാദ)
may | -ട്ടെ? (അനുവാദം) / -യേക്കാം
might | -യേക്കാം (കുറഞ്ഞ സാധ്യത)
must | ചെയ്തേ പറ്റൂ / ആയിരിക്കും (ഉറപ്പ്)
ought to | ചെയ്യേണ്ടതാണ് (കടമ)
need | ആവശ്യമുണ്ട് / വേണം
dare | ധൈര്യപ്പെടുക
used to | മുമ്പ് -ുമായിരുന്നു (പഴയ ശീലം)
""")

AUX = [
 ("am", "I-ന്റെ കൂടെ മാത്രം വരുന്നു. 'ആണ്', 'ഉണ്ട്' എന്ന അർത്ഥം. ഇപ്പോൾ നടക്കുന്നത് പറയാൻ am + verb-ing (I am going).",
  ["Positive: I am ready. (I'm)", "Negative: I am not ready. (I'm not)", "Question: Am I late?", "Continuous: I am + verb-ing"], """
I am a teacher. | ഞാൻ ഒരു അധ്യാപകനാണ്.
I am at home now. | ഞാൻ ഇപ്പോൾ വീട്ടിലുണ്ട്.
I am not angry. | എനിക്ക് ദേഷ്യമില്ല.
Am I late? | ഞാൻ വൈകിയോ?
I am learning English. | ഞാൻ ഇംഗ്ലീഷ് പഠിച്ചുകൊണ്ടിരിക്കുകയാണ്.
I'm going to the market. | ഞാൻ ചന്തയിലേക്ക് പോവുകയാണ്.
I am happy to help you. | നിങ്ങളെ സഹായിക്കാൻ എനിക്ക് സന്തോഷമേയുള്ളൂ.
"""),
 ("is", "He, She, It, ഒരാൾ, ഒരു വസ്തു എന്നിവയുടെ കൂടെ. 'ആണ്', 'ഉണ്ട്'. Continuous-ലും (is going) Passive-ലും (is spoken) വരും.",
  ["Positive: He is busy. (He's)", "Negative: He is not busy. (isn't)", "Question: Is he busy?", "Short answer: Yes, he is. / No, he isn't."], """
He is my brother. | അവൻ എന്റെ സഹോദരനാണ്.
She is in the kitchen. | അവൾ അടുക്കളയിലുണ്ട്.
It is very hot today. | ഇന്ന് നല്ല ചൂടാണ്.
Is this your phone? | ഇത് നിന്റെ ഫോണാണോ?
The shop is not open. | കട തുറന്നിട്ടില്ല.
Ambu is playing outside. | അമ്പു പുറത്ത് കളിക്കുകയാണ്.
English is spoken everywhere. | എല്ലായിടത്തും ഇംഗ്ലീഷ് സംസാരിക്കുന്നു.
"""),
 ("are", "You, We, They, പലർ / പലത് എന്നിവയുടെ കൂടെ. 'ആണ്', 'ഉണ്ട്'.",
  ["Positive: They are here. (They're)", "Negative: They are not here. (aren't)", "Question: Are they here?", "Short answer: Yes, they are. / No, they aren't."], """
You are right. | നീ പറഞ്ഞത് ശരിയാണ്.
We are ready. | ഞങ്ങൾ തയ്യാറാണ്.
They are my friends. | അവർ എന്റെ കൂട്ടുകാരാണ്.
Are you free now? | നിങ്ങൾ ഇപ്പോൾ ഫ്രീ ആണോ?
The children are not sleeping. | കുട്ടികൾ ഉറങ്ങുന്നില്ല.
Where are my keys? | എന്റെ താക്കോൽ എവിടെ?
We are waiting for the bus. | ഞങ്ങൾ ബസ്സിന് കാത്തുനിൽക്കുകയാണ്.
"""),
 ("was", "am, is എന്നിവയുടെ Past രൂപം. I, He, She, It, ഒരാൾ എന്നിവയുടെ കൂടെ. 'ആയിരുന്നു', 'ഉണ്ടായിരുന്നു'.",
  ["Positive: I was tired.", "Negative: I was not tired. (wasn't)", "Question: Was he at home?", "Past Continuous: was + verb-ing (I was sleeping)"], """
I was at the office yesterday. | ഇന്നലെ ഞാൻ ഓഫീസിലായിരുന്നു.
She was very tired. | അവൾ വളരെ ക്ഷീണിതയായിരുന്നു.
It was a nice day. | അതൊരു നല്ല ദിവസമായിരുന്നു.
Was he at home? | അവൻ വീട്ടിലുണ്ടായിരുന്നോ?
The movie was not good. | സിനിമ നന്നായിരുന്നില്ല.
I was sleeping when you called. | നീ വിളിച്ചപ്പോൾ ഞാൻ ഉറങ്ങുകയായിരുന്നു.
The bridge was built in 2010. | ആ പാലം 2010-ൽ പണിതതാണ്.
"""),
 ("were", "are എന്നതിന്റെ Past രൂപം. You, We, They, പലർ എന്നിവയുടെ കൂടെ. സങ്കൽപ്പത്തിൽ എല്ലാവർക്കും: If I were you…",
  ["Positive: We were late.", "Negative: We were not late. (weren't)", "Question: Were you busy?", "If I were you, … – ഉപദേശം"], """
We were in Kochi last week. | കഴിഞ്ഞ ആഴ്ച ഞങ്ങൾ കൊച്ചിയിലായിരുന്നു.
You were right. | നീ പറഞ്ഞത് ശരിയായിരുന്നു.
They were not at the party. | അവർ പാർട്ടിക്ക് ഉണ്ടായിരുന്നില്ല.
Were you busy yesterday? | ഇന്നലെ നീ തിരക്കിലായിരുന്നോ?
The children were playing in the rain. | കുട്ടികൾ മഴയത്ത് കളിക്കുകയായിരുന്നു.
If I were you, I would accept the job. | ഞാൻ നിന്റെ സ്ഥാനത്തായിരുന്നെങ്കിൽ ആ ജോലി സ്വീകരിച്ചേനെ.
"""),
 ("do", "I, You, We, They എന്നിവയുടെ കൂടെ Present-ൽ ചോദ്യം ചോദിക്കാനും 'ഇല്ല' എന്ന് പറയാനും. 'ചെയ്യുക' എന്ന main verb ആയും വരും.",
  ["Question: Do you like tea?", "Negative: I do not like tea. (don't)", "Short answer: Yes, I do. / No, I don't.", "do / don't കഴിഞ്ഞാൽ verb അടിസ്ഥാന രൂപത്തിൽ"], """
Do you speak English? | നിങ്ങൾ ഇംഗ്ലീഷ് സംസാരിക്കുമോ?
I don't know. | എനിക്കറിയില്ല.
Where do you work? | നിങ്ങൾ എവിടെയാണ് ജോലി ചെയ്യുന്നത്?
They don't eat meat. | അവർ ഇറച്ചി കഴിക്കാറില്ല.
Do you like tea? Yes, I do. | ചായ ഇഷ്ടമാണോ? അതെ, ഇഷ്ടമാണ്.
I do my homework every day. | ഞാൻ ദിവസവും ഹോംവർക്ക് ചെയ്യും.
I do understand your problem. | നിന്റെ പ്രശ്നം എനിക്ക് ശരിക്കും മനസ്സിലാകുന്നുണ്ട്.
"""),
 ("does", "He, She, It, ഒരാൾ എന്നിവയുടെ കൂടെ Present-ൽ ചോദ്യത്തിനും 'ഇല്ല' എന്നതിനും.",
  ["Question: Does he work here?", "Negative: He does not work here. (doesn't)", "does / doesn't കഴിഞ്ഞാൽ verb-ന് s വേണ്ട: Does he go? (goes അല്ല)", "Short answer: Yes, he does. / No, he doesn't."], """
Does she live here? | അവൾ ഇവിടെയാണോ താമസിക്കുന്നത്?
He doesn't drink coffee. | അവൻ കാപ്പി കുടിക്കാറില്ല.
What does this word mean? | ഈ വാക്കിന്റെ അർത്ഥം എന്താണ്?
Does the bus stop here? | ബസ് ഇവിടെ നിർത്തുമോ?
It doesn't matter. | അത് സാരമില്ല.
Where does your father work? | നിന്റെ അച്ഛൻ എവിടെയാണ് ജോലി ചെയ്യുന്നത്?
She does yoga every morning. | അവൾ എല്ലാ ദിവസവും രാവിലെ യോഗ ചെയ്യും.
"""),
 ("did", "do, does എന്നിവയുടെ Past രൂപം. എല്ലാവരുടെ കൂടെയും Past-ൽ ചോദ്യത്തിനും 'ഇല്ല' എന്നതിനും.",
  ["Question: Did you eat?", "Negative: I did not eat. (didn't)", "did / didn't കഴിഞ്ഞാൽ verb അടിസ്ഥാന രൂപം: Did you go? (went അല്ല)", "Short answer: Yes, I did. / No, I didn't."], """
Did you eat? | നീ കഴിച്ചോ?
I didn't see him. | ഞാൻ അവനെ കണ്ടില്ല.
What did you say? | നീ എന്താ പറഞ്ഞത്?
Where did you go yesterday? | ഇന്നലെ നീ എവിടെ പോയി?
She didn't call me. | അവൾ എന്നെ വിളിച്ചില്ല.
Did it rain last night? | ഇന്നലെ രാത്രി മഴ പെയ്തോ?
I did my best. | എന്നാൽ കഴിയുന്നതെല്ലാം ഞാൻ ചെയ്തു.
"""),
 ("have", "I, You, We, They എന്നിവയുടെ കൂടെ. 'ഉണ്ട്' (കൈവശം), Present Perfect (have + V3 – ചെയ്തുകഴിഞ്ഞു), have to (ചെയ്യണം).",
  ["Present Perfect: I have eaten.", "Negative: I have not eaten. (haven't)", "Question: Have you eaten?", "have to + verb – നിർബന്ധം (I have to go)"], """
I have two children. | എനിക്ക് രണ്ട് മക്കളുണ്ട്.
I have finished my work. | ഞാൻ എന്റെ ജോലി തീർത്തു.
Have you eaten? | നീ കഴിച്ചോ?
We haven't seen that film. | ഞങ്ങൾ ആ സിനിമ കണ്ടിട്ടില്ല.
I have to go now. | എനിക്ക് ഇപ്പോൾ പോകണം.
Do you have a pen? | നിന്റെ കയ്യിൽ പേനയുണ്ടോ?
They have lived here for ten years. | അവർ പത്തു വർഷമായി ഇവിടെ താമസിക്കുന്നു.
"""),
 ("has", "He, She, It, ഒരാൾ എന്നിവയുടെ കൂടെ. have എന്നതിന്റെ അതേ ഉപയോഗങ്ങൾ.",
  ["Present Perfect: She has gone.", "Negative: She has not gone. (hasn't)", "Question: Has she gone?", "has to + verb – നിർബന്ധം"], """
She has a new phone. | അവൾക്ക് ഒരു പുതിയ ഫോണുണ്ട്.
He has gone to Kochi. | അവൻ കൊച്ചിയിലേക്ക് പോയിരിക്കുകയാണ്.
Has the bus come? | ബസ് വന്നോ?
It has stopped raining. | മഴ നിന്നു.
She hasn't replied yet. | അവൾ ഇതുവരെ മറുപടി തന്നിട്ടില്ല.
He has to work on Sunday. | അവന് ഞായറാഴ്ചയും ജോലിക്ക് പോകണം.
Ambu has learned the alphabet. | അമ്പു അക്ഷരമാല പഠിച്ചു.
"""),
 ("had", "have, has എന്നിവയുടെ Past രൂപം. 'ഉണ്ടായിരുന്നു', Past Perfect (had + V3 – ചെയ്തുകഴിഞ്ഞിരുന്നു), had to (ചെയ്യേണ്ടി വന്നു), had better (ചെയ്യുന്നതാണ് നല്ലത്).",
  ["Past Perfect: had + V3", "had to + verb – ചെയ്യേണ്ടി വന്നു", "had better + verb – ചെയ്യുന്നതാണ് നല്ലത്", "Negative: hadn't"], """
I had a headache yesterday. | ഇന്നലെ എനിക്ക് തലവേദനയുണ്ടായിരുന്നു.
We had dinner at eight. | ഞങ്ങൾ എട്ടു മണിക്ക് അത്താഴം കഴിച്ചു.
The train had left when we reached. | ഞങ്ങൾ എത്തിയപ്പോഴേക്കും ട്രെയിൻ പോയിക്കഴിഞ്ഞിരുന്നു.
I had to wait for an hour. | എനിക്ക് ഒരു മണിക്കൂർ കാത്തിരിക്കേണ്ടി വന്നു.
Had you met him before? | നീ അവനെ മുമ്പ് കണ്ടിട്ടുണ്ടായിരുന്നോ?
You had better take an umbrella. | നീ ഒരു കുട എടുക്കുന്നതാണ് നല്ലത്.
I hadn't eaten anything since morning. | രാവിലെ മുതൽ ഞാൻ ഒന്നും കഴിച്ചിരുന്നില്ല.
"""),
 ("shall", "I, We എന്നിവയുടെ കൂടെ – നിർദ്ദേശിക്കാനും സഹായം വാഗ്ദാനം ചെയ്യാനും: 'Shall I…?' (-ട്ടെ?), 'Shall we…?' (-ാലോ?). ഔദ്യോഗികമായ ഭാവിക്കും.",
  ["Shall I + verb? – ഞാൻ … ചെയ്യട്ടെ?", "Shall we + verb? – നമുക്ക് … ചെയ്താലോ?", "Let's …, shall we? – question tag"], """
Shall I open the window? | ജനൽ തുറക്കട്ടെ?
Shall we go now? | നമുക്ക് ഇപ്പോൾ പോയാലോ?
What shall we do this evening? | ഇന്ന് വൈകുന്നേരം നമ്മൾ എന്ത് ചെയ്യും?
Where shall I keep this bag? | ഈ ബാഗ് ഞാൻ എവിടെ വെക്കണം?
I shall return the book tomorrow. | ഞാൻ നാളെ പുസ്തകം തിരിച്ചുതരാം.
Let's start, shall we? | നമുക്ക് തുടങ്ങാം, അല്ലേ?
"""),
 ("will", "ഭാവി (-ും), ഇപ്പോൾ എടുക്കുന്ന തീരുമാനം, വാഗ്ദാനം, ഊഹം, അപേക്ഷ എന്നിവയ്ക്ക്. എല്ലാവരുടെ കൂടെയും വരും.",
  ["Positive: I will come. (I'll)", "Negative: I will not come. (won't)", "Question: Will you come?", "Passive: will be + V3"], """
I will call you later. | ഞാൻ പിന്നീട് വിളിക്കാം.
It will rain today. | ഇന്ന് മഴ പെയ്യും.
Will you help me? | എന്നെ സഹായിക്കുമോ?
I won't tell anyone. | ഞാൻ ആരോടും പറയില്ല.
She will be here in ten minutes. | അവൾ പത്തു മിനിറ്റിനുള്ളിൽ ഇവിടെ എത്തും.
Don't worry, I'll do it. | പേടിക്കേണ്ട, ഞാൻ ചെയ്തോളാം.
The shop will be closed tomorrow. | നാളെ കട അടച്ചിരിക്കും.
"""),
 ("should", "ഉപദേശം, ശരിയായ കാര്യം (ചെയ്യണം), പ്രതീക്ഷ (ആയിരിക്കേണ്ടതാണ്). should have + V3 – ചെയ്യേണ്ടതായിരുന്നു.",
  ["Positive: You should rest.", "Negative: You should not / shouldn't…", "Question: Should I…?", "should have + V3 – ചെയ്യേണ്ടതായിരുന്നു (ചെയ്തില്ല)"], """
You should drink more water. | നീ കൂടുതൽ വെള്ളം കുടിക്കണം.
You shouldn't skip breakfast. | പ്രാതൽ ഒഴിവാക്കരുത്.
Should I call the doctor? | ഞാൻ ഡോക്ടറെ വിളിക്കണോ?
We should leave early. | നമ്മൾ നേരത്തെ ഇറങ്ങണം.
What should I wear? | ഞാൻ എന്ത് ധരിക്കണം?
He should be at home now. | അവൻ ഇപ്പോൾ വീട്ടിലുണ്ടാകേണ്ടതാണ്.
You should have told me. | നീ എന്നോട് പറയേണ്ടതായിരുന്നു.
"""),
 ("would", "മര്യാദയുള്ള ചോദ്യം / ആവശ്യം (Would you…? I would like…), will-ന്റെ Past, സങ്കൽപ്പം (-ുമായിരുന്നു / -യേനെ), പഴയ ശീലം.",
  ["Would you like…? – … വേണോ?", "I would like… (I'd like) – എനിക്ക് … വേണം", "If + past, would + verb – സങ്കൽപ്പം", "I'd rather… – … ആണ് എനിക്ക് ഇഷ്ടം"], """
Would you like some tea? | കുറച്ച് ചായ വേണോ?
I would like to book a ticket. | എനിക്ക് ഒരു ടിക്കറ്റ് ബുക്ക് ചെയ്യണം.
Would you please close the door? | ദയവായി വാതിൽ ഒന്ന് അടയ്ക്കാമോ?
He said he would come. | വരാമെന്ന് അവൻ പറഞ്ഞു.
I would buy a house if I had money. | പണമുണ്ടായിരുന്നെങ്കിൽ ഞാൻ ഒരു വീട് വാങ്ങിയേനെ.
When I was a child, I would play in the rain. | കുട്ടിയായിരുന്നപ്പോൾ ഞാൻ മഴയത്ത് കളിക്കുമായിരുന്നു.
I'd rather stay at home. | വീട്ടിൽ ഇരിക്കാനാണ് എനിക്ക് താൽപ്പര്യം.
"""),
 ("can", "കഴിവ് (അറിയാം / കഴിയും), അനുവാദം (-ട്ടെ? / -ാം), അപേക്ഷ (-ാമോ?), സാധ്യത.",
  ["Positive: I can swim.", "Negative: I cannot / can't swim.", "Question: Can you swim?", "can + verb അടിസ്ഥാന രൂപം (can swims എന്നല്ല)"], """
I can speak Malayalam and English. | എനിക്ക് മലയാളവും ഇംഗ്ലീഷും സംസാരിക്കാൻ അറിയാം.
Can you hear me? | ഞാൻ പറയുന്നത് കേൾക്കാമോ?
I can't find my phone. | എന്റെ ഫോൺ കാണാനില്ല.
Can I sit here? | ഞാൻ ഇവിടെ ഇരുന്നോട്ടെ?
You can go now. | നിനക്ക് ഇപ്പോൾ പോകാം.
Can you help me with this? | ഇതിൽ എന്നെ ഒന്ന് സഹായിക്കാമോ?
It can be dangerous. | അത് അപകടകരമാകാം.
"""),
 ("could", "can-ന്റെ Past (കഴിഞ്ഞിരുന്നു), കൂടുതൽ മര്യാദയുള്ള അപേക്ഷ (Could you…?), സാധ്യത, നിർദ്ദേശം. could have + V3 – ചെയ്യാമായിരുന്നു.",
  ["Past ability: I could…", "Polite request: Could you…? / Could I…?", "Negative: couldn't", "could have + V3 – ചെയ്യാമായിരുന്നു"], """
I could swim when I was five. | അഞ്ചു വയസ്സുള്ളപ്പോൾ എനിക്ക് നീന്താൻ അറിയാമായിരുന്നു.
Could you repeat that, please? | ദയവായി അത് ഒന്നുകൂടി പറയാമോ?
I couldn't sleep last night. | ഇന്നലെ രാത്രി എനിക്ക് ഉറങ്ങാൻ കഴിഞ്ഞില്ല.
Could I use your charger? | നിങ്ങളുടെ ചാർജർ ഒന്ന് ഉപയോഗിക്കാമോ?
It could rain this evening. | ഇന്ന് വൈകുന്നേരം മഴ പെയ്തേക്കാം.
We could go to the beach. | നമുക്ക് ബീച്ചിൽ പോകാവുന്നതാണ്.
You could have called me. | നിനക്ക് എന്നെ വിളിക്കാമായിരുന്നു.
"""),
 ("may", "മര്യാദയോടെ അനുവാദം ചോദിക്കാൻ (May I…?), അനുവാദം നൽകാൻ, സാധ്യത (-യേക്കാം), ആശംസ (May God bless you).",
  ["May I + verb? – … ചെയ്തോട്ടെ?", "may + verb – -യേക്കാം (സാധ്യത)", "Negative: may not"], """
May I come in? | ഞാൻ അകത്തേക്ക് വന്നോട്ടെ?
May I know your name? | നിങ്ങളുടെ പേര് അറിയാമോ?
It may rain today. | ഇന്ന് മഴ പെയ്തേക്കാം.
He may be busy now. | അവൻ ഇപ്പോൾ തിരക്കിലായിരിക്കാം.
You may leave now. | നിങ്ങൾക്ക് ഇനി പോകാം.
May God bless you! | ദൈവം അനുഗ്രഹിക്കട്ടെ!
I may not come tomorrow. | നാളെ ഞാൻ വരാൻ സാധ്യതയില്ല.
"""),
 ("might", "may-യെക്കാൾ കുറഞ്ഞ സാധ്യത (-യേക്കാം, ചിലപ്പോൾ). might have + V3 – -ിട്ടുണ്ടാകാം.",
  ["might + verb – ചിലപ്പോൾ …", "Negative: might not", "might have + V3 – കഴിഞ്ഞ കാര്യത്തിലെ സാധ്യത"], """
It might rain later. | പിന്നീട് ചിലപ്പോൾ മഴ പെയ്തേക്കാം.
I might be late tonight. | ഇന്ന് രാത്രി ഞാൻ വൈകിയേക്കാം.
She might not know the answer. | അവൾക്ക് ഉത്തരം അറിയില്ലായിരിക്കാം.
Take a jacket. You might need it. | ഒരു ജാക്കറ്റ് എടുത്തോ. ചിലപ്പോൾ ആവശ്യം വരും.
He might have missed the bus. | അവന് ബസ് കിട്ടാതെ പോയിട്ടുണ്ടാകാം.
We might go to Munnar next month. | അടുത്ത മാസം ഞങ്ങൾ മൂന്നാറിൽ പോയേക്കാം.
"""),
 ("must", "നിർബന്ധം (ചെയ്തേ പറ്റൂ), നിരോധനം (must not – പാടില്ല), ഉറപ്പുള്ള ഊഹം (ആയിരിക്കും), ശക്തമായ നിർദ്ദേശം.",
  ["must + verb – നിർബന്ധം", "must not (mustn't) – പാടില്ല", "must be – ആയിരിക്കും (ഉറപ്പ്)", "must have + V3 – -ിട്ടുണ്ടാകും"], """
You must wear a seat belt. | നിർബന്ധമായും സീറ്റ് ബെൽറ്റ് ധരിക്കണം.
I must finish this today. | ഇത് ഇന്ന് തന്നെ തീർക്കണം.
You must not smoke here. | ഇവിടെ പുകവലിക്കാൻ പാടില്ല.
She must be tired after the journey. | യാത്ര കഴിഞ്ഞ് അവൾ ക്ഷീണിതയായിരിക്കും.
You must try this payasam! | ഈ പായസം നീ കഴിച്ചുനോക്കണം!
Must I come early? | ഞാൻ നേരത്തെ വരണോ?
He must have forgotten. | അവൻ മറന്നുപോയിട്ടുണ്ടാകും.
"""),
 ("ought to", "കടമ, ധാർമ്മികമായി ശരിയായ കാര്യം (ചെയ്യേണ്ടതാണ്). should-ന് ഏകദേശം തുല്യം. ought-ന് ശേഷം എപ്പോഴും to വരും.",
  ["ought to + verb", "Negative: ought not to", "ought to have + V3 – ചെയ്യേണ്ടതായിരുന്നു"], """
You ought to respect your elders. | മുതിർന്നവരെ ബഹുമാനിക്കണം.
We ought to help the poor. | പാവപ്പെട്ടവരെ നമ്മൾ സഹായിക്കണം.
You ought not to waste food. | ഭക്ഷണം പാഴാക്കരുത്.
He ought to apologise. | അവൻ ക്ഷമ ചോദിക്കേണ്ടതാണ്.
The bus ought to be here by now. | ബസ് ഇപ്പോഴേക്കും എത്തേണ്ടതാണ്.
You ought to have told the truth. | നീ സത്യം പറയേണ്ടതായിരുന്നു.
"""),
 ("need", "ആവശ്യം (വേണം). സാധാരണ verb ആയി (need to, needs, don't need to) വരും. Modal ആയി ചോദ്യത്തിലും negative-ലും: needn't, Need I…?",
  ["need to + verb – ചെയ്യണം", "don't need to / needn't – ചെയ്യേണ്ടതില്ല", "Do you need…? – … വേണോ?"], """
You need to rest. | നിനക്ക് വിശ്രമം വേണം.
I need some money. | എനിക്ക് കുറച്ച് പണം വേണം.
You needn't worry. | നീ പേടിക്കേണ്ട കാര്യമില്ല.
You don't need to come tomorrow. | നാളെ നീ വരേണ്ടതില്ല.
Need I say more? | ഇനി കൂടുതൽ പറയണോ?
Do you need any help? | എന്തെങ്കിലും സഹായം വേണോ?
The car needs washing. | കാർ കഴുകേണ്ടതുണ്ട്.
"""),
 ("dare", "ധൈര്യപ്പെടുക. ദേഷ്യം പ്രകടിപ്പിക്കാൻ (How dare you!), വിലക്കാൻ (Don't you dare!), ധൈര്യമില്ല എന്ന് പറയാൻ (dare not).",
  ["How dare you…! – … എങ്ങനെ ധൈര്യം വന്നു!", "dare not / daren't – ധൈര്യമില്ല", "Don't you dare…! – … ചെയ്തുപോകരുത്!"], """
How dare you speak to me like that! | എന്നോട് ഇങ്ങനെ സംസാരിക്കാൻ നിനക്ക് എങ്ങനെ ധൈര്യം വന്നു!
I dare not go there alone. | അവിടെ തനിയെ പോകാൻ എനിക്ക് ധൈര്യമില്ല.
He didn't dare to ask the boss. | ബോസിനോട് ചോദിക്കാൻ അവന് ധൈര്യം വന്നില്ല.
Dare you touch the snake? | പാമ്പിനെ തൊടാൻ നിനക്ക് ധൈര്യമുണ്ടോ?
Don't you dare tell him! | അവനോട് പറഞ്ഞുപോകരുത്!
I dare say he is right. | അവൻ പറയുന്നത് ശരിയാകാനാണ് സാധ്യത.
"""),
 ("used to", "പണ്ട് ഉണ്ടായിരുന്ന ശീലം / അവസ്ഥ, ഇപ്പോൾ ഇല്ലാത്തത് (മുമ്പ് -ുമായിരുന്നു). be used to + verb-ing = ശീലമാണ് (വ്യത്യസ്ത അർത്ഥം!).",
  ["used to + verb – മുമ്പ് ചെയ്തിരുന്നു", "Negative: didn't use to", "Question: Did you use to…?", "be used to + verb-ing – ശീലമാണ്"], """
I used to live in Kochi. | ഞാൻ മുമ്പ് കൊച്ചിയിലാണ് താമസിച്ചിരുന്നത്.
He used to smoke, but he stopped. | അവൻ മുമ്പ് പുകവലിക്കുമായിരുന്നു, പക്ഷേ നിർത്തി.
We used to play cricket every evening. | ഞങ്ങൾ എല്ലാ വൈകുന്നേരവും ക്രിക്കറ്റ് കളിക്കുമായിരുന്നു.
Did you use to walk to school? | നീ മുമ്പ് സ്കൂളിൽ നടന്നാണോ പോയിരുന്നത്?
I didn't use to like coffee. | മുമ്പ് എനിക്ക് കാപ്പി ഇഷ്ടമല്ലായിരുന്നു.
There used to be a cinema here. | ഇവിടെ മുമ്പ് ഒരു സിനിമാ തിയേറ്റർ ഉണ്ടായിരുന്നു.
I am used to waking up early. | നേരത്തെ എഴുന്നേൽക്കുന്നത് എനിക്ക് ശീലമാണ്.
"""),
]

aux_lessons = [lesson("aux_00", "24 Auxiliaries – Overview", "24 സഹായക ക്രിയകൾ – ഒറ്റനോട്ടത്തിൽ", "grammar", "🗂️", aux_overview,
                      intro="Auxiliary verbs (സഹായക ക്രിയകൾ) പ്രധാന verb-നെ സഹായിച്ച് tense, ചോദ്യം, negative, കഴിവ്, സാധ്യത എന്നിവ കാണിക്കുന്നു. ഇംഗ്ലീഷ് സംസാരത്തിന്റെ നട്ടെല്ലാണ് ഇവ. 24 എണ്ണവും ഇവിടെ ഒറ്റനോട്ടത്തിൽ, ഓരോന്നും പിന്നീട് വിശദമായി.",
                      tips=["Be verbs: am, is, are, was, were", "Do verbs: do, does, did", "Have verbs: have, has, had", "Modals: shall, will, should, would, can, could, may, might, must, ought to, need, dare, used to", "ചോദ്യം: auxiliary മുന്നിലേക്ക് (You are → Are you?)", "Negative: auxiliary + not (is not, can't, didn't)"])]
for n, (a, intro, tips, block) in enumerate(AUX, start=1):
    aux_lessons.append(lesson(f"aux_{n:02d}", f"{n}. {a}", f"{n}. {a} – ഉപയോഗം", "grammar", "🔑", P(block), intro=intro, tips=tips))

auxiliaries = {
    "id": 7, "group": "📘 Complete Grammar", "title": "24 Auxiliary Verbs", "titleMl": "24 സഹായക ക്രിയകൾ",
    "subtitle": "am, is, are … can, could, must, used to – ഓരോന്നിന്റെയും ഉപയോഗവും ഉദാഹരണങ്ങളും",
    "color": "#3949AB",
    "lessons": aux_lessons,
}

# =====================================================================
# 📘 12 TENSES
# =====================================================================
tense_overview = P("""
I eat. | Simple Present – ഞാൻ കഴിക്കും (പതിവ്)
I am eating. | Present Continuous – ഞാൻ കഴിച്ചുകൊണ്ടിരിക്കുന്നു
I have eaten. | Present Perfect – ഞാൻ കഴിച്ചുകഴിഞ്ഞു
I have been eating. | Present Perfect Continuous – ഞാൻ കുറേ നേരമായി കഴിച്ചുകൊണ്ടിരിക്കുന്നു
I ate. | Simple Past – ഞാൻ കഴിച്ചു
I was eating. | Past Continuous – ഞാൻ കഴിച്ചുകൊണ്ടിരിക്കുകയായിരുന്നു
I had eaten. | Past Perfect – ഞാൻ കഴിച്ചുകഴിഞ്ഞിരുന്നു
I had been eating. | Past Perfect Continuous – ഞാൻ കുറേ നേരമായി കഴിച്ചുകൊണ്ടിരിക്കുകയായിരുന്നു
I will eat. | Simple Future – ഞാൻ കഴിക്കും (ഭാവി)
I will be eating. | Future Continuous – ഞാൻ കഴിച്ചുകൊണ്ടിരിക്കുകയായിരിക്കും
I will have eaten. | Future Perfect – ഞാൻ കഴിച്ചുകഴിഞ്ഞിരിക്കും
I will have been eating. | Future Perfect Continuous – ഞാൻ അത്രയും നേരമായി കഴിച്ചുകൊണ്ടിരിക്കുകയായിരിക്കും
""")

TENSES = [
 ("Simple Present", "⏺️", "ശീലം, പതിവ്, എപ്പോഴും സത്യമായ കാര്യങ്ങൾ, ടൈംടേബിൾ.",
  ["Subject + V1 (He / She / It → V1 + s / es)", "Negative: do not / does not + V1", "Question: Do / Does + subject + V1?", "Signal words: always, usually, every day, often"], """
I get up at six every day. | ഞാൻ ദിവസവും ആറു മണിക്ക് എഴുന്നേൽക്കും.
She teaches English. | അവൾ ഇംഗ്ലീഷ് പഠിപ്പിക്കുന്നു.
The sun rises in the east. | സൂര്യൻ കിഴക്ക് ഉദിക്കുന്നു.
The train leaves at 7:30. | ട്രെയിൻ 7:30-ന് പുറപ്പെടും.
I don't eat junk food. | ഞാൻ ജങ്ക് ഫുഡ് കഴിക്കാറില്ല.
Does he play football? | അവൻ ഫുട്ബോൾ കളിക്കുമോ?
How often do you visit your parents? | എത്ര ഇടവിട്ടാണ് നീ മാതാപിതാക്കളെ കാണാൻ പോകുന്നത്?
"""),
 ("Present Continuous", "▶️", "ഇപ്പോൾ ഈ നിമിഷം നടക്കുന്നത്, താൽക്കാലിക കാര്യം, ഉറപ്പിച്ച അടുത്ത പ്ലാൻ.",
  ["Subject + am / is / are + V-ing", "Negative: am / is / are + not + V-ing", "Question: Am / Is / Are + subject + V-ing?", "Signal words: now, right now, at the moment"], """
I am reading a book. | ഞാൻ ഒരു പുസ്തകം വായിക്കുകയാണ്.
She is talking on the phone. | അവൾ ഫോണിൽ സംസാരിക്കുകയാണ്.
They are watching TV. | അവർ ടിവി കാണുകയാണ്.
It is raining heavily. | നല്ല മഴ പെയ്യുകയാണ്.
I am not working today. | ഇന്ന് ഞാൻ ജോലിക്ക് പോകുന്നില്ല.
What are you doing? | നീ എന്ത് ചെയ്യുകയാണ്?
We are meeting him tomorrow. | നാളെ ഞങ്ങൾ അവനെ കാണുന്നുണ്ട്.
"""),
 ("Present Perfect", "✅", "ഇപ്പോൾ തന്നെ കഴിഞ്ഞത്, ജീവിതത്തിലെ അനുഭവം, ഇപ്പോഴും തുടരുന്നത് – ഫലം ഇപ്പോൾ പ്രധാനം.",
  ["Subject + have / has + V3", "Negative: have / has + not + V3", "Question: Have / Has + subject + V3?", "Signal words: just, already, yet, ever, never, since, for"], """
I have finished my work. | ഞാൻ ജോലി തീർത്തു.
She has gone to the market. | അവൾ ചന്തയിൽ പോയിരിക്കുകയാണ്.
Have you ever been to Delhi? | നീ എപ്പോഴെങ്കിലും ഡൽഹിയിൽ പോയിട്ടുണ്ടോ?
I haven't seen him today. | ഇന്ന് ഞാൻ അവനെ കണ്ടിട്ടില്ല.
We have lived here since 2015. | 2015 മുതൽ ഞങ്ങൾ ഇവിടെ താമസിക്കുന്നു.
He has just left. | അവൻ ഇപ്പോൾ ഇറങ്ങിയതേയുള്ളൂ.
The price has gone up. | വില കൂടി.
"""),
 ("Present Perfect Continuous", "🔁", "മുമ്പ് തുടങ്ങി ഇപ്പോഴും തുടരുന്ന പ്രവൃത്തി – എത്ര നേരമായി എന്നതിന് പ്രാധാന്യം.",
  ["Subject + have / has + been + V-ing", "for – എത്ര നേരം (for two hours)", "since – എന്ന് മുതൽ (since morning)", "Question: How long have you been…?"], """
I have been waiting for an hour. | ഞാൻ ഒരു മണിക്കൂറായി കാത്തിരിക്കുന്നു.
It has been raining since morning. | രാവിലെ മുതൽ മഴ പെയ്തുകൊണ്ടിരിക്കുകയാണ്.
She has been working here for five years. | അവൾ അഞ്ചു വർഷമായി ഇവിടെ ജോലി ചെയ്യുന്നു.
How long have you been learning English? | നീ എത്ര കാലമായി ഇംഗ്ലീഷ് പഠിക്കുന്നു?
They have been talking for a long time. | അവർ കുറേ നേരമായി സംസാരിച്ചുകൊണ്ടിരിക്കുകയാണ്.
I haven't been sleeping well. | കുറച്ചു ദിവസമായി എനിക്ക് നന്നായി ഉറങ്ങാൻ കഴിയുന്നില്ല.
"""),
 ("Simple Past", "⏪", "കഴിഞ്ഞുപോയ ഒരു സമയത്ത് നടന്ന് അവസാനിച്ച കാര്യം.",
  ["Subject + V2 (walked, went, ate)", "Negative: did not + V1", "Question: Did + subject + V1?", "Signal words: yesterday, last week, ago, in 2020"], """
I visited my grandparents last week. | കഴിഞ്ഞ ആഴ്ച ഞാൻ അപ്പൂപ്പനെയും അമ്മൂമ്മയെയും കാണാൻ പോയി.
She bought a new saree. | അവൾ ഒരു പുതിയ സാരി വാങ്ങി.
We went to the beach yesterday. | ഇന്നലെ ഞങ്ങൾ ബീച്ചിൽ പോയി.
He didn't come to the office. | അവൻ ഓഫീസിൽ വന്നില്ല.
Did you watch the match? | നീ കളി കണ്ടോ?
I lost my umbrella. | എന്റെ കുട കളഞ്ഞുപോയി.
When did you reach home? | നീ എപ്പോഴാണ് വീട്ടിലെത്തിയത്?
"""),
 ("Past Continuous", "⏯️", "കഴിഞ്ഞ ഒരു നിമിഷത്തിൽ നടന്നുകൊണ്ടിരുന്നത്. മറ്റൊരു സംഭവം ഇടയ്ക്ക് വന്നപ്പോൾ (when / while).",
  ["Subject + was / were + V-ing", "Negative: was / were + not + V-ing", "Question: Was / Were + subject + V-ing?", "while + continuous, when + simple past"], """
I was cooking when you called. | നീ വിളിക്കുമ്പോൾ ഞാൻ പാചകം ചെയ്യുകയായിരുന്നു.
They were playing cricket at 5 pm. | വൈകുന്നേരം 5 മണിക്ക് അവർ ക്രിക്കറ്റ് കളിക്കുകയായിരുന്നു.
It was raining all night. | രാത്രി മുഴുവൻ മഴ പെയ്യുകയായിരുന്നു.
What were you doing yesterday evening? | ഇന്നലെ വൈകുന്നേരം നീ എന്ത് ചെയ്യുകയായിരുന്നു?
She wasn't listening to me. | ഞാൻ പറയുന്നത് അവൾ ശ്രദ്ധിക്കുന്നുണ്ടായിരുന്നില്ല.
While I was driving, my phone rang. | ഞാൻ വണ്ടി ഓടിക്കുമ്പോൾ ഫോൺ അടിച്ചു.
"""),
 ("Past Perfect", "⏮️", "കഴിഞ്ഞ കാലത്തെ രണ്ട് സംഭവങ്ങളിൽ ആദ്യം നടന്നത് (ചെയ്തുകഴിഞ്ഞിരുന്നു).",
  ["Subject + had + V3", "Negative: had not (hadn't) + V3", "Question: Had + subject + V3?", "Signal words: before, after, already, by the time"], """
The film had started before we arrived. | ഞങ്ങൾ എത്തുന്നതിന് മുമ്പ് സിനിമ തുടങ്ങിയിരുന്നു.
I had never seen the sea before that day. | അന്നുവരെ ഞാൻ കടൽ കണ്ടിരുന്നില്ല.
She had already eaten when I came. | ഞാൻ വന്നപ്പോഴേക്കും അവൾ കഴിച്ചുകഴിഞ്ഞിരുന്നു.
Had you finished the work before the meeting? | മീറ്റിംഗിന് മുമ്പ് നീ ജോലി തീർത്തിരുന്നോ?
He hadn't studied, so he failed. | അവൻ പഠിച്ചിരുന്നില്ല, അതുകൊണ്ട് തോറ്റു.
"""),
 ("Past Perfect Continuous", "🔂", "കഴിഞ്ഞ കാലത്തെ ഒരു സമയം വരെ കുറേ നേരം തുടർന്നുകൊണ്ടിരുന്ന പ്രവൃത്തി.",
  ["Subject + had been + V-ing", "for / since ഉപയോഗിക്കാം", "പലപ്പോഴും കാരണം പറയാൻ: … because I had been…"], """
I had been waiting for two hours when the bus came. | ബസ് വരുമ്പോഴേക്കും ഞാൻ രണ്ടു മണിക്കൂറായി കാത്തുനിൽക്കുകയായിരുന്നു.
She was tired because she had been working all day. | ദിവസം മുഴുവൻ ജോലി ചെയ്തുകൊണ്ടിരുന്നതുകൊണ്ട് അവൾ ക്ഷീണിതയായിരുന്നു.
It had been raining, so the road was wet. | മഴ പെയ്തുകൊണ്ടിരുന്നതിനാൽ റോഡ് നനഞ്ഞിരുന്നു.
How long had you been living there? | നീ എത്ര കാലമായി അവിടെ താമസിച്ചുവരികയായിരുന്നു?
They had been talking for an hour before the teacher came. | ടീച്ചർ വരുന്നതിന് മുമ്പ് അവർ ഒരു മണിക്കൂറായി സംസാരിച്ചുകൊണ്ടിരിക്കുകയായിരുന്നു.
"""),
 ("Simple Future", "⏩", "ഭാവിയിൽ നടക്കുന്നത്, വാഗ്ദാനം, ഇപ്പോൾ എടുക്കുന്ന തീരുമാനം, ഊഹം. നേരത്തെ തീരുമാനിച്ച പ്ലാനിന് going to.",
  ["Subject + will + V1", "Negative: will not (won't) + V1", "Question: Will + subject + V1?", "am / is / are + going to + V1 – പ്ലാൻ"], """
I will call you tomorrow. | ഞാൻ നാളെ നിന്നെ വിളിക്കാം.
She will join the course next month. | അവൾ അടുത്ത മാസം കോഴ്സിൽ ചേരും.
It will be sunny tomorrow. | നാളെ നല്ല വെയിലായിരിക്കും.
I won't forget your help. | നിന്റെ സഹായം ഞാൻ മറക്കില്ല.
Will you come to the party? | നീ പാർട്ടിക്ക് വരുമോ?
I think India will win. | ഇന്ത്യ ജയിക്കുമെന്ന് ഞാൻ കരുതുന്നു.
I'm going to buy a bike. | ഞാൻ ഒരു ബൈക്ക് വാങ്ങാൻ പോകുന്നു.
"""),
 ("Future Continuous", "⏭️", "ഭാവിയിലെ ഒരു നിശ്ചിത സമയത്ത് നടന്നുകൊണ്ടിരിക്കുന്ന കാര്യം.",
  ["Subject + will be + V-ing", "Question: Will you be + V-ing? (മര്യാദയുള്ള ചോദ്യം)", "Signal words: at this time tomorrow, at 8 pm"], """
I will be travelling tomorrow morning. | നാളെ രാവിലെ ഞാൻ യാത്രയിലായിരിക്കും.
At 8 pm, we will be having dinner. | രാത്രി 8 മണിക്ക് ഞങ്ങൾ അത്താഴം കഴിക്കുകയായിരിക്കും.
Don't call at ten. I'll be sleeping. | പത്തു മണിക്ക് വിളിക്കരുത്. ഞാൻ ഉറങ്ങുകയായിരിക്കും.
Will you be using the car this evening? | ഇന്ന് വൈകുന്നേരം നീ കാർ ഉപയോഗിക്കുന്നുണ്ടോ?
This time next year, I will be working in Dubai. | അടുത്ത വർഷം ഈ സമയം ഞാൻ ദുബായിൽ ജോലി ചെയ്യുകയായിരിക്കും.
"""),
 ("Future Perfect", "🏁", "ഭാവിയിലെ ഒരു സമയത്തിന് മുമ്പ് പൂർത്തിയായിരിക്കുന്ന കാര്യം.",
  ["Subject + will have + V3", "Signal words: by, by the time, by then", "Negative: will not have + V3"], """
I will have finished the work by 5 pm. | വൈകുന്നേരം 5 മണിക്കുള്ളിൽ ഞാൻ ജോലി തീർത്തിരിക്കും.
By next year, she will have completed her degree. | അടുത്ത വർഷത്തോടെ അവൾ ഡിഗ്രി പൂർത്തിയാക്കിയിരിക്കും.
The train will have left by the time we reach. | നമ്മൾ എത്തുമ്പോഴേക്കും ട്രെയിൻ പോയിട്ടുണ്ടാകും.
Will you have finished dinner by eight? | എട്ടു മണിയോടെ നീ അത്താഴം കഴിച്ചുകഴിഞ്ഞിരിക്കുമോ?
They won't have arrived by noon. | ഉച്ചയോടെ അവർ എത്തിയിട്ടുണ്ടാകില്ല.
"""),
 ("Future Perfect Continuous", "⏳", "ഭാവിയിലെ ഒരു സമയമാകുമ്പോൾ ഒരു പ്രവൃത്തി എത്ര കാലമായി തുടരുന്നു എന്ന് പറയാൻ.",
  ["Subject + will have been + V-ing", "for + കാലയളവ് (for ten years)", "by + സമയം (by December)"], """
By December, I will have been working here for ten years. | ഡിസംബറോടെ ഞാൻ ഇവിടെ ജോലി ചെയ്യാൻ തുടങ്ങിയിട്ട് പത്തു വർഷമാകും.
By 6 pm, she will have been studying for four hours. | വൈകുന്നേരം 6 മണിയാകുമ്പോൾ അവൾ നാലു മണിക്കൂറായി പഠിച്ചുകൊണ്ടിരിക്കുകയായിരിക്കും.
Next month, we will have been living here for two years. | അടുത്ത മാസം ഞങ്ങൾ ഇവിടെ താമസം തുടങ്ങിയിട്ട് രണ്ടു വർഷമാകും.
How long will you have been teaching by then? | അപ്പോഴേക്കും നീ എത്ര കാലമായി പഠിപ്പിക്കുന്നുണ്ടാകും?
"""),
]

tense_lessons = [lesson("tn_00", "12 Tenses at a Glance", "12 Tenses – ഒറ്റനോട്ടത്തിൽ", "grammar", "🗂️", tense_overview,
                        intro="ഒരേ verb (eat) 12 tenses-ലും എങ്ങനെ മാറുന്നു എന്ന് നോക്കൂ. Present, Past, Future – ഓരോന്നിനും Simple, Continuous, Perfect, Perfect Continuous എന്നീ നാല് രൂപങ്ങൾ.",
                        tips=["Simple – V1 / V2 / will + V1", "Continuous – be + V-ing", "Perfect – have / had / will have + V3", "Perfect Continuous – have / had / will have + been + V-ing"])]
for n, (name, emo, intro, tips, block) in enumerate(TENSES, start=1):
    tense_lessons.append(lesson(f"tn_{n:02d}", f"{n}. {name}", name, "grammar", emo, P(block), intro=intro, tips=tips))

tenses = {
    "id": 8, "group": "📘 Complete Grammar", "title": "12 Tenses", "titleMl": "12 കാലങ്ങൾ (Tenses)",
    "subtitle": "Present, Past, Future – ഓരോന്നിന്റെയും 4 രൂപങ്ങൾ, ഘടനയും ഉദാഹരണങ്ങളും",
    "color": "#6D4C41",
    "lessons": tense_lessons,
}

# =====================================================================
# 📘 GRAMMAR ESSENTIALS
# =====================================================================
G = [
 ("gr_parts", "Parts of Speech", "വാക്കുകളുടെ തരങ്ങൾ", "🧱",
  "ഇംഗ്ലീഷിലെ എല്ലാ വാക്കുകളും ഈ തരങ്ങളിൽ ഒന്നിൽ പെടും. ഓരോ വാക്കും വാക്യത്തിൽ എന്ത് ജോലി ചെയ്യുന്നു എന്ന് മനസ്സിലാക്കിയാൽ grammar എളുപ്പമാകും.", None, """
Noun | നാമം – ആൾ, സ്ഥലം, വസ്തു | Ravi bought a car in Kochi. | Ravi, car, Kochi – ഇവ nouns ആണ്.
Pronoun | സർവ്വനാമം – നാമത്തിന് പകരം | She is my friend. | She – pronoun
Verb | ക്രിയ – പ്രവൃത്തി / അവസ്ഥ | The baby sleeps. | sleeps – verb
Adjective | വിശേഷണം – നാമത്തെ വിശേഷിപ്പിക്കുന്നു | It is a big house. | big – adjective
Adverb | ക്രിയാവിശേഷണം – എങ്ങനെ, എപ്പോൾ, എവിടെ | He runs fast. | fast – adverb
Preposition | സ്ഥലം / സമയം / ബന്ധം കാണിക്കുന്നു | The book is on the table. | on – preposition
Conjunction | വാക്കുകളെയും വാക്യങ്ങളെയും ചേർക്കുന്നു | I like tea and coffee. | and – conjunction
Interjection | പെട്ടെന്നുള്ള വികാരം | Wow! What a goal! | Wow – interjection
Article | a, an, the | I saw an elephant. | an – article
"""),
 ("gr_articles", "Articles: a, an, the", "a, an, the – എപ്പോൾ ഏത്?", "🅰️",
  "a, an – ഏതെങ്കിലും ഒന്ന് (ആദ്യമായി പറയുമ്പോൾ). the – പ്രത്യേകമായ ഒന്ന്, നേരത്തെ പറഞ്ഞത്, ഒന്നേയുള്ളതും.",
  ["a – consonant ശബ്ദത്തിന് മുമ്പ് (a book, a university)", "an – vowel ശബ്ദത്തിന് മുമ്പ് (an apple, an hour)", "the – പ്രത്യേകമായത് / ഒന്നേയുള്ളത് (the sun, the book I bought)", "പൊതുവായി പറയുമ്പോൾ article വേണ്ട (I like dogs)"], """
a book | ഒരു പുസ്തകം | I bought a book. | ഞാൻ ഒരു പുസ്തകം വാങ്ങി.
an apple | ഒരു ആപ്പിൾ | She is eating an apple. | അവൾ ഒരു ആപ്പിൾ കഴിക്കുകയാണ്.
an hour | ഒരു മണിക്കൂർ (h ഉച്ചരിക്കില്ല) | I waited for an hour. | ഞാൻ ഒരു മണിക്കൂർ കാത്തിരുന്നു.
a university | ഒരു സർവകലാശാല ('യൂ' ശബ്ദം) | He studies at a university. | അവൻ ഒരു സർവകലാശാലയിൽ പഠിക്കുന്നു.
an engineer | ഒരു എഞ്ചിനീയർ | My brother is an engineer. | എന്റെ ചേട്ടൻ ഒരു എഞ്ചിനീയറാണ്.
the sun | സൂര്യൻ (ഒന്നേയുള്ളൂ) | The sun is very hot today. | ഇന്ന് വെയിലിന് നല്ല ചൂടാണ്.
the book | ആ പുസ്തകം (നേരത്തെ പറഞ്ഞത്) | I bought a book. The book is very interesting. | ഞാൻ ഒരു പുസ്തകം വാങ്ങി. ആ പുസ്തകം വളരെ രസകരമാണ്.
I like dogs. | പൊതുവായി പറയുമ്പോൾ article വേണ്ട – എനിക്ക് നായ്ക്കളെ ഇഷ്ടമാണ്. | Milk is good for health. | പാൽ ആരോഗ്യത്തിന് നല്ലതാണ്.
"""),
 ("gr_plural", "Singular & Plural", "ഏകവചനവും ബഹുവചനവും", "🔢",
  "ഒന്നിൽ കൂടുതൽ ഉള്ളപ്പോൾ നാമത്തിന്റെ രൂപം മാറും. മിക്കതിനും s ചേർത്താൽ മതി, ചിലതിന് പ്രത്യേക രൂപമാണ്.",
  ["സാധാരണ: + s (book – books)", "s, x, ch, sh – + es (box – boxes)", "consonant + y – ies (baby – babies)", "പ്രത്യേക രൂപങ്ങൾ: man – men, child – children"], """
book – books | പുസ്തകം – പുസ്തകങ്ങൾ (+ s) | I have three books. | എനിക്ക് മൂന്ന് പുസ്തകങ്ങളുണ്ട്.
box – boxes | പെട്ടി – പെട്ടികൾ (+ es) | Put the boxes here. | പെട്ടികൾ ഇവിടെ വെക്കൂ.
baby – babies | കുഞ്ഞ് – കുഞ്ഞുങ്ങൾ (y → ies) | The babies are sleeping. | കുഞ്ഞുങ്ങൾ ഉറങ്ങുകയാണ്.
knife – knives | കത്തി – കത്തികൾ (f → ves) | The knives are sharp. | കത്തികൾക്ക് നല്ല മൂർച്ചയുണ്ട്.
man – men | പുരുഷൻ – പുരുഷന്മാർ | Two men are waiting outside. | രണ്ടു പുരുഷന്മാർ പുറത്ത് കാത്തുനിൽക്കുന്നു.
woman – women | സ്ത്രീ – സ്ത്രീകൾ | Many women work here. | ധാരാളം സ്ത്രീകൾ ഇവിടെ ജോലി ചെയ്യുന്നു.
child – children | കുട്ടി – കുട്ടികൾ | The children are playing. | കുട്ടികൾ കളിക്കുകയാണ്.
person – people | ആൾ – ആളുകൾ | Many people came to the wedding. | കല്യാണത്തിന് ധാരാളം ആളുകൾ വന്നു.
tooth – teeth | പല്ല് – പല്ലുകൾ | Brush your teeth. | പല്ല് തേക്കൂ.
foot – feet | പാദം – പാദങ്ങൾ | My feet are tired. | എന്റെ കാലുകൾ കഴയ്ക്കുന്നു.
mouse – mice | എലി – എലികൾ | There are mice in the store room. | സ്റ്റോർ റൂമിൽ എലികളുണ്ട്.
sheep – sheep | ചെമ്മരിയാട് (മാറ്റമില്ല) | The sheep are eating grass. | ചെമ്മരിയാടുകൾ പുല്ല് തിന്നുന്നു.
"""),
 ("gr_quantity", "much, many, some, any…", "അളവ് പറയാൻ – much, many, some, any", "⚖️",
  "എണ്ണാൻ പറ്റുന്നവയും (books, people) എണ്ണാൻ പറ്റാത്തവയും (water, money, sugar) ഉണ്ട്. ഓരോന്നിനും വേറെ വാക്കുകളാണ്.",
  ["many / a few – എണ്ണാവുന്നവ", "much / a little – എണ്ണാൻ പറ്റാത്തവ", "a lot of – രണ്ടിനും", "some – positive വാക്യം, ഓഫർ; any – ചോദ്യം, negative"], """
many | ഒരുപാട് (എണ്ണാവുന്നവ) | How many books do you have? | നിനക്ക് എത്ര പുസ്തകങ്ങളുണ്ട്?
much | ഒരുപാട് (എണ്ണാൻ പറ്റാത്തവ) | How much water do you drink? | നീ എത്ര വെള്ളം കുടിക്കും?
a lot of | ഒരുപാട് (രണ്ടിനും) | She has a lot of friends. | അവൾക്ക് ഒരുപാട് കൂട്ടുകാരുണ്ട്.
some | കുറച്ച് (positive / offer) | Would you like some tea? | കുറച്ച് ചായ വേണോ?
any | ഏതെങ്കിലും / ഒട്ടും (ചോദ്യം / negative) | I don't have any money. | എന്റെ കയ്യിൽ ഒട്ടും പണമില്ല.
a few | കുറച്ച് (എണ്ണാവുന്നവ) | I have a few friends in Delhi. | എനിക്ക് ഡൽഹിയിൽ കുറച്ച് കൂട്ടുകാരുണ്ട്.
a little | കുറച്ച് (എണ്ണാൻ പറ്റാത്തവ) | Add a little salt. | കുറച്ച് ഉപ്പ് ചേർക്കൂ.
few | വളരെ കുറച്ച് മാത്രം (എണ്ണാവുന്നവ) | Few people came. | വളരെ കുറച്ച് ആളുകളേ വന്നുള്ളൂ.
little | വളരെ കുറച്ച് മാത്രം | We have little time. | നമുക്ക് സമയം വളരെ കുറവാണ്.
enough | ആവശ്യത്തിന് | We have enough food. | നമുക്ക് ആവശ്യത്തിന് ഭക്ഷണമുണ്ട്.
"""),
 ("gr_there_is", "There is / There are", "There is / There are – ഉണ്ട്", "📍",
  "ഒരിടത്ത് എന്തെങ്കിലും 'ഉണ്ട്' എന്ന് പറയാൻ There is (ഒന്ന്), There are (പലത്).",
  ["There is + ഒന്ന് / എണ്ണാൻ പറ്റാത്തത്", "There are + പലത്", "Question: Is there…? / Are there…?", "Past: There was / were, Future: There will be"], """
There is a temple near my house. | എന്റെ വീടിനടുത്ത് ഒരു അമ്പലമുണ്ട്.
There are many shops in Kaniyapuram. | കണിയാപുരത്ത് ധാരാളം കടകളുണ്ട്.
Is there an ATM nearby? | അടുത്ത് എടിഎം ഉണ്ടോ?
Are there any buses to Kollam? | കൊല്ലത്തേക്ക് ബസ് ഉണ്ടോ?
There isn't any milk in the fridge. | ഫ്രിഡ്ജിൽ ഒട്ടും പാലില്ല.
There was a big crowd at the festival. | ഉത്സവത്തിന് വലിയ തിരക്കുണ്ടായിരുന്നു.
There will be a meeting tomorrow. | നാളെ ഒരു മീറ്റിംഗ് ഉണ്ടാകും.
There is no need to worry. | പേടിക്കേണ്ട കാര്യമില്ല.
"""),
 ("gr_compare", "Comparing: -er, -est", "താരതമ്യം – bigger, biggest", "📏",
  "രണ്ടെണ്ണം താരതമ്യം ചെയ്യാൻ -er / more + than. എല്ലാത്തിലും ഏറ്റവും എന്ന് പറയാൻ the -est / the most.",
  ["ചെറിയ വാക്ക്: tall – taller – tallest", "വലിയ വാക്ക്: beautiful – more beautiful – most beautiful", "പ്രത്യേക രൂപം: good – better – best, bad – worse – worst", "as … as – അത്രയും"], """
tall – taller – tallest | ഉയരം – കൂടുതൽ ഉയരം – ഏറ്റവും ഉയരം | Ravi is taller than Anu. | രവിക്ക് അനുവിനേക്കാൾ ഉയരമുണ്ട്.
big – bigger – biggest | വലുത് – കൂടുതൽ വലുത് – ഏറ്റവും വലുത് | The elephant is the biggest animal in the zoo. | മൃഗശാലയിലെ ഏറ്റവും വലിയ മൃഗം ആനയാണ്.
good – better – best | നല്ലത് – കൂടുതൽ നല്ലത് – ഏറ്റവും നല്ലത് | This is the best hotel in town. | ഇതാണ് പട്ടണത്തിലെ ഏറ്റവും നല്ല ഹോട്ടൽ.
bad – worse – worst | മോശം – കൂടുതൽ മോശം – ഏറ്റവും മോശം | The traffic is worse today. | ഇന്ന് ട്രാഫിക് കൂടുതൽ മോശമാണ്.
beautiful – more beautiful – most beautiful | ഭംഗി – കൂടുതൽ ഭംഗി – ഏറ്റവും ഭംഗി | Munnar is the most beautiful place I have seen. | ഞാൻ കണ്ടതിൽ ഏറ്റവും ഭംഗിയുള്ള സ്ഥലം മൂന്നാറാണ്.
cheap – cheaper – cheapest | വില കുറവ് – കൂടുതൽ വില കുറവ് – ഏറ്റവും വില കുറവ് | This shop is cheaper than that one. | ആ കടയേക്കാൾ ഈ കടയിൽ വില കുറവാണ്.
as … as | അത്രയും | He is as tall as his father. | അവന് അച്ഛന്റെ അത്രയും ഉയരമുണ്ട്.
not as … as | അത്രയും ഇല്ല | This phone is not as costly as that one. | ഈ ഫോണിന് അതിന്റെ അത്രയും വിലയില്ല.
"""),
 ("gr_adverbs", "Adverbs", "Adverbs – എങ്ങനെ, എപ്പോൾ, എത്ര തവണ", "🏃",
  "ഒരു പ്രവൃത്തി എങ്ങനെ, എപ്പോൾ, എത്ര തവണ എന്ന് പറയുന്ന വാക്കുകൾ. Adjective + ly = adverb (slow → slowly).",
  ["എങ്ങനെ: slowly, quickly, carefully, well", "എത്ര തവണ: always, usually, sometimes, never (verb-ന് മുമ്പ്)", "എപ്പോൾ: already, still, soon"], """
slowly | പതുക്കെ | Please speak slowly. | ദയവായി പതുക്കെ സംസാരിക്കൂ.
quickly | വേഗം | Come quickly! | വേഗം വരൂ!
carefully | ശ്രദ്ധയോടെ | Drive carefully. | ശ്രദ്ധിച്ച് വണ്ടി ഓടിക്കൂ.
well | നന്നായി | She sings well. | അവൾ നന്നായി പാടും.
always | എപ്പോഴും | I always wake up early. | ഞാൻ എപ്പോഴും നേരത്തെ എഴുന്നേൽക്കും.
usually | സാധാരണയായി | We usually go out on Sundays. | ഞായറാഴ്ചകളിൽ ഞങ്ങൾ സാധാരണ പുറത്ത് പോകും.
sometimes | ചിലപ്പോൾ | Sometimes I cook dinner. | ചിലപ്പോൾ ഞാൻ അത്താഴം ഉണ്ടാക്കും.
never | ഒരിക്കലും ഇല്ല | He never tells lies. | അവൻ ഒരിക്കലും കള്ളം പറയില്ല.
already | ഇതിനകം | I have already paid. | ഞാൻ ഇതിനകം പണം അടച്ചു.
still | ഇപ്പോഴും | She is still sleeping. | അവൾ ഇപ്പോഴും ഉറങ്ങുകയാണ്.
soon | ഉടൻ | I will be back soon. | ഞാൻ ഉടൻ തിരിച്ചുവരാം.
almost | ഏകദേശം | I am almost ready. | ഞാൻ ഏകദേശം റെഡിയായി.
"""),
 ("gr_conjunctions", "Conjunctions", "വാക്യങ്ങൾ ചേർക്കാൻ – and, but, because…", "🔗",
  "രണ്ട് വാക്യങ്ങളെ ചേർത്ത് ഒരു നീണ്ട വാക്യമാക്കാൻ conjunctions സഹായിക്കും. സംസാരം ഒഴുക്കോടെയാകാൻ ഇവ വളരെ പ്രധാനമാണ്.", None, """
and | ഉം / കൂടാതെ | I bought rice and vegetables. | ഞാൻ അരിയും പച്ചക്കറികളും വാങ്ങി.
but | പക്ഷേ | He is rich, but he is not happy. | അവൻ പണക്കാരനാണ്, പക്ഷേ സന്തോഷവാനല്ല.
or | അല്ലെങ്കിൽ | Tea or coffee? | ചായയോ കാപ്പിയോ?
so | അതുകൊണ്ട് | It was raining, so we stayed home. | മഴ പെയ്തിരുന്നു, അതുകൊണ്ട് ഞങ്ങൾ വീട്ടിലിരുന്നു.
because | കാരണം | I am late because the bus was late. | ബസ് വൈകിയതുകൊണ്ടാണ് ഞാൻ വൈകിയത്.
when | -ുമ്പോൾ | Call me when you reach. | എത്തുമ്പോൾ എന്നെ വിളിക്കൂ.
if | -ാൽ / എങ്കിൽ | If you are free, come home. | ഫ്രീ ആണെങ്കിൽ വീട്ടിലേക്ക് വാ.
although | എങ്കിലും | Although it was raining, he came. | മഴ പെയ്തിരുന്നെങ്കിലും അവൻ വന്നു.
until | വരെ | Wait until I come. | ഞാൻ വരുന്നത് വരെ കാത്തിരിക്കൂ.
before | മുമ്പ് | Brush your teeth before you sleep. | ഉറങ്ങുന്നതിന് മുമ്പ് പല്ല് തേക്കൂ.
while | -ുമ്പോൾ (ഒരേ സമയം) | Don't talk while eating. | കഴിക്കുമ്പോൾ സംസാരിക്കരുത്.
either … or | ഒന്നുകിൽ … അല്ലെങ്കിൽ | You can either call or text me. | ഒന്നുകിൽ വിളിക്കാം, അല്ലെങ്കിൽ മെസേജ് അയക്കാം.
"""),
 ("gr_questions", "Making Questions", "ചോദ്യങ്ങൾ ഉണ്ടാക്കാൻ", "❓",
  "ഇംഗ്ലീഷിൽ ചോദ്യം ഉണ്ടാക്കാൻ auxiliary verb subject-ന് മുന്നിലേക്ക് വരും. WH ചോദ്യങ്ങളിൽ WH word ഏറ്റവും മുന്നിൽ.",
  ["Yes/No: Auxiliary + Subject + Verb? (Are you…? Do you…? Can you…?)", "WH: WH word + Auxiliary + Subject + Verb? (Where do you live?)", "Auxiliary ഇല്ലെങ്കിൽ do / does / did ചേർക്കുക"], """
Are you okay? | നിനക്ക് കുഴപ്പമൊന്നുമില്ലല്ലോ?
Do you live near here? | നീ ഇവിടെ അടുത്താണോ താമസിക്കുന്നത്?
Did she call you? | അവൾ നിന്നെ വിളിച്ചോ?
Can you drive? | നിനക്ക് ഡ്രൈവ് ചെയ്യാൻ അറിയാമോ?
What are you doing? | നീ എന്ത് ചെയ്യുകയാണ്?
Where did you buy this? | ഇത് നീ എവിടെ നിന്നാണ് വാങ്ങിയത്?
Why didn't you come? | നീ എന്താ വരാതിരുന്നത്?
How long will it take? | എത്ര സമയം എടുക്കും?
Who told you? | നിന്നോട് ആരാണ് പറഞ്ഞത്?
Which one do you want? | നിനക്ക് ഏതാണ് വേണ്ടത്?
"""),
 ("gr_tags", "Question Tags", "Question Tags – അല്ലേ?", "🏷️",
  "വാക്യത്തിന്റെ അവസാനം 'അല്ലേ?' എന്ന അർത്ഥത്തിൽ ചേർക്കുന്ന ചെറിയ ചോദ്യം. സംസാരത്തിൽ വളരെ സാധാരണം.",
  ["Positive വാക്യം → negative tag (It's nice, isn't it?)", "Negative വാക്യം → positive tag (He didn't call, did he?)", "വാക്യത്തിലെ auxiliary തന്നെ tag-ൽ", "I am → aren't I?, Let's → shall we?"], """
It's a nice day, isn't it? | നല്ല ദിവസം, അല്ലേ?
You are coming, aren't you? | നീ വരുന്നുണ്ട്, അല്ലേ?
She can drive, can't she? | അവൾക്ക് ഡ്രൈവ് ചെയ്യാൻ അറിയാം, അല്ലേ?
He didn't call, did he? | അവൻ വിളിച്ചില്ല, അല്ലേ?
You like tea, don't you? | നിനക്ക് ചായ ഇഷ്ടമാണ്, അല്ലേ?
They have left, haven't they? | അവർ പോയി, അല്ലേ?
Let's go, shall we? | നമുക്ക് പോകാം, അല്ലേ?
I am right, aren't I? | ഞാൻ പറഞ്ഞത് ശരിയാണ്, അല്ലേ?
"""),
 ("gr_reported", "Reported Speech", "മറ്റൊരാൾ പറഞ്ഞത് പറയാൻ", "🗨️",
  "മറ്റൊരാൾ പറഞ്ഞ കാര്യം നമ്മൾ മറ്റൊരാളോട് പറയുമ്പോൾ (അവൻ പറഞ്ഞു …എന്ന്) tense ഒരു പടി പിന്നോട്ട് പോകും. ഓരോ കാർഡിലും ഉദാഹരണമായി അയാൾ നേരിട്ട് പറഞ്ഞ വാക്യവും ഉണ്ട്.",
  ["am / is → was, are → were", "will → would, can → could", "Present → Past, Past → had + V3", "ചോദ്യം: asked if / whether …, asked where …", "നിർദ്ദേശം: told me to …, told me not to …"], """
He said that he was tired. | തനിക്ക് ക്ഷീണമാണെന്ന് അവൻ പറഞ്ഞു. | He said, "I am tired." | അവൻ പറഞ്ഞു: "എനിക്ക് ക്ഷീണമാണ്."
She told me that she would come. | വരാമെന്ന് അവൾ എന്നോട് പറഞ്ഞു. | She said, "I will come." | അവൾ പറഞ്ഞു: "ഞാൻ വരാം."
He asked me where I lived. | ഞാൻ എവിടെയാണ് താമസിക്കുന്നതെന്ന് അവൻ ചോദിച്ചു. | He asked, "Where do you live?" | അവൻ ചോദിച്ചു: "നീ എവിടെയാണ് താമസിക്കുന്നത്?"
She asked if I was hungry. | എനിക്ക് വിശക്കുന്നുണ്ടോ എന്ന് അവൾ ചോദിച്ചു. | She asked, "Are you hungry?" | അവൾ ചോദിച്ചു: "നിനക്ക് വിശക്കുന്നുണ്ടോ?"
The teacher told us to sit down. | ഇരിക്കാൻ ടീച്ചർ ഞങ്ങളോട് പറഞ്ഞു. | The teacher said, "Sit down." | ടീച്ചർ പറഞ്ഞു: "ഇരിക്കൂ."
Amma told me not to go out. | പുറത്ത് പോകരുതെന്ന് അമ്മ എന്നോട് പറഞ്ഞു. | Amma said, "Don't go out." | അമ്മ പറഞ്ഞു: "പുറത്ത് പോകരുത്."
He said that he had finished the work. | ജോലി തീർത്തെന്ന് അവൻ പറഞ്ഞു. | He said, "I have finished the work." | അവൻ പറഞ്ഞു: "ഞാൻ ജോലി തീർത്തു."
"""),
 ("gr_gerund", "-ing or to + verb?", "Gerund & Infinitive – reading / to read", "🔀",
  "ചില verb-കൾക്ക് ശേഷം verb-ing വരും, ചിലതിന് ശേഷം to + verb വരും. ഇത് ശീലമാക്കിയാൽ വലിയ തെറ്റുകൾ ഒഴിവാക്കാം.",
  ["verb-ing: enjoy, finish, stop, mind, avoid, like + preposition-ന് ശേഷം", "to + verb: want, need, decide, plan, hope, forget, learn", "ഒരു കാര്യത്തിന് വേണ്ടി: to + verb (went to buy)"], """
I like reading. | എനിക്ക് വായിക്കാൻ ഇഷ്ടമാണ്.
I want to learn English. | എനിക്ക് ഇംഗ്ലീഷ് പഠിക്കണം.
Swimming is good exercise. | നീന്തൽ നല്ല വ്യായാമമാണ്.
She decided to join the course. | കോഴ്സിൽ ചേരാൻ അവൾ തീരുമാനിച്ചു.
Stop talking, please. | ദയവായി സംസാരം നിർത്തൂ.
I am interested in learning music. | സംഗീതം പഠിക്കാൻ എനിക്ക് താൽപ്പര്യമുണ്ട്.
He went to the shop to buy milk. | പാൽ വാങ്ങാൻ അവൻ കടയിൽ പോയി.
I'm looking forward to meeting you. | നിങ്ങളെ കാണാൻ ഞാൻ കാത്തിരിക്കുന്നു.
I forgot to bring my bag. | ബാഗ് കൊണ്ടുവരാൻ ഞാൻ മറന്നു.
"""),
 ("gr_imperative", "Commands & Let's", "നിർദ്ദേശങ്ങൾ – Come, Don't, Let's", "👉",
  "ആരോടെങ്കിലും എന്തെങ്കിലും ചെയ്യാൻ പറയാൻ verb കൊണ്ട് തുടങ്ങിയാൽ മതി. വേണ്ട എന്ന് പറയാൻ Don't. നമുക്ക് ഒരുമിച്ച് ചെയ്യാൻ Let's.",
  ["Verb + … (Sit down.)", "Don't + verb (Don't worry.)", "Let's + verb – നമുക്ക് … (Let's go.)", "Let me + verb – ഞാൻ … ചെയ്യട്ടെ / ചെയ്യാം"], """
Come here. | ഇവിടെ വരൂ.
Please sit down. | ദയവായി ഇരിക്കൂ.
Don't worry. | പേടിക്കേണ്ട.
Don't be late. | വൈകരുത്.
Let's go. | നമുക്ക് പോകാം.
Let's not argue. | നമുക്ക് തർക്കിക്കേണ്ട.
Let me help you. | ഞാൻ സഹായിക്കാം.
Let me think. | ഞാൻ ഒന്ന് ആലോചിക്കട്ടെ.
Let him speak. | അവൻ പറയട്ടെ.
Be careful. | സൂക്ഷിക്കണം.
"""),
]

grammar_essentials = {
    "id": 9, "group": "📘 Complete Grammar", "title": "Grammar Essentials", "titleMl": "പ്രധാന ഗ്രാമർ",
    "subtitle": "Parts of speech, a/an/the, plural, much/many, comparison, conjunctions, tags, reported speech…",
    "color": "#546E7A",
    "lessons": [lesson(i, t, tm, "grammar", e, P(b), intro=intro, tips=tips) for (i, t, tm, e, intro, tips, b) in G],
}

SECTIONS = [spoken_phrases, sentence_patterns, auxiliaries, tenses, grammar_essentials]
