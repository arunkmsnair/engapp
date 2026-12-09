"""Helpers shared by build_lessons.py and family_content.py"""

def w(en, pron, ml, emoji="", ex="", exMl=""):
    d = {"en": en, "ml": ml}
    if pron: d["pron"] = pron
    if emoji: d["emoji"] = emoji
    if ex: d["ex"] = ex
    if exMl: d["exMl"] = exMl
    return d

def c(speaker, en, ml, pron=""):
    d = {"speaker": speaker, "en": en, "ml": ml}
    if pron: d["pron"] = pron
    return d

def lesson(id, title, titleMl, type, emoji, items, intro="", tips=None):
    d = {"id": id, "title": title, "titleMl": titleMl, "type": type, "emoji": emoji, "items": items}
    if intro: d["intro"] = intro
    if tips: d["tips"] = tips
    return d
