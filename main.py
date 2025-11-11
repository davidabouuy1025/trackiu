from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen

from gui.login_screen import LoginScreen
from gui.home_screen import HomeScreen

class MoodTrackerApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen())
        sm.add_widget(HomeScreen())
        return sm

if __name__ == "__main__":
    MoodTrackerApp().run()
