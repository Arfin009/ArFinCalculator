from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class CalculatorApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        layout.add_widget(Label(
            text="ArFin Calculator",
            font_size=30
        ))

        self.num1 = TextInput(
            hint_text="First number",
            multiline=False,
            input_filter="float",
            font_size=22
        )
        layout.add_widget(self.num1)

        self.num2 = TextInput(
            hint_text="Second number",
            multiline=False,
            input_filter="float",
            font_size=22
        )
        layout.add_widget(self.num2)

        buttons = [
            ("Addition (+)", "+"),
            ("Subtraction (-)", "-"),
            ("Multiplication (×)", "*"),
            ("Division (÷)", "/")
        ]

        for title, operation in buttons:
            btn = Button(text=title, font_size=20)
            btn.bind(
                on_press=lambda instance, op=operation:
                self.calculate(op)
            )
            layout.add_widget(btn)

        self.result = Label(
            text="Result will appear here",
            font_size=24
        )
        layout.add_widget(self.result)

        return layout

    def calculate(self, operation):
        try:
            a = float(self.num1.text)
            b = float(self.num2.text)

            if operation == "+":
                answer = a + b
            elif operation == "-":
                answer = a - b
            elif operation == "*":
                answer = a * b
            elif operation == "/":
                if b == 0:
                    self.result.text = "Cannot divide by zero"
                    return
                answer = a / b

            self.result.text = f"Result: {answer}"

        except ValueError:
            self.result.text = "Please enter valid numbers"

CalculatorApp().run()
