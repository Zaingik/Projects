import sys
import requests
from PyQt5.QtWidgets import (QWidget , QApplication , QLabel , QLineEdit ,
                             QPushButton, QVBoxLayout)  
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name :" , self)
        self.city_input = QLineEdit(self)
        self.button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout() 
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        # Button not applied
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.button.setObjectName("button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
                           QLabel , QPushButton { 
                           font-family : calibri; }
                           QLabel#city_label { 
                           font-size : 40px;
                           font-style : italic; }
                           QLineEdit#city_input { 
                           font-size : 40px; }
                           QPushButton#button {
                           font-size : 30px;
                           font-weight : bold; }
                           QLabel#temperature_label {
                           font-size : 60px; }
                           QLabel#emoji_label {
                           font-size : 100px;
                           font-family : Segoe UI emoji; }
                           QLabel#description_label {
                           font-size : 50px; }""")
        
        self.button.clicked.connect(self.get_weather)
        
    def get_weather(self):
        api_key = "53989e574fdf6857ed93b5b0a4e220bd"
        city_name = self.city_input.text()
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status() # raise an exception normally try block does not do that
            data = response.json() # Dict 
            print(data) 

            if data["cod"] == 200:
                self.display_weather(data)
        
        except requests.exceptions.HTTPError as http_error: 
            match response.status_code:
                case 400:
                    self.display_error_message(f"Bad request \nResponse code = {response.status_code}")
                case 401:
                    self.display_error_message(f"Authentication failed \nResponse code = {response.status_code}")
                case 403:
                    self.display_error_message(f"Forbidden \nResponse code = {response.status_code}")
                case 404:
                    self.display_error_message(f"City not found \nResponse code = {response.status_code}")
                case 500:
                    self.display_error_message(f"Internal Server Error \nResponse code = {response.status_code}")
                case 502:
                    self.display_error_message(f"Bad Gateway \nResponse code = {response.status_code}")
                case 503:
                    self.display_error_message(f"Service Unavailable \nResponse code = {response.status_code}")
                case 504:
                    self.display_error_message(f"Gateway Timeout \nResponse code = {response.status_code}")
                case _:
                    self.display_error_message(f"HTTP error occurred: {http_error}")
                

        except requests.exceptions.ConnectionError:
            self.display_error_message("Could not connect to the server.")

        except requests.exceptions.Timeout:
            self.display_error_message("The request timed out.")
        
        except requests.exceptions.TooManyRedirects:
            self.display_error_message("Too many redirects.")
        
        except requests.exceptions.RequestException as req_error: # Handle exceptions like url
            self.display_error_message(f"Request error occurred: {req_error}")
    
    def display_error_message(self , message):
            self.temperature_label.setStyleSheet("font-size: 30px;")
            self.temperature_label.setText(message) # Display message on window

    def display_weather(self , data):
            self.temperature_label.setStyleSheet("font-size: 75px;")
            temperature_k = data['main']['temp']
            temperature_c = temperature_k -273.15
            temperature_f = (temperature_c * 9/5) + 32 
            
            weather_id = int(data['weather'][0]['id']) # As we are in list format
            self.emoji_label.setText(self.emojis(weather_id))
            self.temperature_label.setText(f"{temperature_f : .0f}°F")
            description = data['weather'][0]['description'] # As we are in list format
            self.description_label.setText(description)
            
    @staticmethod
    def emojis(weather_id):
        if 200 <= weather_id < 300:  # Thunderstorm group
            return "⛈️"
        elif 300 <= weather_id < 400:  # Drizzle group
            return "🌦️"
        elif 500 <= weather_id < 600:  # Rain group
            return "🌧️"
        elif 600 <= weather_id < 700:  # Snow group
            return "❄️"
        elif 700 <= weather_id < 800:  # Atmosphere (mist, smoke, etc.)
            return "🌫️"
        elif weather_id == 800:  # Clear sky
            return "☀️"
        elif 801 <= weather_id <= 804:  # Clouds
            return "☁️"
        elif 900 <= weather_id < 910:  # Extreme weather (tornado, hurricane, etc.)
            return "🌪️"
        else:  # Default case
            return "❓"  # Unknown weather condition

        
        


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = WeatherApp()
    ex.show()
    sys.exit(app.exec_())


























