import requests
from bs4 import BeautifulSoup
import lxml
import re
import smtplib
###-----------###
SENDER_EMAIL = ""
RECIEVER_EMAIL = "reciever's Email"
SENDER_PASSWORD = ""
DESIRED_IP17_PRICE = 150000000
###-----------###
url = requests.get("https://www.technolife.com/product-165487/%DA%AF%D9%88%D8%B4%DB%8C-%D9%85%D9%88%D8%A8%D8%A7%DB%8C%D9%84-%D8%A7%D9%BE%D9%84-%D9%85%D8%AF%E2%80%8C%D9%84-iphone-17-ch-a-%D8%B8%D8%B1%D9%81%DB%8C%D8%AA-256-%DA%AF%DB%8C%DA%AF%D8%A7%D8%A8%D8%A7%DB%8C%D8%AA-%D8%B1%D9%85-8-%DA%AF%DB%8C%DA%AF%D8%A7%D8%A8%D8%A7%DB%8C%D8%AA---not-active-%D8%B1%D8%AC%DB%8C%D8%B3%D8%AA%D8%B1-%D8%B4%D8%AF%D9%87").text
soup= BeautifulSoup(url,"lxml")
targets = soup.find(name="p",class_="text-[19px] font-semiBold !leading-5 xl:text-[22px] text-primary-shade-1").string
connection = smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=SENDER_EMAIL,password=SENDER_PASSWORD)
###-----------###
items_to_remove = ","

cleaned_price = int(re.sub(items_to_remove,"",targets))

if cleaned_price<= DESIRED_IP17_PRICE:
    connection.send_message(msg=f"Subject: Buy Iphone 17 at {cleaned_price}\n\nIphone 17 is at the right price for Purchasing!",from_addr=SENDER_EMAIL,to_addrs=RECIEVER_EMAIL)
    connection.close()
else:
    connection.close()
