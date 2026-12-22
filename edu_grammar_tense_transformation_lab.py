"""Grammar Tense Transformation Lab - conjugate verbs and rewrite sentences."""
import re

# base: (past, past participle)
IRREGULAR = {
    "go": ("went", "gone"), "eat": ("ate", "eaten"), "write": ("wrote", "written"),
    "see": ("saw", "seen"), "take": ("took", "taken"), "begin": ("began", "begun"),
    "teach": ("taught", "taught"), "buy": ("bought", "bought"),
    "run": ("ran", "run"), "speak": ("spoke", "spoken"), "give": ("gave", "given"),
    "break": ("broke", "broken"), "choose": ("chose", "chosen"),
    "drive": ("drove", "driven"), "forget": ("forgot", "forgotten"),
    "sing": ("sang", "sung"), "swim": ("swam", "swum"), "make": ("made", "made"),
}
VOWELS = set("aeiou")
TENSES = ["present_simple", "past_simple", "present_continuous",
          "past_continuous", "present_perfect", "future_simple"]


def _double_final(base):
    """True for short CVC verbs like stop/plan that double the last letter."""
    return (len(base) >= 3 and base[-1] not in VOWELS | {"w", "x", "y"}
            and base[-2] in VOWELS and base[-3] not in VOWELS
            and sum(c in VOWELS for c in base) == 1)


def past_forms(base):
    if base in IRREGULAR:
        return IRREGULAR[base]
    if base.endswith("e"):
        past = base + "d"
    elif base.endswith("y") and base[-2] not in VOWELS:
        past = base[:-1] + "ied"
    elif _double_final(base):
        past = base + base[-1] + "ed"
    else:
        past = base + "ed"
    return past, past


def ing_form(base):
    if base.endswith("ie"):
        return base[:-2] + "ying"
    if base.endswith("e") and base not in {"be", "see", "agree"}:
        return base[:-1] + "ing"
    if _double_final(base):
        return base + base[-1] + "ing"
    return base + "ing"


def third_person(base):
    if base.endswith(("s", "x", "z", "ch", "sh")):
        return base + "es"
    if base.endswith("y") and base[-2] not in VOWELS:
        return base[:-1] + "ies"
    return base + "s"


def conjugate(base, tense, subject="she"):
    """Return the verb phrase for a subject in the given tense."""
    third = subject.lower() in {"he", "she", "it"}
    plural = subject.lower() in {"we", "they", "you"}
    past, participle = past_forms(base)
    if tense == "present_simple":
        return third_person(base) if third else base
    if tense == "past_simple":
        return past
    if tense == "present_continuous":
        be = "is" if third else ("are" if plural else "am")
        return f"{be} {ing_form(base)}"
    if tense == "past_continuous":
        return f"{'were' if plural or subject.lower() == 'you' else 'was'} {ing_form(base)}"
    if tense == "present_perfect":
        return f"{'has' if third else 'have'} {participle}"
    if tense == "future_simple":
        return f"will {base}"
    raise ValueError(f"unknown tense: {tense}")


def transform(sentence, base, from_tense, to_tense, subject="she"):
    """Swap the verb phrase inside a simple sentence for another tense."""
    old = conjugate(base, from_tense, subject)
    new = conjugate(base, to_tense, subject)
    pattern = re.compile(re.escape(old), re.IGNORECASE)
    if not pattern.search(sentence):
        raise ValueError(f"verb phrase {old!r} not found in sentence")
    result = pattern.sub(new, sentence, count=1)
    return result[0].upper() + result[1:]


def negative(base, tense, subject="she"):
    third = subject.lower() in {"he", "she", "it"}
    past, participle = past_forms(base)
    forms = {
        "present_simple": f"{'does' if third else 'do'} not {base}",
        "past_simple": f"did not {base}",
        "present_continuous": conjugate(base, tense, subject).replace(
            " ", " not ", 1),
        "present_perfect": f"{'has' if third else 'have'} not {participle}",
        "future_simple": f"will not {base}",
    }
    if tense not in forms:
        raise ValueError(f"negative not supported for {tense}")
    return forms[tense]


def question(base, tense, subject="she"):
    third = subject.lower() in {"he", "she", "it"}
    _, participle = past_forms(base)
    if tense == "present_simple":
        return f"{'Does' if third else 'Do'} {subject} {base}?"
    if tense == "past_simple":
        return f"Did {subject} {base}?"
    if tense == "present_perfect":
        return f"{'Has' if third else 'Have'} {subject} {participle}?"
    if tense == "future_simple":
        return f"Will {subject} {base}?"
    raise ValueError(f"question not supported for {tense}")


def conjugation_table(base, subject="she"):
    return {tense: conjugate(base, tense, subject) for tense in TENSES}


def demo():
    for verb in ["write", "study", "stop", "watch"]:
        print(f"\nVerb: {verb} (subject: she)")
        for tense, phrase in conjugation_table(verb).items():
            print(f"  {tense:<20} she {phrase}")
    print("\nTransformations:")
    original = "She writes a letter every week."
    for target in TENSES:
        print(f"  -> {target:<20} "
              f"{transform(original, 'write', 'present_simple', target)}")
    print("\nNegatives and questions for 'go':")
    for tense in ["present_simple", "past_simple", "present_perfect", "future_simple"]:
        print(f"  {tense:<18} negative: she {negative('go', tense)}"
              f"   question: {question('go', tense)}")
    print("\nSpelling checks:")
    for verb in ["plan", "die", "make", "try", "play", "fix"]:
        print(f"  {verb}: past={past_forms(verb)[0]}, -ing={ing_form(verb)}, "
              f"he/she={third_person(verb)}")


if __name__ == "__main__":
    demo()
