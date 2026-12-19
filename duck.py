import socket
import sys
import os
import subprocess
import time
import random
aliasargs=[]
names={}
server = "127.0.0.1"       #settings
chans = ["#main","#bread","#duckhunt"]
botnick = "duckbot"
loc="/opt/ircbot/"
stats={}
timetilduck=1
curducktime=time.time()
rec=0
duckon=0
recfile=""
recname=""
def saveconf():
 f=open(loc+server+"Duckstats","w")
 totallines=""
 for x in names:
  line=x+" "+str(names[x])
  print(line)
  totallines=totallines+line+"\n"
 f.write(totallines)
 f.close()
def readconf():
 f=open(loc+server+"Duckstats","r")
 lines=f.readlines()
 for x in lines:
  z=x.split(" ")
  names[z[0]]=int(z[1])
try:
 readconf()
except:
 names={}
recd=[]
irc = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #defines the socket
print("connecting to:"+server)
irc.connect((server, 6667))                                                         #connects to the server
def ircsend(msg):
 print("sending|",msg)
 irc.send(msg.encode('utf-8'))
ircsend("USER "+ botnick +" "+ botnick +" "+ botnick +" :This is a fun bot!\n") #user authentication
ircsend("NICK "+ botnick +"\n")                            #sets nick
ircsend("NICK "+ botnick +"\n")                            #sets nick
ircsend("PRIVMSG nickserv :iNOOPE\r\n")   #auth
text=irc.recv(4040).decode("utf-8", errors='ignore')
print(text)
duckchan=""
for x in chans:ircsend("JOIN "+ x +"\n")
while 1:    #puts it in a loop
  raw=irc.recv(2040).decode("utf-8", errors='ignore')  #receive the text
  raw=raw.split("\n")
  for text in raw:
   name="NoName"
   if text.find("!")!=-1 and text[0]==":":
     name=text[1:text.find("!")]
     print("name",name)
   print(text)   #print text to console
   if text.find("End of /MOTD command.")!=-1:
      for x in chans:ircsend("JOIN "+ x +"\n")
   if text.find("PRIVMSG #")!=-1: #handle commands
      command=text[text.find("PRIVMSG"):999]
      chan=command[command.find("#"):999]
      chan=chan[0:chan.find(":")-1].strip()
      print("|"+chan+"|")
      command=command[command.find(":")+2:999].replace("\r","").split(" ")
      print("cmd",command)
      print(timetilduck,curducktime)
      out=""
      timetilduck-=1
      if command[0]=="duckstats":
       if len(command)==2:name=command[1]
       try:out=name+" caught "+str(names[name])+" ducks"
       except:out="Name not found"
      if command[0]=="bef":
       if curducktime-time.time()>-600 and duckon==1:
        if name in names:
         names[name]+=1
        else:names[name]=1
        out=name+" befriended a duck in "+str(time.time()-curducktime)[0:3]+" seconds "+name+" has befriended "+str(names[name])+" ducks"
        saveconf()
        curducktime=0
        duckon=0
       else:
        out=name+" put out some bread but there was no duck"
      if timetilduck<1:
       timetilduck=random.randint(30,500)
       out="\_o<  QUACK! (A duck has appeared!)"
       if random.randint(0,2)==1:chan="#duckhunt"
       duckchan=chan
       duckon=1
       curducktime=time.time()
      longout=[]
      if out!="":ircsend("PRIVMSG "+chan+" :"+ out+"\n")
      if longout!=[]:
       y=0
       for x in longout:
        y+=1
        ircsend("PRIVMSG "+chan+" :"+x+"\n")
        if y>3:time.sleep(0.1)
        if y>5:time.sleep(0.25)
        if y>10:time.sleep(0.1)
        if y>15:
         y=0
         break
   if text.find("PRIVMSG "+botnick+" :") !=-1: #allow for direct control of bot
     ircsend(text.split("PRIVMSG "+botnick+" :")[1]+"\n")        #join the chan
   if text.find('PING') != -1:                          #check if 'PING' is found
      ircsend('PONG ' + text.split() [1] + '\r\n') #returnes 'PONG' back to the server (prevents pinging out!
      timetilduck-=10
      print(timetilduck,"duckclock :3")
      if timetilduck<-20:
       curducktime=time.time()
       timetilduck=random.randint(20,100)
       ircsend("PRIVMSG #duckhunt \_o<  QUACK! (A duck has appeared!) type :bef to befriend:\n")
       duckon=1
