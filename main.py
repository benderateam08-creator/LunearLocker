from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.core.text import LabelBase
import os

# --- НАСТРОЙКИ ---
SECRET_CODE = "2407"
SECONDS_TOTAL = 24 * 60 * 60  # 24 часа
BG_COLOR = (0, 0, 0, 1) 
TEXT_COLOR = (1, 0, 0.2, 1) 

# Включаем стандартный моноширинный шрифт
LabelBase.register(name='RobotoMono', fn_regular='RobotoMono-Regular.ttf')

# --- ТВОЙ ПОЛНЫЙ АРТ ---
ASCII_ART = r"""
#@@#@@##@@##@@@@#@@#@@##@@##@@#@@##@@##@@##@@#@@##@##@@###@@##@@##@@#@@#
@##@##@@##@@#@##@@@@##@@##@@##@##@@##@@**#*#**#@##@@###@@@@##@##@@##@##@
#@@@@@@###@#+-++-@@##@@@@@##@#@@@@@@#++.--.. ..---###@#@@##@@@@@#@@@##@#
#@@##@##@#+-*-++..+#####@@@@@@@##@@##*+.-..-.-..+.--.-#@###@@@###@##@##@
@##@##@@*.... .. ...+###@@##@###@#@#@*. . .-..... .. .. .**#@#@@##@@##@#
#@##@@@#*-......... .+@@###@##@@#@#@@##-.@*-+****..  ...-...+@##@@##@@#@
@@@@##--.-..-.--....-..*@@@@####@#@@@*.++@@##@*+.-@@#*. ...-.--@####@@@#
#@@#+.+-.-..-..      -.-*@##@@#@#@@#--*-#@#@@#@@##@*.+###-.. -..-#@###@#
@##@+.--.-++.        +.-##@@#@@@@###*+.#@@@##@@#@@@#@@@+-###-...-.+@@###
#-.+---+-*+.       .+-+@@@##@@#@@#@-#-##@##@@@#@@@#@@####@*-#@-.- -+@#@@
#-.. ..- -++      -.-*@@##@@#@@##@.*-+@@@###@#@@##@##@@@@##@@+**. ..*@##
*-.-.-.- ....     .*#@##@@##@@#@@..+*##@#@@@#@##@@#@@####@@####+-..-.+@@
-..-.- ..-..........+#@@##@@##@#-+-*#@@##@#@@@@@@#@##@@@@##@##@@#+-.-.+#
.-.- * .... -..+-*- ++@@@@##@@#+*.+@@##@@#@@####@@#@@@@##@@#@@##@@*+*.-#
--.-.+.--*--++*-.*-.-+@#@@#####-**@##@@##@##@@@@@@#@@##@@##@##@@##@@*.-#
...... ..-..-. .. -.-.+@##@@##.+-##@@##@@#@##@#@##@##@@@@@@@#@@@#####*-*
.. . ....-..-..-....--+#@@##+...*@@##@@##@#@@@@#@@#@@####@@#@@##@@##@#.*
.....-........ -.-. ....+*-.....-@#@@##@@#@@###@##@####@@#@@##@@##@@#@*+
 . . . . ..... ....  ...... ...-@##@#@@##@@#@##@##@##@@@@##@##@@##@@#@#*
 . . . . .. ..    .    . .  ...##@@@#@@##@@@#@#@###@@####@@#@@##@@##@#@#
...... . ..... ..-.      . .++@@@##@@##@@@@@#@##@@###@@@@@@@@#@@##@#@@#@
...... ..-.... -..*-      .--@#@@#@@#@@#@@#@@@@@##@###@@@##@#@##@#@#@#@@
--.... ..+-.-....-*+.     +*.+###@@##@@@#@@#@@##@@#@@@@##@@#@@###@#@##@#
.+.---.+.+-.-- --.*-.    .*-+.#@@##@@#@@@##@##@@##@##@@#@@#@##@@##@#@@#@
.-.-.- -.+-....---*-.   .+*.+ +*#####@@##@##@@##@@#@##@@@@@#@@##@@@@#@@#
--.-.. +.*.....-. +*.   +#..-.++@@@#@##@@#@@##@@@@@@@##@@##@@#@@#@##@@#@
.+.-.-.+.+...-....*-.  +*-.-###-+##@#@@##@##@#@@##@##@@##@@##@##@#@@##@#
.-.-.- -.+. .+    .   .+--#-*#@####@@##@@#@##@##@@#@@##@@##@##@@#@##@##@
+-.-.+.+..-..-       .-*..#@@@@##@@##@@##@#@@#@@##@@#@@##@@#@@####@@##@#
--.+.+.-.-...        ++-.+##@@#@@##@@##@@#@@#@##@@@#@@#@@##@##@@@@##@##@
--...- ..+...        *.-.+*@##@#@####@@##@@#@@##@##@@@@##@@#@@####@@##@#
.-.... ..-...      .-- ...-+#@@@@#@@@@@@@##@##@##@@@@##@@@@@##@@##@@@@@@
.-.-.+ -.+.        -*  ...---##@###@@@@##@##@@#@@##@#@@##@@#@@##@@##@###
.-.. . +.-.-      --+- ...+.-+@##@@##@@@@##@##@@#@@#@##@@##@##@@##@@#@@#
--.-.+.+.---     .#-.. -..--#*+-@##@@##@#@##@@##@#@##@@##@@#@@##@@#@@##@
.-.-.+ -.-..    ..*. . -.---##@-+##@@##@@##@##@@#@##@##@@#@@##@@##@@#@#@
...-.- -.-..    -..  ..-..-.-+#@#@@##@@##@@#@@#@##@@#@@##@@@@@##@@#@##@#
.. . . . .      -.     .  ...-*@@##@@##@@##@#@##@@#@@@###@@#@#@#@@##@@##
"""

class LockerScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = [5, 5, 5, 5]
        self.spacing = 5
        self.remaining_seconds = SECONDS_TOTAL
        
        self.art_label = Label(
            text="", 
            font_name='RobotoMono', 
            font_size='6sp', 
            color=TEXT_COLOR, 
            halign='left', 
            valign='top',
            size_hint=(1, 1),
        )
        self.art_label.bind(size=lambda instance, value: setattr(instance, 'text_size', (value[0], None)))
        self.add_widget(self.art_label)
        
        self.status_label = Label(text="Printing art...", font_name='RobotoMono', font_size='12sp', color=TEXT_COLOR, size_hint_y=None, height=30)
        self.add_widget(self.status_label)
        
        self.print_index = 0
        Clock.schedule_interval(self.print_art, 0.01)

    def print_art(self, dt):
        if self.print_index < len(ASCII_ART):
            self.art_label.text = ASCII_ART[:self.print_index+15]
            self.print_index += 15
        else:
            Clock.unschedule(self.print_art)
            self.status_label.text = "Готово."
            Clock.schedule_once(self.show_menu, 2)

    def show_menu(self, dt):
        self.clear_widgets()
        
        menu_layout = BoxLayout(orientation='vertical', spacing=15, padding=[20, 100, 20, 50])
        
        menu_layout.add_widget(Label(text="ВЫ ПОПАЛИСЬ НА LUNEARLOCKER", font_size='18sp', color=TEXT_COLOR, bold=True, halign='center'))
        menu_layout.add_widget(Label(text="Чтобы разблокировать, напишите\nв Telegram (@Flovexy)", font_size='14sp', color=(1,1,1,1), halign='center'))
        
        self.pwd_input = TextInput(hint_text="Введите пароль", password=True, multiline=False, size_hint=(0.8, None), height=50, pos_hint={'center_x': 0.5})
        self.pwd_input.bind(on_text_validate=self.check_password)
        menu_layout.add_widget(self.pwd_input)
        
        self.error_label = Label(text="", font_size='12sp', color=TEXT_COLOR, halign='center')
        menu_layout.add_widget(self.error_label)
        
        self.timer_label = Label(text="ДО ВАШЕЙ МУЧИТЕЛЬНОЙ СМЕРТИ ОСТАЛОСЬ:\n24:00:00", font_size='16sp', color=TEXT_COLOR, bold=True, halign='center')
        menu_layout.add_widget(self.timer_label)
        
        self.add_widget(menu_layout)
        Clock.schedule_interval(self.update_timer, 1)

    def check_password(self, instance):
        if instance.text == SECRET_CODE:
            App.get_running_app().stop()
        else:
            self.error_label.text = "ЗАМЕЧЕНО: НЕПРАВИЛЬНЫЙ ВВОД ПАРОЛЯ\nПРЕДОТВРАЩЕНИЕ LUNEARLOCKER ОШИБКА"
            instance.text = ""
            Clock.schedule_once(lambda dt: setattr(self.error_label, 'text', ''), 3)

    def update_timer(self, dt):
        if self.remaining_seconds <= 0:
            App.get_running_app().stop()
            return False
        hours = self.remaining_seconds // 3600
        minutes = (self.remaining_seconds % 3600) // 60
        secs = self.remaining_seconds % 60
        self.timer_label.text = f"ДО ВАШЕЙ МУЧИТЕЛЬНОЙ СМЕРТИ ОСТАЛОСЬ:\n{hours:02d}:{minutes:02d}:{secs:02d}"
        self.remaining_seconds -= 1
        return True

class LockerApp(App):
    def build(self):
        Window.fullscreen = 'auto'
        return LockerScreen()

if __name__ == '__main__':
    LockerApp().run()
