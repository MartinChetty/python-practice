class Messenger:
    def use_keyboard(self):
        print("Using Keyboard..")
    def send_message(self):
        print("Text Message Sent..")
    def receive_message(self):
        print("Text Message Received..")

class WhatsApp(Messenger):
    def send_message(self):
        print("Text, Audio & Video Sent Using WA..")
    def receive_message(self):
        print("Text, Audio & Video Received Using WA..")
    def send_live_location(self):
        print("Live Location Sent Using WA..")
class FacebookMessenger(Messenger):
    def send_message(self):
        print("Text, Audio & Video Sent Using FB..")
    def receive_message(self):
        print("Text, Audio & Video Received Using FB..")
    def use_builtin_apps(self):
        print("Using Builtin Apps Using FB..")
class InstaMessenger(Messenger):
    def send_message(self):
        print("Text, Audio & Video Sent Using Insta..")
    def receive_message(self):
        print("Text, Audio & Video Received Using Insta..")
    def add_filter(self):
        print("Adding Filters Using Insta..")

def use_messenger(ref):  #The Working of Polymorphism..        )
    ref.use_keyboard()                        #                )
    ref.send_message()                        #                )POLYMORPHIC
    ref.receive_message()                     #.               )
    
    if type(ref) == WhatsApp:
        ref.send_live_location()
    if type(ref) == FacebookMessenger:
        ref.use_builtin_apps()
    if type(ref) == InstaMessenger:
        ref.add_filter()
        
wa=WhatsApp()
fb=FacebookMessenger()
insta=InstaMessenger()

#By Using Polymorphism..
use_messenger(wa)
use_messenger(fb)
use_messenger(insta)

'''wa.use_keyboard()
wa.send_message()
wa.receive_message()

fb.use_keyboard()
fb.send_message()
fb.receive_message()

insta.use_keyboard()
insta.send_message()
insta.receive_message()'''