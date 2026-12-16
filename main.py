from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.graphics import Color, Rectangle
def calculate(num1, num2, operation):
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "**":
        return num1 ** num2
    elif operation == "%":
        return num1 % num2
    elif operation == "/":
        if num2 == 0:
            return None
        return num1 / num2
    else:
        return None
class CalculatorApp(App):
    def build(self):
        layout = BoxLayout(orientation= "vertical",padding =10, spacing = 10)
        with layout.canvas.before:
            Color(0.08,0.08,0.12,1)
            self.rect = Rectangle(pos=layout.pos,size = layout.size)
        row1 = BoxLayout(orientation = "horizontal")
        row2 = BoxLayout(orientation = "horizontal")
        row3 = BoxLayout(orientation = "horizontal")
        row4 = BoxLayout(orientation = "horizontal")
        self.display = Label(text ="0", font_size = 50,color = (1,1,1,1),bold = True)
        self.first_number = None
        self.operation = None
        self.history = []
        try:
            with open("calculator_history.txt","r") as file:
                for line in file:
                    self.history.append(line.strip())
        except FileNotFoundError:
            pass
        layout.add_widget( self.display)
        button = Button(text ="1",font_size = 30,background_normal = "", background_color = (0.2,0.2,0.3,1),color = (1,1,1,1)
        )
        button.bind(on_press=self.button_pressed)
       
        row3.add_widget(button)     
        button2 = Button(text="2",font_size =30,background_normal ="",background_color = (0.2,0.2,0.3,1),color = (1,1,1,1)
        )
        button2.bind(on_press=self.button_pressed)
        row3.add_widget(button2)
        button3 = Button(text= "3",font_size =30,background_normal = "",background_color =(0.2,0.2,0.3,1),color =(1,1,1,1)
        )
        button3.bind(on_press=self.button_pressed)
        row3.add_widget(button3)
        button4 = Button(text="4",font_size = 30,background_normal = "",background_color = (0.2,0.2,0.3,1),color =(1,1,1,1)
        )
        button4.bind(on_press= self.button_pressed)
        row2.add_widget(button4)
        button5 = Button(text="5", font_size=30,background_normal = "",background_color = (0.2,0.2,0.3,1),color =(1,1,1,1)
        )
        button5.bind(on_press= self.button_pressed)
        row2.add_widget(button5)
        button6 = Button(text = "6",font_size=30,background_normal = "",background_color = (0.2,0.2,0.3,1),color = (1,1,1,1)
        )
        
        button6.bind(on_press= self.button_pressed)
        row2.add_widget(button6)
        button7 = Button(text = "7",font_size = 30,background_normal= "",background_color = (0.2,0.2,0.3,1),color = (1,1,1,1)
        )
        button7.bind(on_press= self.button_pressed)
        row1.add_widget(button7)
        button8 = Button(text = "8",font_size = 30,background_normal = "",background_color = (0.2,0.2,0.3,1),color =(1,1,1,1)
        )
        button8.bind(on_press= self.button_pressed)
        row1.add_widget(button8)
        button9 = Button(text ="9",font_size = 30,background_normal= "",background_color = (0.2,0.2,0.3,1),color =(1,1,1,1)
        )
        button9.bind(on_press = self.button_pressed)
        row1.add_widget(button9)
        layout.add_widget(row1)
        layout.add_widget(row2)
        layout.add_widget(row3)
        layout.add_widget(row4)        
        button0 = Button(text = "0", font_size = 30)
        plus_button = Button(text ="+",font_size= 30)
        minus_button = Button(text = "-", font_size = 30)
        minus_button.bind(on_press=self.operation_pressed)
        row4.add_widget(minus_button)
        multiply_button = Button(text="*",font_size = 30)
        divide_button = Button(text = "/",font_size = 30)
        clear_button = Button(text = "C",font_size=30)
        history_button = Button(text="History", font_size=20)
        history_button.bind(on_press=self.show_history)
        row4.add_widget(history_button)
        clear_button.bind(on_press = self.clear_pressed)
        row4.add_widget(clear_button)
        divide_button.bind(on_press = self.operation_pressed)
        row4.add_widget(divide_button)
        multiply_button.bind(on_press= self.operation_pressed)
        row4.add_widget(multiply_button)
        equals_button = Button(text= "=",font_size = 30)
        equals_button.bind(on_press=self.equals_pressed)
        row4.add_widget(equals_button)
        plus_button.bind(on_press = self.operation_pressed)
        row4.add_widget(plus_button)
        button0.bind(on_press = self.button_pressed)
        row4.add_widget(button0)
        return layout
    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    def clear_pressed(self,instance):
        self.display.text = "0"
        self.first_number = None
        self.operation = None
    def show_history(self, instance):
        history_text = "\n".join(self.history)
        popup = Popup(title="Calculation History",
                      content=Label(text=history_text),
                      size_hint=(0.8, 0.6))
        popup.open()
            
            
            
       
    
    def equals_pressed(self,instance):
        
        second_number = float(self.display.text)
        result = calculate(self.first_number,second_number, self.operation)
        if result is None:
            self.display.text = "Error"
        else:
            self.history.append(f"{self.first_number} {self.operation} {second_number} = {result}")
            with open("calculator_history.txt","a") as file:
                file.write(f"{self.first_number} {self.operation} {second_number} = {result} \n")
            self.display.text = str(result)
    def operation_pressed(self,instance):
        self.first_number = float(self.display.text)
        self.operation = instance.text
        self.display.text = "0"
    def button_pressed(self , instance):
        if self.display.text == "0":
            self.display.text = instance.text
        else:
            self.display.text += instance.text    
            
CalculatorApp().run()
