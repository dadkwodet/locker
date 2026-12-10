from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.clock import Clock

CORRECT_CODE = "772"


class LockerScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.entered = ""
        self.unlocked = False
        Window.clearcolor = (0.02, 0.02, 0.02, 1)

        # Контейнер для всего интерфейса, чтобы скрыть разом
        self.ui = FloatLayout()

        self.title = Label(
            text="[b]СИСТЕМА ЗАБЛОКИРОВАНА[/b]",
            markup=True, font_size='24sp',
            color=(1, 0.1, 0.1, 1),
            pos_hint={'center_x': 0.5, 'top': 0.95},
            size_hint=(0.9, 0.1),
        )
        self.title.bind(on_touch_down=self.emergency_exit)
        self.ui.add_widget(self.title)

        self.test_hint = Label(
            text="[i]Подсказка: код 772[/i]",
            markup=True, font_size='14sp',
            color=(0.9, 0.9, 0.3, 1),
            pos_hint={'center_x': 0.5, 'top': 0.86},
            size_hint=(0.9, 0.05),
        )
        self.ui.add_widget(self.test_hint)

        self.display = Label(
            text="_ _ _", font_size='48sp',
            color=(0, 1, 0, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.72},
            size_hint=(0.9, 0.15),
        )
        self.ui.add_widget(self.display)

        self.hint = Label(
            text="Введите код", font_size='16sp',
            color=(0.6, 0.6, 0.6, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.6},
            size_hint=(0.9, 0.05),
        )
        self.ui.add_widget(self.hint)

        keypad = BoxLayout(
            orientation='vertical', spacing=8, padding=20,
            size_hint=(0.9, 0.45),
            pos_hint={'center_x': 0.5, 'center_y': 0.32},
        )
        rows = [['1','2','3'], ['4','5','6'], ['7','8','9'], ['C','0','OK']]
        for row in rows:
            r = BoxLayout(orientation='horizontal', spacing=8)
            for key in row:
                b = Button(text=key, font_size='24sp',
                           background_color=(0.15,0.15,0.15,1),
                           color=(0,1,0,1) if key.isdigit() else (1,0.3,0.3,1))
                b.bind(on_press=self.on_key)
                r.add_widget(b)
            keypad.add_widget(r)
        self.ui.add_widget(keypad)

        self.add_widget(self.ui)

        self._press_clock = None
        self._exit_triggered = False

    def emergency_exit(self, instance, touch):
        if self.title.collide_point(*touch.pos):
            self._press_clock = Clock.schedule_once(self._do_exit, 2.0)
        return False

    def on_touch_up(self, touch):
        if self._press_clock:
            self._press_clock.cancel()
            self._press_clock = None
        return super().on_touch_up(touch)

    def _do_exit(self, dt):
        if not self._exit_triggered:
            self._exit_triggered = True
            App.get_running_app().stop()

    def on_key(self, btn):
        if self.unlocked:
            return

        key = btn.text
        if key == 'C':
            self.entered = ""
            self.display.text = "_ _ _"
            self.hint.text = "Введите код"
            self.title.text = "[b]СИСТЕМА ЗАБЛОКИРОВАНА[/b]"
            self.title.color = (1, 0.1, 0.1, 1)
        elif key == 'OK':
            if self.entered == CORRECT_CODE:
                self.unlocked = True
                self.ui.clear_widgets()  # <-- сносим весь интерфейс
                Window.clearcolor = (0.02, 0.02, 0.02, 1)

                # сообщение на пару секунд и авто-выход
                done = Label(
                    text="[b]РАЗБЛОКИРОВАНО[/b]",
                    markup=True,
                    font_size='28sp',
                    color=(0, 1, 0, 1),
                    pos_hint={'center_x': 0.5, 'center_y': 0.5},
                    size_hint=(0.9, 0.2),
                )
                self.add_widget(done)
                Clock.schedule_once(lambda dt: App.get_running_app().stop(), 1.5)
            else:
                self.title.text = "[b]НЕВЕРНЫЙ КОД[/b]"
                self.title.color = (1, 0.5, 0, 1)
                self.entered = ""
                self.display.text = "_ _ _"
                self.hint.text = "Попробуйте снова"
        else:
            if len(self.entered) < 3:
                self.entered += key
                self.display.text = " ".join(self.entered) + " _ " * (3 - len(self.entered))


class LockerApp(App):
    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)
        return LockerScreen()


if __name__ == "__main__":
    LockerApp().run() 