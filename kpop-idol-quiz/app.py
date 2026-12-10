from flask import Flask, render_template, redirect, url_for, request, session
import random
import os

app = Flask(__name__, static_folder="static", template_folder="templates")
app.secret_key = "Kpop-game-secret-key-change-this"


# ---------------------
# K-pop Member Database
# ---------------------


members = [
    # Stray Kids
    ("Stray Kids", "Bang Chan", "bang_chan"),
    ("Stray Kids", "Lee Know", "lee_know"),
    ("Stray Kids", "Changbin", "changbin"),
    ("Stray Kids", "Hyunjin", "hyunjin"),
    ("Stray Kids", "Han", "han"),
    ("Stray Kids", "Felix", "felix"),
    ("Stray Kids", "Seungmin", "seungmin"),
    ("Stray Kids", "I.N", "in"),

    # BTS
    ("BTS", "RM", "rm"),
    ("BTS", "Jin", "jin"),
    ("BTS", "SUGA", "suga"),
    ("BTS", "J-Hope", "jhope"),
    ("BTS", "Jimin", "jimin"),
    ("BTS", "V", "v"),
    ("BTS", "Jungkook", "jungkook"),

    # ATEEZ
    ("ATEEZ", "Hongjoong", "hongjoong"),
    ("ATEEZ", "Seonghwa", "seonghwa"),
    ("ATEEZ", "Yunho", "yunho"),
    ("ATEEZ", "Yeosang", "yeosang"),
    ("ATEEZ", "San", "san"),
    ("ATEEZ", "Mingi", "mingi"),
    ("ATEEZ", "Wooyoung", "wooyoung"),
    ("ATEEZ", "Jongho", "jongho"),

    # ENHYPEN
    ("ENHYPEN", "Jungwon", "jungwon"),
    ("ENHYPEN", "Jay", "jay"),
    ("ENHYPEN", "Jake", "jake"),
    ("ENHYPEN", "Sunghoon", "sunghoon"),
    ("ENHYPEN", "Sunoo", "sunoo"),
    ("ENHYPEN", "Ni-ki", "niki"),
    ("ENHYPEN", "Heeseung (former member)", "heeseung"),

    # TXT
    ("TXT", "Soobin", "soobin"),
    ("TXT", "Yeonjun", "yeonjun"),
    ("TXT", "Beomgyu", "beomgyu"),
    ("TXT", "Taehyun", "taehyun"),
    ("TXT", "Huening Kai", "huening_kai")
]

# --------------------------------
# IDOL COVER PHOTOS
# --------------------------------

cover_images = {
    # Stray Kids
    "bang_chan": "bangchancoverphoto.png",
    "lee_know": "leeknowcoverphoto.png",
    "changbin": "changbincoverphoto.png",
    "hyunjin": "hyunjincoverphoto.png",
    "han": "hancoverphoto.png",
    "felix": "felixcoverphoto.png",
    "seungmin": "seungmincoverphoto.png",
    "in": "i.ncoverphoto.png",

    # BTS
    "rm": "rmcoverphoto.png",
    "jin": "jincoverphoto.png",
    "suga": "sugacoverphoto.png",
    "jhope": "jhopecoverphoto.png",
    "jimin": "jimincoverphoto.png",
    "v": "vcoverphoto.png",
    "jungkook": "jungkookcoverphoto.png",

    # ATEEZ
    "hongjoong": "hongjoongcoverphoto.png",
    "seonghwa": "seonghwaphotocover.png",
    "yunho": "yunhocoverphoto.png",
    "yeosang": "yeosangphotocover.png",
    "san": "sancoverphoto.png",
    "mingi": "mingicoverphoto.png",
    "wooyoung": "wooyoungcoverphoto.png",
    "jongho": "jonghocoverphoto.png",

    # ENHYPEN
    "jungwon": "jungwoncoverphoto.png",
    "jay": "jaycoverphoto.png",
    "jake": "jakecoverphoto.png",
    "sunghoon": "sunghoonphotocover.png",
    "sunoo": "sunoophotocover.png",
    "niki": "nikicoverphoto.png",
    "heeseung": "heeseungcoverphoto.png",

    # TXT
    "soobin": "soobincoverphoto.png",
    "yeonjun": "yeonjuncoverphoto.png",
    "beomgyu": "beomgyucoverphoto.png",
    "taehyun": "taehyunphotocover.png",
    "huening_kai": "heuningkaicoverphoto.png"
}

# --------------------------------
# IDOL REACTION IMAGES
# --------------------------------

reaction_folders = {
    # Stray Kids
    "bang_chan": "bangachan",
    "lee_know": "lee know",
    "changbin": "changbin",
    "hyunjin": "hyunjin",
    "han": "han",
    "felix": "felix",
    "seungmin": "seungmin",
    "in": "i.n",

    # BTS
    "rm": "rm",
    "jin": "jin",
    "suga": "suga",
    "jhope": "jhope",
    "jimin": "jimin",
    "jungkook": "jungkook",

    # ATEEZ
    "hongjoong": "hongjoong",
    "seonghwa": "seonghwa",
    "san": "san",
    "mingi": "mingi",
    "wooyoung": "wooyoung",
    "jongho": "jongho",

    # ENHYPEN
    "jungwon": "jungwon",
    "jay": "jay",
    "jake": "jake",
    "niki": "niki",
    "heeseung": "heeseung",
    "sunoo": "sunoo",

    # TXT
    "soobin": "soobin",
    "beomgyu": "beomgyu",
    "huening_kai": "hueningkai"
}

reaction_names = {
    "happy": "happy",
    "goofy": "goofy",
    "disappointed": "dissapointed",
    "offended": "offended"
}


# --------------------------------
# HOME PAGE
# --------------------------------

@app.route("/")
def home():
    return render_template("index.html", page="home")


# --------------------------------
# START GAME
# --------------------------------

@app.route("/start", methods=["POST"])
def start():
    difficulty = request.form.get("difficulty", "easy")
    session["difficulty"] = difficulty
 
    shuffled_members = members.copy()
    random.shuffle(shuffled_members)

    session["questions"] = shuffled_members
    session["question_number"] = 0
    session["score"] = 0
    session["correct_answers"] = 0
    session["answered"] = False
    session["feedback"] = None

    return redirect(url_for("quiz"))


# --------------------------------
# QUIZ PAGE
# --------------------------------

@app.route("/quiz")
def quiz():

    if "questions" not in session:
        return redirect(url_for("home"))

    number = session["question_number"]
    questions = session["questions"]

    if number >= len(questions):
        return redirect(url_for("results"))

    current = questions[number]

    group, name, image = current

    # Make four answer choices
    wrong_choices = [
        member[1] for member in members
        if member[1] != name
    ]

    choices = random.sample(wrong_choices, 3)
    choices.append(name)
    random.shuffle(choices)

    session["choices"] = choices
    session["answered"] = False

    return render_template(
        "index.html",
        page="quiz",
        group=group,
        name=name,
        image=image,
        cover_image=cover_images.get(image, image + ".jpeg"),
        choices=choices,
        number=number + 1,
        total=len(questions),
        score=session["score"]
    )


# --------------------------------
# CHECK ANSWER
# --------------------------------

@app.route("/answer", methods=["POST"])
def answer():

    if "questions" not in session:
        return redirect(url_for("home"))

    if session.get("answered"):
        return redirect(url_for("feedback"))

    number = session["question_number"]
    current = session["questions"][number]

    group, name, image = current

    selected = request.form.get("choice")

    if selected not in session["choices"]:
        return redirect(url_for("quiz"))

    correct = selected == name

    if correct:
        points = {
    "easy": 10,
    "medium": 20,
    "hard": 30
    
}
        difficulty = session.get("difficulty", "easy")

    if correct:
        points_earned = points[difficulty]
        session["score"] += points_earned

        session["correct_answers"] += 1
    
        message = random.choice([
    "PERIODDD! YOU KNOW YOUR IDOLS! 💗",
    "OKAY K-POP STAN! WE SEE YOU!",
    "YOU ATE THAT UP!",
    "THAT'S YOUR BIAS AND YOU KNOW IT!",
    "NOT A SINGLE HESITATION?! ICONIC!",
    "THE FANDOM IS PROUD OF YOU! 🫡",
    "YOU DID NOT COME TO PLAY!",
    "THAT WAS SMOOTH. TOO SMOOTH.",
    "BRAIN FULL OF K-POP KNOWLEDGE!",
    "THEY WOULD BE SO PROUD 😭",
    "YOU'RE ACTUALLY BUILT DIFFERENT!",
    "MAIN CHARACTER ENERGY!",
    "FLAWLESS VICTORY! 👑",
    "THE PHOTOCARD COLLECTION IS SAFE!",
    "YOU KNOW BALL. K-POP BALL.",
    "THAT'S WHAT I CALL DEDICATION!",
    "THE STAN POWERS ARE STRONG WITH THIS ONE!",
    "ZERO NOTES. PERFECT ANSWER!",
    "YOU'RE ON A ROLL! 🔥",
    "SOMEONE GIVE THIS STAN A TROPHY!"
])
    else:
        message = random.choice([
            "UGHHH HOW COULD YOU NOT KNOW ME?! 😭",
    "I'M LITERALLY RIGHT HERE?!",
    "GO LISTEN TO MORE K-POP!",
    "I'M TELLING THE FANDOM.",
    "THE WAY I JUST GASPED.",
    "BESTIE... WE NEED TO TALK. 😭",
    "NOT YOU BETRAYING YOUR BIAS!",
    "THE GROUP CHAT IS HEARING ABOUT THIS.",
    "I THOUGHT WE HAD SOMETHING SPECIAL.",
    "PLEASE RECONSIDER YOUR LIFE CHOICES. 💀",
    "THE CONFIDENCE WAS THERE. THE ANSWER WASN'T.",
    "SOMEONE TAKE AWAY THE LIGHTSTICK.",
    "THE FANDOM IS DISAPPOINTED. JUST A LITTLE.",
    "I'M GOING TO PRETEND I DIDN'T SEE THAT.",
    "THE SILENCE IS LOUD.",
    "WRONG ANSWER, BUT WE STILL LOVE THE EFFORT!",
    "THE IDOL IS SIDE-EYEING YOU RN. 🤨",
    "THAT WAS A BOLD CHOICE.",
    "YOUR BIAS JUST FAINTED. METAPHORICALLY.",
    "IT'S OKAY. WE ALL HAVE OUR MOMENTS."
])
            # Choose a random reaction for this idol
    reaction_type = random.choice(
        ["happy", "goofy"] if correct
        else ["disappointed", "offended"]
    )

    folder = reaction_folders.get(image)
    reaction_image = None

    if folder:
        prefix = image.replace("_", "")

        if image == "lee_know":
            prefix = "leeknow"
        elif image == "in":
            prefix = "i.n"

        filename = f"{prefix}{reaction_names[reaction_type]}.png"

        # Wooyoung's offended image has a different filename
        if image == "wooyoung" and reaction_type == "offended":
            filename = "wooyounoffended.png"

        image_path = f"static/images/reactions/{folder}/{filename}"

        if os.path.exists(image_path):
            reaction_image = f"images/reactions/{folder}/{filename}"

    reaction_path = reaction_image


    session["answered"] = True
    session["feedback"] = {
        "correct": correct,
        "selected": selected,
        "name": name,
        "group": group,
        "image": image,
        "reaction_image": reaction_path,
        "message": message

    }

    return redirect(url_for("feedback"))


# --------------------------------
# FEEDBACK PAGE
# --------------------------------

@app.route("/feedback")
def feedback():

    if not session.get("answered"):
        return redirect(url_for("quiz"))

    return render_template(
        "index.html",
        page="feedback",
        feedback=session["feedback"],
        score=session["score"]
    )


# --------------------------------
# NEXT QUESTION
# --------------------------------

@app.route("/next")
def next_question():

    if not session.get("answered"):
        return redirect(url_for("quiz"))

    session["question_number"] += 1
    session["answered"] = False
    session["feedback"] = None

    return redirect(url_for("quiz"))


# --------------------------------
# RESULTS PAGE
# --------------------------------

@app.route("/results")
def results():

    score = session.get("score", 0)
    correct_answers = session.get("correct_answers", 0)
    total_questions = len(session.get("questions", members))
    percentage = (correct_answers / total_questions) * 100

    if percentage <= 20:
        rank = "K-POP NEWBORN 😭"
    elif percentage <= 40:
        rank = "CASUAL LISTENER"
    elif percentage <= 60:
        rank = "CERTIFIED STAN 💗"
    elif percentage <= 80:
        rank = "FANDOM ROYALTY 👑"
    elif percentage < 100:
        rank = "ULTIMATE K-POP STAN!"
    else:
        rank = "YOU NEED TO TOUCH GRASS. RESPECTFULLY."

    return render_template(
        "index.html",
        page="results",
        score=score,
        percentage=round(percentage),
        rank=rank
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

