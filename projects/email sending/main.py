#import required modules
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv



#loading dotenv file
load_dotenv()



SMTP_SERVER="smtp.gmail.com"
SMTP_PORT=587
SENDER_EMAIL=os.getenv("SENDER_EMAIL")
SENDER_PASSKEY=os.getenv("SENDER_PASSKEY")


def singleEmailSend(to_email:str,subject:str,body:str):
    msg=MIMEMultipart()
    msg['subject']=subject
    msg['TO']=to_email
    msg['From']=SENDER_EMAIL
    msg.attach(MIMEText(body,'plain'))


    try:
        # start server configuration
        server=smtplib.SMTP(SMTP_SERVER,SMTP_PORT)
        #start server
        server.starttls()
        #login to server
        server.login(SENDER_EMAIL,SENDER_PASSKEY)
        server.sendmail(from_addr=SENDER_EMAIL,to_addrs=to_email,msg=msg.as_string())
        #stoping server
        server.quit()
        return f"Successfully email send to {to_email}"
    
    except Exception as e:
        return f"something wrong while sending an email an error occured:{e}"
    

#calling function
to_addr=input("enter to email address:")
subject=input("enter Email subject")
body=input("enter email body")
print(singleEmailSend(to_email=to_addr,subject=subject,body=body))