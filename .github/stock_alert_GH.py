# THIS CODE IS A CLONE OF THE CODE UNDER REPO PYTHON\STOCK ALERT
# THE DIFFERENCE IS THAT THIS ONE IS SCHEDULED ON GITHUB

import yfinance as yf
import smtplib
from email.message import EmailMessage
from os import environ
from datetime import datetime

# YOUR E-MAIL
Email = environ["GMAIL_APP_SMTP_EMAIL"]

# E-MAIL ACCT PWD
APP_PASSWORD = environ["GMAIL_APP_SMTP_PASSWORD"]
APP_PASSWORD = APP_PASSWORD.replace(" ", "")

nbr = 8
Errors = [ ]
for i in range(1,nbr+1):
    # TICKER SYMBOL
    Ticker = environ[f"TICKER{i}_VALUE"] 
    Target = float(environ[f"TICKER{i}_TARGET"])
    print(f"Ticker: {Ticker} - Target: {Target}")

    # CODE
    data = yf.Ticker(Ticker).history(period="1d")

    if data.empty:
        Errors.append(f"No price data returned for {Ticker}\n")
        # raise RuntimeError("No price data returned")
    else:
        price = data["Close"].iloc[-1]

    if price > Target:
        msg = EmailMessage()
        msg["To"] = Email 
        msg["From"] = Email
        msg["Subject"] = Ticker + " Stock Alert"
        msg.set_content(f"{Ticker} is above {Target:.2f}: {price:.2f}")

        # OPTION B (may be better)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
            s.login(Email , APP_PASSWORD)
            s.send_message(msg)

        # OPTION A
        # with smtplib.SMTP("smtp.gmail.com", 587) as s:
                # s.ehlo()
                # s.starttls()  # Upgrades connection to secure TLS
                # s.ehlo()
                # s.login(Email , APP_PASSWORD)
                # s.send_message(msg)    
    else:
        print("Price is not above target:",Target,"\n")

# RUNS A SMTP CHECK AND SENDS REMINDER IN THE FIRST WEEK OF THE MONTH
if datetime.now().day in [1, 14, 29]:
    msg = EmailMessage()
    msg["To"] = Email
    msg["From"] = Email
    msg["Subject"] = "Monthly Agent Test - Stock Alert"
    msg.set_content("Monthly confirmation: GitHub Actions and SMTP are working.")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(Email, APP_PASSWORD)
        s.send_message(msg)

if Errors != []:
    msg = EmailMessage()
    msg["Subject"] = "Error in the stock alert code"
    msg["To"] = Email
    msg["From"] = Email 
    msg.set_content("\n".join(Errors))

    # OPTION B (may be better)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(Email , APP_PASSWORD)
        s.send_message(msg)
