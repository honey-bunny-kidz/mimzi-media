"""Mimzi season 2 (Dec 2026 – Jan 2027): 28 maths, phonics and logical-thinking episodes (mz101–mz128)."""
import json, datetime, random

_src = open("gen.py").read()
exec(_src[:_src.index("# ------------------------------------------------------------------ 02 Letters")])

BG_M, BG_P, BG_L = "mz_playroom", "mz_garden", "mz_bedroom"
FOOT = ("\n\n💛 Share with a parent who'd love this, and subscribe to Mimzi for more toddler learning videos!\n\n"
        "Mimzi – Little Learners, Big Dreams. Made for toddlers and preschoolers (ages 1–4) and their parents and caregivers.")


def Q(bg, card, q, a, wide=False, reveal=None, think=2.4, i=0, extra=None):
    """A question round: card + question + thinking pause; answer (optionally on a reveal card) + Teddy's cheer."""
    out = [S(bg, trio(card, wide), [L(N, q, think)])]
    ans = [L(M, a)] + (extra or []) + [L(T, CHEERS[i % len(CHEERS)])]
    if reveal:
        out.append(S(bg, trio(reveal, wide), ans, lead=0.25))
    else:
        out[0]["lines"] += ans
    return out


def wide(cid):
    k = cid.split(":")[0]
    return k in ("add", "sub", "cmp", "pat", "ord", "len", "ph", "cvc", "sort", "o", "seq") or (k == "grid" and len(cid.split(":")[1].split(",")) > 4)


PENDING = []


def mk(num, slug, title, desc, tags, thumb, scenes):
    PENDING.append((num, slug, title, desc, tags, thumb, scenes))


def hello(bg, banner, line, prop=None):
    return intro(bg, banner, [L(MW, "Hi friends! I'm Mimzi, and this is Teddy!"), L(T, "Hello, hello!"), L(MW, line)], prop=prop)


def bye(bg, teaser, extra=None, prop=None):
    return outro(bg, teaser, extra, prop=prop)


# ================================================================== MATHS
def m_count(num, lo, hi, objs, title, teaser):
    bg = BG_M
    sc = [hello(bg, f"Count {lo} to {hi}!", f"Let's count from {NUMW[lo]} to {NUMW[hi]}. Get your fingers ready!", prop=f"ten:{hi}")]
    for n in range(lo, hi + 1):
        o = objs[(n - lo) % len(objs)]
        count = ", ".join(NUMW[k] for k in range(1, n + 1)).capitalize()
        sc.append(S(bg, trio(f"ten:{n}"), [L(N, f"This is number {NUMW[n]}.", 0.5), L(N, f"Show me {NUMW[n]} fingers!", 1.8), L(M, f"{count}!")]))
        sc.append(S(bg, trio(f"n:{n}:{o}"), [L(N, "Now let's count these.", 0.3), L(M, f"{count}!"), L(T, f"{NUMW[n].capitalize()}! Well done!")]))
    sc.append(S(bg, duo(), [L(MW, "Now a counting game! How many can you see?"), clap(T)]))
    order = list(range(lo, hi + 1))
    random.Random(num).shuffle(order)
    for i, n in enumerate(order):
        o = objs[(i + 2) % len(objs)]
        sc += Q(bg, f"n:{n}:{o}", "How many? Let's count!", f"{NUMW[n].capitalize()}!", i=i)
    sc.append(bye(bg, teaser, [L(MW, f"We counted from {NUMW[lo]} to {NUMW[hi]}!")]))
    return sc


def ep_maths():
    mk(1, "count_1_5", "Count 1 to 5 for Toddlers | Learn Numbers with Mimzi",
       "Count from one to five with Mimzi and Teddy! Ten frames, finger counting and a fun how-many game for toddlers.",
       ["Counting", "Numbers1To5", "LearnNumbers", "ToddlerMaths", "ToddlerLearning", "Mimzi"], th("Count 1–5!", "Toddler Maths", "ten:5"),
       m_count(1, 1, 5, ["apple", "duck", "star", "ball", "balloon"], "", "Next time, let's learn letter sounds!"))
    mk(4, "count_6_10", "Count 6 to 10 for Toddlers | Learn Numbers with Mimzi",
       "Count from six to ten with Mimzi and Teddy! Ten frames, finger counting and a fun how-many game for little learners.",
       ["Counting", "Numbers6To10", "LearnNumbers", "ToddlerMaths", "ToddlerLearning", "Mimzi"], th("Count to 10!", "Toddler Maths", "ten:8"),
       m_count(4, 6, 10, ["fish", "heart", "block", "car", "chick"], "", "Next time, more letter sounds!"))

    bg = BG_M
    sc = [hello(bg, "More or Fewer?", "Let's find which side has more!", prop="cmp:2:5:apple")]
    pairs = [(2, 5, "apple"), (4, 1, "duck"), (3, 6, "star"), (5, 2, "balloon"), (1, 3, "fish"), (6, 4, "ball"), (2, 4, "car"), (5, 3, "heart")]
    for i, (a, b, o) in enumerate(pairs):
        more = "this side" if a > b else "that side"
        side = "left" if a > b else "right"
        sc += Q(bg, f"cmp:{a}:{b}:{o}", "Which side has more?", f"The {side} side! It has {NUMW[max(a, b)]}.", wide=True, i=i,
                extra=[L(N, f"{NUMW[min(a, b)].capitalize()} is fewer.")])
    sc.append(bye(bg, "Next time, more letter sounds!", [L(MW, "More and fewer! We know them both!")]))
    mk(7, "more_or_fewer", "More or Fewer? | Comparing Numbers for Toddlers",
       "Which side has more? Mimzi and Teddy compare groups of apples, ducks, stars and more in an easy maths game for toddlers.",
       ["MoreOrLess", "ComparingNumbers", "ToddlerMaths", "EarlyMaths", "ToddlerLearning", "Mimzi"], th("More or Fewer?", "Maths Game", "cmp:2:5:apple"), sc)

    sc = [hello(bg, "One More!", "When we add one more, the number gets bigger!", prop="add:2:1:apple:=")]
    for i, (a, o) in enumerate([(1, "apple"), (2, "duck"), (3, "star"), (4, "ball"), (5, "balloon"), (6, "fish"), (7, "heart"), (8, "car")]):
        sc.append(S(bg, trio(f"n:{a}:{o}"), [L(N, f"Here are {NUMW[a]}." if a > 1 else "Here is one.", 0.5), L(N, "Now add one more!", 0.4)]))
        sc += Q(bg, f"add:{a}:1:{o}", "How many now?", f"{NUMW[a + 1].capitalize()}! {NUMW[a].capitalize()} and one more makes {NUMW[a + 1]}!",
                wide=True, reveal=f"add:{a}:1:{o}:=", i=i)
    sc.append(bye(bg, "Next time, more letter sounds!", [L(MW, "One more, one more! Numbers grow and grow!")]))
    mk(10, "one_more", "One More! | Early Addition for Toddlers with Mimzi",
       "Add one more! Mimzi and Teddy add one more apple, duck, star and ball, so toddlers learn that numbers grow by one.",
       ["OneMore", "EarlyAddition", "ToddlerMaths", "Counting", "ToddlerLearning", "Mimzi"], th("One More!", "Early Addition", "add:2:1:apple:="), sc)

    sc = [hello(bg, "Let's Add!", "Let's put things together and count them all!", prop="add:2:2:apple:=")]
    for i, (a, b, o) in enumerate([(1, 1, "apple"), (2, 1, "duck"), (2, 2, "star"), (3, 1, "ball"), (1, 3, "fish"), (3, 2, "balloon"), (2, 3, "heart"), (4, 1, "car")]):
        sc += Q(bg, f"add:{a}:{b}:{o}", f"{NUMW[a].capitalize()} plus {NUMW[b]}. How many altogether?",
                f"{NUMW[a + b].capitalize()}! {NUMW[a].capitalize()} plus {NUMW[b]} makes {NUMW[a + b]}!", wide=True, reveal=f"add:{a}:{b}:{o}:=", i=i, think=2.8)
    sc.append(bye(bg, "Next time, more letter sounds!", [L(MW, "Adding is so much fun!")]))
    mk(13, "adding_to_5", "Simple Addition for Toddlers | Adding Up to 5 with Mimzi",
       "Let's add! Mimzi and Teddy put apples, ducks and stars together and count them all. Easy addition up to five for little learners.",
       ["Addition", "AddingForKids", "ToddlerMaths", "EarlyMaths", "ToddlerLearning", "Mimzi"], th("Let's Add!", "1 + 1 = 2", "add:2:2:apple:="), sc)

    sc = [hello(bg, "Taking Away!", "When we take some away, how many are left?", prop="sub:3:1:balloon:=")]
    for i, (a, b, o) in enumerate([(2, 1, "apple"), (3, 1, "balloon"), (4, 2, "duck"), (5, 1, "star"), (3, 2, "fish"), (5, 2, "ball"), (4, 1, "cake"), (5, 3, "heart")]):
        sc += Q(bg, f"sub:{a}:{b}:{o}", f"{NUMW[a].capitalize()} take away {NUMW[b]}. How many are left?",
                f"{NUMW[a - b].capitalize()}! {NUMW[a].capitalize()} take away {NUMW[b]} leaves {NUMW[a - b]}.", wide=True, reveal=f"sub:{a}:{b}:{o}:=", i=i, think=2.8)
    sc.append(bye(bg, "Next time, more letter sounds!", [L(MW, "Taking away, we did it!")]))
    mk(16, "taking_away", "Taking Away for Toddlers | Easy Subtraction with Mimzi",
       "How many are left? Mimzi and Teddy take away balloons, apples and ducks. Gentle subtraction up to five for toddlers and preschoolers.",
       ["Subtraction", "TakingAway", "ToddlerMaths", "EarlyMaths", "ToddlerLearning", "Mimzi"], th("Take Away!", "How Many Left?", "sub:3:1:balloon"), sc)

    sc = [hello(bg, "Countdown 10 to 1!", "Let's count backwards and blast off in a rocket!", prop="w:rocket")]
    for rnd in range(2):
        if rnd == 1:
            sc.append(S(bg, duo(), [L(MW, "That was so much fun! Let's do it again, a little faster!"), L(T, "Ready, set!")]))
        for n in range(10, 0, -1):
            sc.append(S(bg, trio(f"nn:{n}"), [L(N, f"{NUMW[n].capitalize()}!", 0.3 if rnd else 0.6)] + ([L(M, f"{NUMW[n].capitalize()}!")] if rnd == 0 else []),
                        lead=0.25, tail=0.3))
        sc.append(S(bg, trio("w:rocket"), [L(MW, "Blast off!"), L(T, "Whoosh! Up, up, up to the stars!")]))
    sc += Q(bg, "nn:5", "What number comes after six when we count down?", "Five!", i=1)
    sc += Q(bg, "nn:1", "What is the last number before blast off?", "One!", i=2)
    sc.append(bye(bg, "Next time, let's find rhyming words!", [L(MW, "Ten, nine, eight... blast off! We did it!")]))
    mk(19, "countdown_rocket", "Countdown 10 to 1 for Toddlers | Rocket Blast Off with Mimzi",
       "Ten, nine, eight... blast off! Mimzi and Teddy count backwards from ten to one and launch a rocket to the stars.",
       ["Countdown", "CountingBackwards", "Numbers", "ToddlerMaths", "ToddlerLearning", "Mimzi"], th("Blast Off!", "Count 10 to 1", "w:rocket"), sc)

    sc = [hello(bg, "First, Second, Third!", "Let's have a race and see who comes first!", prop="ord:rabbit,turtle,snail")]
    races = [("rabbit,turtle,snail", ["rabbit", "turtle", "snail"]), ("car,horse,duck", ["car", "horse", "duck"]), ("dog,cat,mouse", ["dog", "cat", "mouse"]),
             ("monkey,elephant,turtle", ["monkey", "elephant", "turtle"])]
    for i, (ids, names) in enumerate(races):
        sc.append(S(bg, trio(f"ord:{ids}", True), [L(N, "Ready, set, go! The race is finished!", 0.6), L(N, f"The {names[0]} is first.", 0.3),
                                                  L(N, f"The {names[1]} is second.", 0.3), L(N, f"The {names[2]} is third.", 0.3)]))
        sc += Q(bg, f"ord:{ids}", "Who came first?" if i % 2 == 0 else "Who came third?", f"The {names[0]}!" if i % 2 == 0 else f"The {names[2]}!", wide=True, i=i)
    sc.append(S(bg, duo(), [L(MW, "First, second, third! Hooray for everyone!"), clap(T)]))
    sc.append(bye(bg, "Next time, an I spy sounds game!", [L(T, "Everyone did their best!")]))
    mk(22, "first_second_third", "First, Second, Third | Ordinal Numbers for Toddlers with Mimzi",
       "Who came first? Mimzi and Teddy watch fun animal races and learn first, second and third. Early ordinal numbers for little learners.",
       ["OrdinalNumbers", "FirstSecondThird", "ToddlerMaths", "EarlyMaths", "ToddlerLearning", "Mimzi"], th("Who's First?", "1st 2nd 3rd", "ord:rabbit,turtle,snail"), sc)

    sc = [hello(bg, "Long and Short, Tall and Short!", "Let's measure! Is it long or short? Tall or short?", prop="len:long")]
    for i, (cid, lines, q, a) in enumerate([
            ("len:long", [L(N, "This pencil is long.", 0.4), L(N, "This pencil is short.", 0.4)], "Which pencil is long?", "The yellow one is long!"),
            ("len:tall", [L(N, "This tree is tall.", 0.4), L(N, "This tree is short.", 0.4)], "Which tree is short?", "The little one is short!"),
            ("o:tall:short:giraffe:pig", [L(N, "The giraffe is tall.", 0.4), L(N, "The pig is short.", 0.4)], "Who is tall?", "The giraffe!"),
            ("o:long:short:snake:ladybug", [L(N, "The snake is long.", 0.4), L(N, "The ladybug is short.", 0.4)], "Who is long?", "The snake! Sss!"),
            ("o:tall:short:house:dog", [L(N, "The house is tall.", 0.4), L(N, "The dog is short.", 0.4)], "Which one is short?", "The dog!")]):
        sc.append(S(bg, trio(cid, True), lines + [L(M, "Let's check!")]))
        sc += Q(bg, cid, q, a, wide=True, i=i)
    sc.append(S(bg, duo(), [L(N, "Stand up tall like a giraffe!", 1.4), L(MW, "Tall, tall, tall!"), L(N, "Now curl up short like a ladybug!", 1.4), L(T, "Short and small!")]))
    sc.append(bye(bg, "Next time, let's blend sounds to make words!", [L(MW, "Long and short, tall and short. We know them all!")]))
    mk(25, "long_short_tall", "Long and Short, Tall and Short | Measuring for Toddlers with Mimzi",
       "Is it long or short? Tall or short? Mimzi and Teddy compare pencils, trees, a giraffe and a snake in a simple measuring game.",
       ["Measuring", "LongAndShort", "TallAndShort", "ToddlerMaths", "ToddlerLearning", "Mimzi"], th("Long or Short?", "Measuring Fun", "len:long"), sc)

    sc = [hello(bg, "Maths Party!", "It's a maths party! Let's count, add and take away!", prop="ten:10")]
    rounds = [("n:4:balloon", "How many balloons?", "Four!", None), ("ten:7", "How many red dots?", "Seven!", None),
              ("add:2:2:cake", "Two plus two. How many altogether?", "Four!", "add:2:2:cake:="), ("sub:5:1:balloon", "Five take away one. How many are left?", "Four!", "sub:5:1:balloon:="),
              ("cmp:3:6:star", "Which side has more?", "The right side!", None), ("add:3:2:gift", "Three plus two. How many presents?", "Five!", "add:3:2:gift:="),
              ("nn:9", "What number is this?", "Nine!", None), ("sub:4:2:cake", "Four take away two. How many cakes are left?", "Two!", "sub:4:2:cake:="),
              ("n:10:star", "How many stars? Let's count!", "Ten!", None)]
    for i, (cid, q, a, rev) in enumerate(rounds):
        sc += Q(bg, cid, q, a, wide=wide(cid), reveal=rev, i=i, think=2.8)
    sc.append(S(bg, duo(), [L(MW, "Hooray! You are a maths superstar!"), clap(T), L(T, "Party time!")]))
    sc.append(bye(bg, "See you next time for more learning fun!", [L(MW, "Counting, adding and taking away. Super job!")]))
    mk(28, "maths_party", "Maths Party for Toddlers | Counting, Adding and Taking Away with Mimzi",
       "A maths party with Mimzi and Teddy! Count balloons, add cakes and presents, take away and compare. A fun review for little learners.",
       ["ToddlerMaths", "Counting", "Addition", "Subtraction", "ToddlerLearning", "Mimzi"], th("Maths Party!", "Count • Add • Take Away", "add:2:2:cake:="), sc)


# ================================================================== PHONICS
LETTERS = {"S": ("sss", ["sun", "snake", "sock"]), "A": ("aa", ["apple", "ant"]), "T": ("tuh", ["tree", "turtle", "tomato"]), "P": ("puh", ["pig", "pear", "peas"]),
           "I": ("ih", ["igloo", "ladybug:insect"]), "N": ("nnn", ["nest", "nose"]), "M": ("mmm", ["moon", "mouth", "monkey"]), "D": ("duh", ["dog", "duck", "door"]),
           "G": ("guh", ["grapes", "gift"]), "O": ("oh", ["octopus", "orange"]), "C": ("kuh", ["cat", "car", "cup"]), "K": ("kuh", ["kite", "key"]),
           "E": ("eh", ["egg", "elephant"]), "U": ("uh", ["umbrella", "balloon:up"]), "R": ("rrr", ["rabbit", "rainbow", "rocket"]), "H": ("huh", ["hat", "horse", "hen"]),
           "B": ("buh", ["ball", "banana", "bee"]), "F": ("fff", ["fish", "foot"]), "L": ("lll", ["lion", "leaf", "lamp"]), "J": ("juh", ["juice", "jam"]),
           "V": ("vvv", ["van", "vase"]), "W": ("wuh", ["watermelon", "whale", "window"]), "X": ("ks", ["box", "box"]), "Y": ("yuh", ["yoyo"]),
           "Z": ("zzz", ["zebra"]), "Q": ("kwuh", ["quilt"])}


def _w(x):
    ic, _, lab = x.partition(":")
    return ic, (lab or ic).replace("yoyo", "yo-yo")


def p_letters(num, letters, teaser):
    bg = BG_P
    title_l = ", ".join(letters)
    first = letters[0]
    s0, w0 = LETTERS[first]
    sc = [hello(bg, f"Letter Sounds {title_l}", f"Today we'll learn the sounds of {', '.join(letters[:-1])} and {letters[-1]}. Listen carefully!",
                prop=f"ph:{first}:{s0}:{','.join(a if a == b else a + '=' + b for a, b in dict.fromkeys(_w(x) for x in w0[:3]))}")]
    quiz = []
    for li, Lt in enumerate(letters):
        snd, words = LETTERS[Lt]
        ws = [_w(x) for x in words]
        uniq = []
        for ic, lab in ws:
            if (ic, lab) not in uniq:
                uniq.append((ic, lab))
        card = f"ph:{Lt}:{snd}:{','.join(ic if ic == lab else ic + '=' + lab for ic, lab in uniq[:3])}"
        if Lt == "X":
            sc.append(S(bg, trio(card, True), [L(N, "This is the letter X.", 0.5), L(N, "X says ks. Listen. Ks, ks.", 0.6),
                                               L(N, "We hear it at the end of box. Bo, ks. Box!", 0.5), L(M, "Ks, ks, box!"), L(N, "Now you say ks!", 1.6)]))
            quiz.append(("box", "box", "X"))
            continue
        sc.append(S(bg, trio(card, True), [L(N, f"This is the letter {Lt}.", 0.5), L(N, f"{Lt} says {snd}.", 0.4), L(M, f"{snd.capitalize()}, {snd}!"),
                                          L(N, f"Can you say {snd}?", 1.6), L(T, f"{snd.capitalize()}!")]))
        for wi, (ic, lab) in enumerate(uniq):
            sc.append(S(bg, trio(f"w:{ic}:{lab}"), [L(N, f"{snd.capitalize()}, {snd}, {lab}!", 0.4), L(M, f"{lab.capitalize()} starts with {snd}!")], lead=0.3))
        quiz.append((uniq[-1][0], uniq[-1][1], Lt))
    sc.append(S(bg, duo(), [L(MW, "Now a sound game! Listen and guess!"), clap(T)]))
    for i, (ic, lab, Lt) in enumerate(quiz):
        snd = LETTERS[Lt][0]
        if Lt == "X":
            sc += Q(bg, f"w:{ic}:{lab}", "What sound do we hear at the end of box?", "Ks! Box ends with ks!", i=i)
        else:
            sc += Q(bg, f"w:{ic}:{lab}", f"What sound does {lab} start with?", f"{snd.capitalize()}! {lab.capitalize()} starts with {snd}!", i=i)
    sc.append(S(bg, duo(), [L(N, "Let's say all our sounds together!"), L(MW, ", ".join(f"{LETTERS[Lt][0]}" for Lt in letters).capitalize() + "!", 0.6)]))
    sc.append(bye(bg, teaser, [L(MW, "We learned so many sounds!")]))
    return sc


def ep_phonics():
    groups = [(2, "SATP", "Next time, let's find the odd one out!"), (5, "INMD", "Next time, let's play a pattern game!"), (8, "GOCK", "Next time, let's guess the shadows!"),
              (11, "EURH", "Next time, let's sort by colour!"), (14, "BFLJ", "Next time, what goes together?"), (17, "VWXYZQ", "Next time, in, on and under!")]
    for num, g, teaser in groups:
        letters = list(g)
        sounds = ", ".join(f"{L} {LETTERS[L][0]}" for L in letters)
        mk(num, "phonics_" + g.lower(), f"Letter Sounds {', '.join(letters)} | Phonics for Toddlers with Mimzi",
           f"Learn the letter sounds {', '.join(letters)} with Mimzi and Teddy! Hear each sound, say it, and find words that start with it, then play a sound game.",
           ["Phonics", "LetterSounds", "ABCPhonics", "LearnToRead", "ToddlerLearning", "Mimzi"], th(f"{' '.join(letters)}!", "Letter Sounds", f"ph:{letters[0]}:{LETTERS[letters[0]][0]}:{','.join(a if a == b else a + '=' + b for a, b in dict.fromkeys(_w(x) for x in LETTERS[letters[0]][1][:3]))}", BG_P),
           p_letters(num, letters, teaser))

    bg = BG_P
    pairs = [("cat", "hat"), ("bee", "tree"), ("moon", "spoon"), ("car", "star"), ("mouse", "house"), ("cake", "snake"), ("fish", "dish")]
    sc = [hello(bg, "Rhyming Words!", "Rhyming words sound the same at the end. Let's listen!", prop="o:cat:hat:cat:hat")]
    for i, (a, b) in enumerate(pairs):
        sc.append(S(bg, trio(f"o:{a}:{b}:{a}:{b}", True), [L(N, f"{a.capitalize()} and {b}.", 0.5), L(M, f"{a.capitalize()}, {b}! They rhyme!"), L(T, f"{a.capitalize()}, {b}!")]))
    sc.append(S(bg, duo(), [L(MW, "Now a rhyming game! Listen carefully!"), clap(T)]))
    quiz = [("cat", "hat", "dog,hat,sun"), ("moon", "spoon", "spoon,car,fish"), ("bee", "tree", "cake,ball,tree"), ("car", "star", "star,cup,pig"), ("mouse", "house", "egg,house,duck")]
    for i, (a, b, opts) in enumerate(quiz):
        k = opts.split(",").index(b)
        sc += Q(bg, f"grid:{opts}", f"Which one rhymes with {a}?", f"{b.capitalize()}! {a.capitalize()} and {b} rhyme!", wide=True, reveal=f"grid:{opts}:{k}", i=i)
    sc.append(bye(bg, "Next time, let's sort by shape!", [L(MW, "Cat, hat! Bee, tree! Rhyming is fun!")]))
    mk(20, "rhyming_words", "Rhyming Words for Toddlers | Cat and Hat, Bee and Tree with Mimzi",
       "Cat and hat! Bee and tree! Mimzi and Teddy listen for words that rhyme, then play a fun rhyming game for little learners.",
       ["RhymingWords", "Phonics", "EarlyReading", "Preschool", "ToddlerLearning", "Mimzi"], th("Rhyme Time!", "Cat • Hat", "o:cat:hat:cat:hat", BG_P), sc)

    sc = [hello(bg, "I Spy Sounds!", "Let's play I spy with our sounds! Look and listen!", prop="grid:sun,cat,dog,ball")]
    spies = [("sss", "sun", "sun,cat,dog,ball"), ("buh", "ball", "fish,ball,hat,cup"), ("kuh", "cat", "pig,egg,cat,moon"), ("mmm", "moon", "moon,car,bee,hen"),
             ("duh", "dog", "apple,dog,sock,tree"), ("puh", "pig", "kite,lion,pig,van"), ("fff", "fish", "fish,jam,cow,nest"), ("huh", "hat", "zebra,hat,orange,leaf")]
    for i, (snd, ans, opts) in enumerate(spies):
        k = opts.split(",").index(ans)
        sc += Q(bg, f"grid:{opts}", f"I spy with my little eye, something that starts with {snd}!", f"{ans.capitalize()}! {snd.capitalize()}, {snd}, {ans}!",
                reveal=f"grid:{opts}:{k}", i=i, think=3.0)
    sc.append(bye(bg, "Next time, a tricky odd one out!", [L(MW, "You are a super sound spy!")]))
    mk(23, "i_spy_sounds", "I Spy Beginning Sounds | Phonics Game for Toddlers with Mimzi",
       "I spy with my little eye, something that starts with sss! Mimzi and Teddy play an easy beginning-sounds game for toddlers and preschoolers.",
       ["ISpy", "BeginningSounds", "Phonics", "PhonicsGame", "ToddlerLearning", "Mimzi"], th("I Spy!", "Sounds Game", "grid:sun,cat,dog,ball", BG_P), sc)

    words = [("c,a,t", "cat", "kuh, aa, tuh"), ("d,o,g", "dog", "duh, oh, guh"), ("s,u,n", "sun", "sss, uh, nnn"), ("h,a,t", "hat", "huh, aa, tuh"),
             ("p,i,g", "pig", "puh, ih, guh"), ("b,e,d", "bed", "buh, eh, duh"), ("c,u,p", "cup", "kuh, uh, puh"), ("v,a,n", "van", "vvv, aa, nnn"), ("j,a,m", "jam", "juh, aa, mmm")]
    sc = [hello(bg, "Blend the Sounds!", "Let's put sounds together to make words!", prop="cvc:c,a,t:cat")]
    for i, (lt, wd, snd) in enumerate(words):
        sc.append(S(bg, trio(f"cvc:{lt}", True), [L(N, "Listen to the sounds.", 0.3), L(N, snd + ".", 0.6), L(N, "Say them faster!", 0.3), L(N, snd.replace(", ", " ") + ".", 1.8)]))
        sc.append(S(bg, trio(f"cvc:{lt}:{wd}", True), [L(M, f"{wd.capitalize()}! It says {wd}!"), L(T, CHEERS[i % len(CHEERS)])], lead=0.25))
    sc.append(bye(bg, "Next time, what's missing?", [L(MW, "We blended sounds and read words! Wow!")]))
    mk(26, "blending_cvc", "Blending Sounds for Toddlers | Read Cat, Dog, Sun with Mimzi",
       "Kuh, aa, tuh... cat! Mimzi and Teddy blend letter sounds into short words like cat, dog, sun, pig and bed. First steps to reading.",
       ["Blending", "CVCWords", "Phonics", "LearnToRead", "ToddlerLearning", "Mimzi"], th("C-A-T!", "Blend & Read", "cvc:c,a,t:cat", BG_P), sc)


# ================================================================== LOGIC
def ep_logic():
    bg = BG_L
    sc = [hello(bg, "Odd One Out!", "One picture is different. Can you find it?", prop="grid:apple,apple,banana,apple:2")]
    rounds = [("apple,apple,banana,apple", 2, "the banana", "It's not an apple!"), ("duck,cat,duck,duck", 1, "the cat", "The others are ducks."),
              ("star,star,star,moon", 3, "the moon", "The others are stars."), ("car,car,boat,car", 2, "the boat", "The others are cars."),
              ("fish,dog,dog,dog", 0, "the fish", "The others are dogs."), ("heart,heart,heart,sun", 3, "the sun", "The others are hearts."),
              ("hat,shoe,hat,hat", 1, "the shoe", "The others are hats."),
              ("pig,pig,pig,cow", 3, "the cow", "The others are pigs."), ("balloon,kite,balloon,balloon", 1, "the kite", "The others are balloons."),
              ("tree,tree,sun,tree", 2, "the sun", "The others are trees."), ("cake,cake,cake,egg", 3, "the egg", "The others are cakes.")]
    for i, (g, k, a, why) in enumerate(rounds):
        sc += Q(bg, f"grid:{g}", "Which one is different?", f"It's {a}!", reveal=f"grid:{g}:{k}", i=i, extra=[L(N, why)])
    sc.append(bye(bg, "Next time, let's count from six to ten!", [L(MW, "You found every odd one out!")]))
    mk(3, "odd_one_out", "Odd One Out | Thinking Game for Toddlers with Mimzi",
       "Which one is different? Mimzi and Teddy play an easy odd-one-out game that builds early thinking and noticing skills.",
       ["OddOneOut", "LogicalThinking", "BrainGames", "Preschool", "ToddlerLearning", "Mimzi"], th("Odd One Out!", "Thinking Game", "grid:apple,apple,banana,apple:2", BG_L), sc)

    sc = [hello(bg, "What Comes Next?", "Patterns repeat again and again. Let's find what comes next!", prop="pat:red,blue,red,blue,red,_")]
    pats = [("red,blue,red,blue,red,_", "blue", "Red, blue, red, blue, red..."), ("apple,banana,apple,banana,_", "apple", "Apple, banana, apple, banana..."),
            ("s-circle,s-star,s-circle,s-star,_", "s-circle", "Circle, star, circle, star..."), ("yellow,yellow,green,yellow,yellow,_", "green", "Yellow, yellow, green, yellow, yellow..."),
            ("cat,dog,cat,dog,_", "cat", "Cat, dog, cat, dog..."), ("sun,moon,sun,moon,_", "sun", "Sun, moon, sun, moon..."), ("red,red,blue,red,red,_", "blue", "Red, red, blue, red, red..."),
            ("s-square,s-heart,s-square,s-heart,_", "s-square", "Square, heart, square, heart..."), ("duck,duck,fish,duck,duck,_", "fish", "Duck, duck, fish, duck, duck..."),
            ("green,orange,green,orange,_", "green", "Green, orange, green, orange..."), ("star,heart,star,heart,_", "star", "Star, heart, star, heart...")]
    for i, (p, ans, say) in enumerate(pats):
        full = p.replace("_", ans)
        name = ans.replace("s-", "")
        sc += Q(bg, f"pat:{p}", f"{say} What comes next?", f"{name.capitalize()}!", wide=True, reveal=f"pat:{full}", i=i, think=2.6)
    sc.append(bye(bg, "Next time, more or fewer!", [L(MW, "Patterns, patterns, we can find them!")]))
    mk(6, "patterns_what_next", "What Comes Next? | Patterns for Toddlers with Mimzi",
       "Red, blue, red, blue... what comes next? Mimzi and Teddy find colour, shape and picture patterns in a fun thinking game.",
       ["Patterns", "WhatComesNext", "LogicalThinking", "Preschool", "ToddlerLearning", "Mimzi"], th("What's Next?", "Pattern Game", "pat:red,blue,red,blue,red,_", BG_L), sc)

    sc = [hello(bg, "Whose Shadow?", "Look at the shadow. Can you guess who it is?", prop="sh:elephant")]
    for i, (o, lab) in enumerate([("elephant", "an elephant"), ("cat", "a cat"), ("rabbit", "a rabbit"), ("giraffe", "a giraffe"), ("apple", "an apple"),
                                  ("car", "a car"), ("butterfly", "a butterfly"), ("teddy_i", "Teddy")]):
        sc += Q(bg, f"sh:{o}", "Whose shadow is this?", f"It's {lab}!", reveal=f"w:{o}:{lab.split()[-1].lower() if o != 'teddy_i' else 'teddy'}", i=i, think=2.6)
    sc.append(bye(bg, "Next time, let's add one more!", [L(MW, "You guessed all the shadows!")]))
    mk(9, "whose_shadow", "Whose Shadow Is It? | Guessing Game for Toddlers with Mimzi",
       "Look at the shadow and guess! An elephant? A rabbit? Mimzi and Teddy play a shadow-matching game that builds thinking skills.",
       ["ShadowGame", "GuessingGame", "LogicalThinking", "Preschool", "ToddlerLearning", "Mimzi"], th("Whose Shadow?", "Guessing Game", "sh:elephant", BG_L), sc)

    sc = [hello(bg, "Sort by Colour!", "Let's put things in the right basket by colour!", prop="sort:red:apple,strawberry,tomato|yellow:banana,corn,sun")]
    sets = [("red", "apple,strawberry,tomato", "yellow", "banana,corn,sun"), ("green", "leaf,broccoli,pear", "orange", "orange,carrot,dot_orange"),
            ("blue", "whale,dot_blue,red_ball", "pink", "pig,dot_pink,sock")]
    sets = [("red", "apple,strawberry,tomato", "yellow", "banana,corn,sun"), ("green", "leaf,broccoli,pear", "orange", "orange,carrot,juice"),
            ("pink", "pig,sock,cake", "blue", "whale,car,dolphin")]
    qn = 0
    for (c1, o1, c2, o2) in sets:
        items = o1.split(",") + o2.split(",")
        for it in [o1.split(",")[0], o2.split(",")[0]]:
            col = c1 if it in o1.split(",") else c2
            sc += Q(bg, f"w:{it}", f"Which basket? {c1.capitalize()} or {c2}?", f"{col.capitalize()}! The {it} is {col}.", i=qn)
            qn += 1
        sc.append(S(bg, trio(f"sort:{c1}:{o1}|{c2}:{o2}", True), [L(N, f"All the {c1} things go here, and all the {c2} things go there!"), L(M, "We sorted them!"), clap(T)]))
    sc.append(bye(bg, "Next time, let's add up to five!", [L(MW, "Sorting by colour is easy!")]))
    mk(12, "sort_by_colour", "Sort by Colour | Sorting Game for Toddlers with Mimzi",
       "Red or yellow? Green or orange? Mimzi and Teddy sort fruits, toys and animals into baskets by colour. A fun early thinking game.",
       ["Sorting", "SortByColour", "LearnColors", "LogicalThinking", "ToddlerLearning", "Mimzi"], th("Sort It!", "Colour Sorting", "sort:red:apple,strawberry,tomato|yellow:banana,corn,sun", BG_L), sc)

    sc = [hello(bg, "What Goes Together?", "Some things go together, like a cup and a spoon!", prop="o:sock:shoe:sock:shoe")]
    pairs = [("sock", "shoe", "cake,shoe,car"), ("cup", "spoon", "spoon,lion,kite"), ("toothbrush", "toothpaste", "ball,toothpaste,moon"),
             ("bed", "pajamas", "pajamas,fish,tree"), ("key", "door", "door,banana,duck"), ("fish", "water", "sun,hat,water"), ("bee", "flower", None)]
    for i, (a, b, opts) in enumerate(pairs):
        if not opts:
            continue
        k = opts.split(",").index(b)
        sc.append(S(bg, trio(f"w:{a}"), [L(N, f"Here is a {a}.", 0.4)], lead=0.3))
        sc += Q(bg, f"grid:{opts}", f"What goes with the {a}?", f"The {b}!" if b != "water" else "Water!", wide=True, reveal=f"o:{a}:{b}:{a}:{b}", i=i,
                extra=[L(N, f"{a.capitalize()} and {b} go together.")])
    sc.append(bye(bg, "Next time, letter sounds V, W, X, Y, Z and Q!", [L(MW, "Things that go together, we found them all!")]))
    mk(15, "what_goes_together", "What Goes Together? | Matching Pairs for Toddlers with Mimzi",
       "A sock and a shoe! A cup and a spoon! Mimzi and Teddy match things that go together in a fun thinking game for toddlers.",
       ["MatchingGame", "WhatGoesTogether", "LogicalThinking", "Preschool", "ToddlerLearning", "Mimzi"], th("Match It!", "What Goes Together?", "o:sock:shoe:sock:shoe", BG_L), sc)

    sc = [hello(bg, "In, On, Under!", "Where is the ball? Let's learn in, on, under and next to!", prop="pos:on")]
    for w in ("in", "on", "under", "next to"):
        place = "the box" if w == "in" else "the table"
        sc.append(S(bg, trio(f"pos:{w}"), [L(N, f"The ball is {w} {place}.", 0.5), L(M, f"{w.capitalize()}! The ball is {w} {place}!")]))
    sc.append(S(bg, duo(), [L(MW, "Now you tell me! Where is the ball?"), clap(T)]))
    for i, w in enumerate(["under", "on", "next to", "in", "on", "under"]):
        place = "the box" if w == "in" else "the table"
        sc += Q(bg, f"pos:{w}", "Where is the ball?", f"{w.capitalize()} {place}!", i=i)
    sc.append(bye(bg, "Next time, a rocket countdown!", [L(MW, "In, on, under, next to. We know where things are!")]))
    mk(18, "in_on_under", "In, On, Under | Position Words for Toddlers with Mimzi",
       "Where is the ball? In the box, on the table, under the table, next to the table! Mimzi and Teddy learn position words.",
       ["PositionWords", "InOnUnder", "EarlyLearning", "Preschool", "ToddlerLearning", "Mimzi"], th("Where Is It?", "In • On • Under", "pos:under", BG_L), sc)

    sc = [hello(bg, "Find the Shape!", "Let's find shapes, then sort big and small!", prop="grid:shape_circle,shape_square,shape_triangle,shape_star")]
    opts = "shape_circle,shape_square,shape_triangle,shape_star"
    for i, (sh, k) in enumerate([("circle", 0), ("triangle", 2), ("star", 3), ("square", 1)]):
        sc += Q(bg, f"grid:{opts}", f"Where is the {sh}?", f"There! The {sh}!", reveal=f"grid:{opts}:{k}", i=i)
    opts2 = "shape_heart,shape_oval,shape_diamond,shape_rectangle"
    for i, (sh, k) in enumerate([("heart", 0), ("diamond", 2), ("rectangle", 3)]):
        sc += Q(bg, f"grid:{opts2}", f"Where is the {sh}?", f"There! The {sh}!", reveal=f"grid:{opts2}:{k}", i=i + 4)
    for i, (o, a) in enumerate([("ball", "big"), ("star", "small"), ("teddy_i", "big")]):
        sc += Q(bg, f"o:big:small:{o}:{o}:size", f"Which one is {a}?", f"This one! The {a} one!", wide=True, i=i + 2)
    sc.append(bye(bg, "Next time, first, second and third!", [L(MW, "Shapes and sizes, we found them all!")]))
    mk(21, "find_the_shape", "Find the Shape | Shapes and Sizes Thinking Game for Toddlers",
       "Where is the circle? Where is the star? Mimzi and Teddy find shapes and choose big or small in a fun thinking game.",
       ["Shapes", "FindTheShape", "LogicalThinking", "Preschool", "ToddlerLearning", "Mimzi"], th("Find the Shape!", "Shapes Game", "grid:shape_circle,shape_square,shape_triangle,shape_star", BG_L), sc)

    sc = [hello(bg, "Which One Doesn't Belong?", "Three things are the same kind. One does not belong. Let's think!", prop="grid:apple,banana,pear,dog:3")]
    rounds = [("apple,banana,pear,dog", 3, "the dog", "Apple, banana and pear are fruits. The dog is an animal!"),
              ("cow,pig,car,sheep", 2, "the car", "Cow, pig and sheep are farm animals. A car is not an animal!"),
              ("ball,block,carrot,teddy_i", 2, "the carrot", "Ball, block and teddy are toys. A carrot is a vegetable!"),
              ("hat,sock,shoe,fish", 3, "the fish", "Hat, sock and shoe are clothes. A fish lives in water!"),
              ("car,boat,van,tree", 3, "the tree", "Car, boat and van can take us places. A tree grows in the ground!"),
              ("whale,dolphin,crab,lion", 3, "the lion", "Whale, dolphin and crab live in the sea. A lion does not!"),
              ("cup,spoon,lamp,banana", 3, "the banana", "Cup, spoon and lamp are things. A banana is a fruit!")]
    rounds[6] = ("sun,moon,star,cake", 3, "the cake", "Sun, moon and stars are in the sky. A cake is on the table!")
    for i, (g, k, a, why) in enumerate(rounds):
        sc += Q(bg, f"grid:{g}", "Which one does not belong?", f"It's {a}!", reveal=f"grid:{g}:{k}", i=i, think=3.0, extra=[L(N, why)])
    sc.append(bye(bg, "Next time, long and short!", [L(MW, "You are a super thinker!")]))
    mk(24, "doesnt_belong", "Which One Doesn't Belong? | Thinking Game for Toddlers with Mimzi",
       "Fruits, animals, toys and clothes: which one doesn't belong? Mimzi and Teddy sort things into groups in a fun thinking game.",
       ["OddOneOut", "Categories", "LogicalThinking", "BrainGames", "ToddlerLearning", "Mimzi"], th("Doesn't Belong?", "Thinking Game", "grid:apple,banana,pear,dog:3", BG_L), sc)

    sc = [hello(bg, "What's Missing?", "Look carefully at the pictures. Then one will hide! Can you remember?", prop="grid:cat,dog,_")]
    sets = [("apple,ball,cat", 1), ("duck,star,moon", 0), ("car,hat,fish", 2), ("cake,sock,bee", 1), ("dog,sun,cup,kite", 3), ("pig,tree,egg,boat", 0)]
    for i, (g, k) in enumerate(sets):
        items = g.split(",")
        miss = items[:k] + ["_"] + items[k + 1:]
        sc.append(S(bg, trio(f"grid:{g}", wide(f"grid:{g}")), [L(N, "Look carefully! " + ", ".join(items).capitalize() + ".", 1.4), L(T, "Close your eyes! One, two, three!", 0.4)]))
        sc += Q(bg, f"grid:{','.join(miss)}", "What's missing?", f"The {items[k]}!", reveal=f"grid:{g}:{k}", i=i, think=3.0)
    sc.append(bye(bg, "Next time, a big maths party!", [L(MW, "Wow, you have a super memory!")]))
    mk(27, "whats_missing", "What's Missing? | Memory Game for Toddlers with Mimzi",
       "Look carefully, close your eyes... what's missing? Mimzi and Teddy play a gentle memory game that builds attention and thinking.",
       ["MemoryGame", "WhatsMissing", "LogicalThinking", "BrainGames", "ToddlerLearning", "Mimzi"], th("What's Missing?", "Memory Game", "grid:cat,dog,_", BG_L), sc)


ep_maths(); ep_phonics(); ep_logic()
exec(open("ext10.py").read())
for (num, slug, title, desc, tags, thumb, scenes) in PENDING:
    ep(100 + num, slug, title, desc, tags, thumb, extend(num, scenes), review=None)
EPS.sort(key=lambda e: e["num"])
day0 = datetime.date(2026, 12, 21)
meta = []
for i, e in enumerate(EPS):
    d = day0 + datetime.timedelta(days=i)
    hr = 13 if d.weekday() >= 5 else 14
    e["schedule"] = f"{d.isoformat()}T{hr:02d}:00:00Z"
    e["file"] = f"mz{e['num']:03d}_{e['slug']}"
    json.dump({k: e[k] for k in ("title", "scenes", "thumbnail")}, open(f"episodes/{e['file']}.json", "w"), indent=1, ensure_ascii=False)
    meta.append({"num": e["num"], "file": e["file"], "title": e["title"], "body": e["desc"] + FOOT, "tags": e["tags"], "schedule": e["schedule"]})
json.dump(meta, open("episodes/schedule2.json", "w"), indent=1, ensure_ascii=False)
print(len(EPS), EPS[0]["schedule"], "->", EPS[-1]["schedule"])
