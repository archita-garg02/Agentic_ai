from database.db import get_database

db = get_database()

projects = db["projects"]
skills = db["skills"]
education = db["education"]
experience = db["experience"]
certifications = db["certifications"]
contact = db["contact"]
socials = db["socials"]