#default import for emailserver connection
import smtplib
#deafalt import for media
from email.mime.multipart import MIMEMultipart

message = MIMEMultipart("alternative")
#the email youll send it from

my_email = "passnowtutors@gmail.com"

password_key = "vtes shoz uoco rgpw"

#SMTP Server and port no for GMAIL.com
gmail_server = "smtp.gmail.com"
gmail_port = 587

#startting connection
my_server = smtplib.SMTP(gmail_server, gmail_port)
my_server.ehlo() #identify the client to the server
my_server.starttls() #enables encryption

#loggin in
my_server.login(my_email, password_key)

#import for text
from email.mime.text import MIMEText

#text content
text_content = "Sup Nigga, this an automated message"

#making the email
message.attach(MIMEText(text_content))

#import for image
from email.mime.image import MIMEImage
import os #using operating system
#getpath
Image_path = 'C:\\Users\\eashi\\OneDrive\\Documents\\PassNowTutoring\\PassNowTutoring\\Auto Email\\CSC.jpg'

#readimage
Image_img = open(Image_path, 'rb').read()

#Attach image to message
message.attach(MIMEImage(Image_img,name = os.path.basename(Image_path)))

#import for pdf
from email.mime.application import MIMEApplication
File_path = 'C:\\Users\\eashi\\OneDrive\\Documents\\PassNowTutoring\\PassNowTutoring\\Auto Email\\CSC2.pdf'

#ReadPdf
with open(File_path, 'rb') as f:
    file = MIMEApplication(f.read(),name = os.path.basename(File_path))
    file['Content-Disposition'] = f'attachment; filename = "{os.path.basename(File_path)}"'
    
    message.attach(file)
    

#person receving the email
reciever = "eashimwe@gmail.com"

#sending the email
my_server.send_message( from_addr =my_email, to_addrs = reciever, msg =message)

#closing
my_server.quit()

print("email sent")