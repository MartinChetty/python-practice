#Different Methods in Inheritance..
class Messenger:
    def send_message(self):
        print("Text message is sent..")
    def receive_message(self):
        print("Text message is received..")
class InternalMessenger(Messenger):  #Inherited Method
    pass
class WhatsAppMessenger(Messenger):
    def send_message(self):       #Overridden Method
        print("Text, Photos, Videos and Files are sent..")
    def receive_message(self):
        print("Text, Photos, Videos and Files are received..")
    def set_dp(self):           #Specialized Method
        print("DP is set")
    def set_status(self):
        print("Status is set")

im=InternalMessenger()
im.send_message()
im.receive_message()

wam=WhatsAppMessenger()
wam.send_message()
wam.receive_message()
wam.set_dp()
wam.set_status()