from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "home"
        layout = BoxLayout(orientation='vertical', padding=50)
        layout.add_widget(Label(text="Welcome to Mood Tracker!", font_size=32))
        self.add_widget(layout)