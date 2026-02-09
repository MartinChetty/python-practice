from abc import ABC, abstractmethod 
class VoiceAssistant(ABC): #abstract base class
    @abstractmethod
    def activate_assistant(self):
        pass
    @abstractmethod
    def perform_task(self):
        pass
    @abstractmethod
    def use_builtin_apps(self):
        pass

class Siri(VoiceAssistant):
    def activate_assistant(self):
        print('Hey Siri, activates Siri')
    def perform_task(self) :
        print('Siri is performing task using apple servers')
    def use_builtin_apps(self):
        print('Siri uses the builtin apps of ios')

class Alexa(VoiceAssistant):
    def activate_assistant(self):
        print('Alexa, activates Alexa')
    def perform_task(self):
        print('Alexa is performing task using amazon servers')
    def use_builtin_apps(self):
        print('Alexa uses the builtin apps of fire-os')

class GoogleAssistant(VoiceAssistant):
    def activate_assistant(self):
        print('Ok Google, activates GA')
    def perform_task(self):
        print('GA is performing task using google servers')
    def use_builtin_apps(self):
        print('Google uses the builtin apps of android-os')

def use_assistant(ref):
    ref.activate_assistant()
    ref.perform_task()
    ref.use_builtin_apps()
def main():
    s=Siri()
    a=Alexa()
    ga=GoogleAssistant()

    use_assistant(s)
    use_assistant(a)
    use_assistant(ga)

main()