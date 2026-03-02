from js import document

# -------------------
# SIGN UP PAGE
# -------------------

def create_account(event):

    username = document.getElementById("username").value
    password = document.getElementById("password").value
    result = document.getElementById("result")

    has_letter = any(c.isalpha() for c in password)
    has_number = any(c.isdigit() for c in password)

    if username == "":
        result.innerText = "Please enter a username."

    elif len(username) < 7:
        result.innerHTML = "<div class='error'>Username must be at least 7 characters.</div>"

    elif len(password) < 10:
        result.innerHTML = "<div class='error'>Password must be at least 10 characters.</div>"

    elif not has_letter or not has_number:
        result.innerHTML = "<div class='error'>Password must contain letters and numbers.</div>"

    else:
        result.innerHTML = "<div class='success'>Account Created Successfully!</div>"


# -------------------
# TEAM CHECKER
# -------------------

def check_team(event):

    registered = document.getElementById("registered").value
    medical = document.getElementById("medical").value
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value

    output = document.getElementById("team_result")

    if registered != "Yes":
        output.innerHTML = "<div class='error'>You must register online.</div>"

    elif medical != "Yes":
        output.innerHTML = "<div class='error'>Medical clearance required.</div>"

    else:

        if section == "Ruby":
            team = "Red Bulldogs"
            img = "red.png"

        elif section == "Emerald":
            team = "Green Hornets"
            img = "green.png"

        elif section == "Sapphire":
            team = "Yellow Tigers"
            img = "yellow.png"

        elif section == "Topaz":
            team = "Blue Bears"
            img = "blue.png"

        elif section == "Jade":
            team = "Yellow Tigers"
            img = "yellow.png"

        else:
            team = "Unknown"
            img = ""

        output.innerHTML = f"""
        <div class="popup">
            <div>Your Team</div>
            <img class="team-img" src="{img}">
            <div>{team}</div>
        </div>
        """


# -------------------
# PLAYERS LIST
# -------------------

players = [
"Althea Mauri Francisco",
"Ashlei Reodica",
"Ashley Mondragon",
"Cristina Wen Hsu",
"Dannielle Luna Dimasuhid",
"Denise Juatchon",
"Ebtisam A Al Hazmi",
"Ely Defensor",
"Enzo Josh Macaranas",
"Ethan Drei S Belsa",
"Francesca Meyer Cruz",
"Francis Lilagan",
"Gabriel Emilio Natividad",
"Giana Zoe Bernas",
"Hendrich Mathis Ong",
"Jamie Alyanna Castelo",
"Judah Judge",
"Julianna Calaycay",
"Lance Naldoza",
"Miguel Ramos",
"Pain Adler Mateo",
"Queeny Haraj Ramos",
"Sam Luna",
"Samantha Ramos",
"Sofia Ng",
"Trisha Paz",
"Vaughn Repolona",
"Yaniszsol Aeiou Alvarez"
]


def show_players(event):

    output = document.getElementById("players")

    text = f"<h3>Total Players: {len(players)}</h3>"

    number = 1

    for name in players:
        text += f"<div>{number}. {name}</div>"
        number += 1

    output.innerHTML = text