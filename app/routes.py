from flask import render_template, request, redirect, url_for
from app import app
import re


@app.route("/")
def form():
    return render_template("form.html")


@app.route("/submit", methods=["POST", "GET"])
def submit():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        color = request.form.get("color")
        profession = request.form.get("profession")
        hobbies = request.form.getlist("hobbies")
        level = request.form.get("level")
        hex_color_pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
        professions = ["developer", "designer", "manager"]
        levels = ["beginner", "Advanced"]
        errors = {}

        if not name or len(name) < 2:
            errors['name'] = "Anonymous? Introduce yourself, hero!"

        if "@" not in email:
            errors['email'] = ("It seems the homing pigeon has gotten lost. Please provide your email address so it "
                               "knows its way!")

        if not color:
            errors['color'] = "The world is too grey, pick a colour!"
        elif not re.match(hex_color_pattern, color):
            errors['color'] = "This doesn't look like the real color! Don't fool us!"

        if not profession:
            errors['profession'] = "Come back and indicate your superpower (profession)!"
        elif profession not in professions:
            errors['profession'] = "We don't have that profession in our database! Are you a hacker?"

        if not hobbies:
            errors['hobbies'] = "Don't you have any hobbies at all? Choose at least one!"

        if not level:
            errors['level'] = ("Oops! Looks like you forgot to select a level. Your code is now somewhere between "
                               "'Hello, world!' and"
                                "'Why isn't it working?!'")
        elif level not in levels:
            errors['level'] = "This level of skill does not exist!"

        if errors:
            return render_template("form.html", errors=errors, values=request.form)

        return render_template("result.html", name=name, email=email, color=color, profession=profession,
                               hobbies=hobbies, level=level)
    else:
        return redirect(url_for("form"))
