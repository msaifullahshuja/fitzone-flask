from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    highlights = [
        {
            "icon": "dumbbell",
            "title": "STRENGTH TRAINING",
            "desc": "Build strength with quality equipment and a training space for every level."
        },
        {
            "icon": "bolt",
            "title": "CARDIO FITNESS",
            "desc": "Improve your stamina with cardio sessions and modern fitness machines."
        },
        {
            "icon": "users",
            "title": "GROUP CLASSES",
            "desc": "Stay motivated with energetic group workouts and guided sessions."
        }
    ]
    return render_template("index.html", active_page="home", highlights=highlights)

@app.route("/about")
def about():
    pillars = [
        {
            "num": "01",
            "tag": "INCLUSIVITY",
            "title": "NO JUDGMENT, ALL WELCOME.",
            "desc": "Built for real people-not ego. Everyone belongs here."
        },
        {
            "num": "02",
            "tag": "COACHING",
            "title": "COACHING THAT CARES.",
            "desc": "Certified trainers focusing on proper form, steady progression, and realistic habits."
        },
        {
            "num": "03",
            "tag": "CONSISTENCY",
            "title": "BUILT FOR CONSISTENCY.",
            "desc": "Clean spaces, well-maintained equipment, and supportive community energy."
        }
    ]
    stats = [
        {"value": "2026", "label": "EST.", "sub": ""},
        {"value": "500+", "label": "ACTIVE MEMBERS", "sub": ""},
        {"value": "25+", "label": "CLASSES / WEEK", "sub": ""},
        {"value": "100%", "label": "CERTIFIED COACHES", "sub": ""}
    ]
    facilities = [
        ("STRENGTH & FREE WEIGHTS", "Racks, dumbbells, and benches for full-body strength."),
        ("CARDIO & ENDURANCE ZONE", "Treadmills, rowers, and bikes for stamina."),
        ("GROUP FITNESS STUDIO", "High-energy classes led by expert coaches."),
        ("LOCKER & CHANGING ROOMS", "Clean, fully-equipped spaces for easy transitions.")
    ]
    return render_template(
        "about.html",
        active_page="about",
        pillars=pillars,
        stats=stats,
        facilities=facilities
    )

@app.route("/membership")
def membership():
    plans = [
        {
            "badge": None,
            "tier": "STARTER",
            "name": "BASIC",
            "price": "Rs. 3,000",
            "period": "/ month",
            "desc": "A simple way to begin your fitness journey.",
            "features": [
                "Gym floor access",
                "Standard equipment",
                "Changing area access"
            ],
            "button_text": "Choose Basic",
            "featured": False
        },
        {
            "badge": "MOST POPULAR",
            "tier": "FOR YOUR ROUTINE",
            "name": "STANDARD",
            "price": "Rs. 5,000",
            "period": "/ month",
            "desc": "Extra support to keep your progress moving.",
            "features": [
                "All Basic benefits",
                "Group fitness classes",
                "Monthly progress check"
            ],
            "button_text": "Choose Standard",
            "featured": True
        },
        {
            "badge": None,
            "tier": "EXTRA SUPPORT",
            "name": "PREMIUM",
            "price": "Rs. 8,000",
            "period": "/ month",
            "desc": "A more guided experience for your goals.",
            "features": [
                "All Standard benefits",
                "Personal training session",
                "Priority class booking"
            ],
            "button_text": "Choose Premium",
            "featured": False
        }
    ]
    return render_template("membership.html", active_page="membership", plans=plans)

if __name__ == "__main__":
    app.run(debug=True)
