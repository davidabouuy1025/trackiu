from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "login"

        layout = BoxLayout(orientation='vertical', padding=50, spacing=20)

        header = Label(text="Mood Tracker", font_size=32)
        layout.add_widget(header)

        self.username = TextInput(hint_text="New Username", multiline=False, font_size=20, size_hint_y=None, height=50)
        self.password = TextInput(hint_text="New Password", multiline=False, password=True, font_size=20, size_hint_y=None, height=50)
        self.login_btn = Button(text="Log In", font_size=20, size_hint_y=None, height=50)

        self.login_btn.bind(on_press=self.login)

        layout.add_widget(self.username)
        layout.add_widget(self.password)
        layout.add_widget(self.login_btn)

        self.add_widget(layout)

    def login(self, instance):
        self.manager.current = "home"