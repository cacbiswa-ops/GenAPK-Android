
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex


class CalculatorApp(App):

    def build(self):
        self.expression = ""

        # Main layout
        main = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        main.canvas.before.clear()
        Window.clearcolor = get_color_from_hex("#151923")

        # Display
        self.display = Label(
            text="0",
            font_size=45,
            halign="right",
            valign="middle",
            color=(1, 1, 1, 1),
            size_hint=(1, 0.25)
        )

        self.display.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )

        main.add_widget(self.display)

        # Buttons
        buttons = [
            ["AC", "DEL", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "=",]
        ]

        grid = GridLayout(
            cols=4,
            spacing=8,
            size_hint=(1, 0.75)
        )

        for row in buttons:
            for text in row:

                color = "#292F3F"

                if text in ["+", "-", "*", "/", "%"]:
                    color = "#FF9500"

                if text == "=":
                    color = "#00B894"

                if text == "AC":
                    color = "#E74C3C"

                btn = Button(
                    text=text,
                    font_size=25,
                    background_normal="",
                    background_color=get_color_from_hex(color),
                    color=(1, 1, 1, 1)
                )

                btn.bind(
                    on_press=lambda instance:
                    self.button_click(instance.text)
                )

                grid.add_widget(btn)

        # Empty fourth cell in last row
        grid.add_widget(Label())

        main.add_widget(grid)

        return main

    def button_click(self, value):

        if value == "AC":
            self.expression = ""

        elif value == "DEL":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                result = eval(self.expression)
                self.expression = str(result)
            except:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""

            self.expression += value

        self.display.text = self.expression or "0"


if __name__ == "__main__":
    CalculatorApp().run()
