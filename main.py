# To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.
# See the solution video in the 100 Days of Python Course for explainations.


from datetime import datetime
import pandas
import random
import smtplib
import os

# import os and use it to get the Github repository secrets
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
RECEIVER_EMIAL = os.environ.get("RECEIVER_EMAIL")
now = dt.datetime.now()
today = (now.month, now.day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {(row.month,row.day):row for (index,row) in data.iterrows()}
if today in birthdays_dict:
    file_num = random.randrange(1,4)
    file = f"letter_templates/letter_{file_num}.txt"
    with open(file) as letter_file:
        letters = letter_file.read()
        new_letters = letters.replace("[NAME]", birthdays_dict[today]["name"])
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=my_password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=RECEIVER_EMAIL,
                            msg=f"Subject:Happy Birthday\n\n{new_letters}")
