import smtplib
from email.mime.text import MIMEText
from email.header import Header
import time

# ---------------- SMTP CONFIG ----------------
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
USERNAME = "adam.towfek3@gmail.com"
PASSWORD = "lkcl atdz nbis rgfd"

# ---------------- CONTACT LIST WITH ID + GENDER ----------------
# id: 1 = English template, 2 = Arabic template
# gender: "male" or "female"
contacts = [
    {"id": 1, "name": "Basile", "email": "m9845@students.eischools.ae"},
]

# ---------------- TEMPLATES ----------------
english_template = """
Dear {name},

https://tinyurl.com/gamingsurvey3
Visit this site and answer my gaming survey!

Sincerely,
Adam
"""

arabic_template = """
{greeting} {name},

أتمنى لك إجازة سعيدة!

مع التحية،
آدم
"""


# ---------------- ARABIC GREETING SELECTOR ----------------
def arabic_greeting(gender):
    if gender == "male":
        return "عزيزي"
    elif gender == "female":
        return "عزيزتي"
    else:
        return "عزيزي/عزيزتي"


# ---------------- TEMPLATE SELECTOR ----------------
def get_template(template_id):
    if template_id == 1:
        return english_template
    elif template_id == 2:
        return arabic_template
    else:
        return english_template


# ---------------- SEND EMAILS ----------------
try:
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(USERNAME, PASSWORD)
except Exception as e:
    print(f"Failed to connect/login: {e}")
    exit()

for person in contacts:
    template = get_template(person["id"])

    # Arabic message needs gender greeting
    if person["id"] == 2:
        greeting = arabic_greeting(person.get("gender", "unknown"))
        body = template.format(name=person["name"], greeting=greeting)
    else:
        body = template.format(name=person["name"])

    # Create MIME email
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = Header("Happy Holidays 🎄", "utf-8")
    msg["From"] = USERNAME
    msg["To"] = person["email"]

    # Send email
    try:
        server.sendmail(USERNAME, person["email"], msg.as_string())
        print(f"Sent to {person['name']} <{person['email']}>")
    except Exception as e:
        print(f"Failed to send to {person['name']}: {e}")

    time.sleep(1)  # Optional delay to avoid spam flags

server.quit()
print("All emails processed.")
