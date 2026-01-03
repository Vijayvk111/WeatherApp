import tkinter as tk
from tkinter import messagebox, font
import requests
from datetime import datetime
import sys

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vj Weather App")
        self.root.geometry("650x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Your verified API key
        self.api_key = "057c67650cecf6d30c83b8209b45f46d"
        
        # Verify internet connection on startup
        self.check_connection()
        
        self.create_widgets()
        
        # Auto-load London weather on startup
        self.root.after(500, lambda: self.search_city("London"))
    
    def check_connection(self):
        """Check internet connectivity"""
        try:
            requests.get("https://www.google.com", timeout=3)
        except requests.ConnectionError:
            messagebox.showerror("No Internet", 
                               "No internet connection detected!\n"
                               "Please connect to the internet and restart the app.")
            sys.exit()
    
    def create_widgets(self):
        # ============= HEADER =============
        header_frame = tk.Frame(self.root, bg="#f0f0f0")
        header_frame.pack(pady=15)
        
        title_label = tk.Label(header_frame, text="🌤️Weather Forecast", 
                              font=("Arial", 26, "bold"), bg="#f0f0f0",
                              fg="#EE9A00")
        title_label.pack()
        
        # ============= SEARCH SECTION =============
        search_frame = tk.Frame(self.root, bg="#f0f0f0")
        search_frame.pack(pady=10)
        
        self.city_entry = tk.Entry(search_frame, font=("Arial", 16), 
                                   width=28, relief=tk.FLAT, bg="#404040", 
                                   fg="white", insertbackground="white",
                                   bd=0)
        self.city_entry.pack(side=tk.LEFT, padx=5, ipady=10)
        self.city_entry.insert(0, "London")
        self.city_entry.bind('<Return>', lambda e: self.get_weather())
        self.city_entry.focus()
        
        self.search_btn = tk.Button(search_frame, text="🔍", 
                                     font=("Arial", 16), 
                                     bg="#404040", fg="white", 
                                     relief=tk.FLAT,
                                     cursor="hand2", 
                                     command=self.get_weather,
                                     padx=15, pady=5, bd=0,
                                     activebackground="#555",
                                     activeforeground="white")
        self.search_btn.pack(side=tk.LEFT)
        
        # ============= QUICK CITIES =============
        quick_frame = tk.Frame(self.root, bg="#f0f0f0")
        quick_frame.pack(pady=8)
        
        tk.Label(quick_frame, text="Quick Search:", 
                font=("Arial", 9), bg="#f0f0f0", fg="#666").pack()
        
        cities_frame = tk.Frame(quick_frame, bg="#f0f0f0")
        cities_frame.pack(pady=3)
        
        cities = ["New York", "Tokyo", "Paris", "Dubai", "Sydney", 
                 "Mumbai", "Singapore", "Chennai", "Moscow"]
        
        for city in cities:
            btn = tk.Button(cities_frame, text=city, 
                          font=("Arial", 8), bg="#667eea", fg="white",
                          relief=tk.FLAT, cursor="hand2", bd=0,
                          padx=8, pady=3,
                          command=lambda c=city: self.search_city(c))
            btn.pack(side=tk.LEFT, padx=3)
        
        # ============= CURRENT WEATHER =============
        self.weather_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.weather_frame.pack(pady=15)
        
        current_label = tk.Label(self.weather_frame, text="CURRENT WEATHER",
                                font=("Arial", 11, "bold"), bg="#f0f0f0",
                                fg="#333")
        current_label.grid(row=0, column=0, columnspan=2, sticky="w", padx=20)
        
        self.time_label = tk.Label(self.weather_frame, text="",
                                   font=("Arial", 15), bg="#f0f0f0",
                                   fg="#666")
        self.time_label.grid(row=1, column=0, sticky="w", padx=20, pady=5)
        
        # Update time continuously
        self.update_time()
        
        # ============= WEATHER DISPLAY =============
        display_frame = tk.Frame(self.weather_frame, bg="#f0f0f0")
        display_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        self.weather_icon = tk.Label(display_frame, text="🌤️",
                                     font=("Arial", 85), bg="#f0f0f0")
        self.weather_icon.pack(side=tk.LEFT, padx=15)
        
        temp_frame = tk.Frame(display_frame, bg="#f0f0f0")
        temp_frame.pack(side=tk.LEFT, padx=20)
        
        self.temp_label = tk.Label(temp_frame, text="--°",
                                   font=("Arial", 65, "bold"), 
                                   fg="#ff6b6b", bg="#f0f0f0")
        self.temp_label.pack()
        
        self.description_label = tk.Label(temp_frame, text="Search for a city",
                                         font=("Arial", 13), bg="#f0f0f0",
                                         fg="#666")
        self.description_label.pack()
        
        self.city_label = tk.Label(temp_frame, text="",
                                   font=("Arial", 11, "bold"), bg="#f0f0f0",
                                   fg="#333")
        self.city_label.pack()
        
        # ============= DETAILS PANEL =============
        self.details_frame = tk.Frame(self.root, bg="#4ecdc4", relief=tk.FLAT)
        self.details_frame.pack(pady=15, padx=25, fill=tk.X)
        
        details_inner = tk.Frame(self.details_frame, bg="#4ecdc4")
        details_inner.pack(pady=18)
        
        # Wind
        wind_frame = tk.Frame(details_inner, bg="#4ecdc4")
        wind_frame.grid(row=0, column=0, padx=25)
        
        tk.Label(wind_frame, text="WIND", font=("Arial", 9, "bold"),
                bg="#4ecdc4", fg="white").pack()
        self.wind_label = tk.Label(wind_frame, text="--",
                                   font=("Arial", 20, "bold"),
                                   bg="#4ecdc4", fg="white")
        self.wind_label.pack()
        tk.Label(wind_frame, text="m/s", font=("Arial", 8),
                bg="#4ecdc4", fg="white").pack()
        
        # Humidity
        humidity_frame = tk.Frame(details_inner, bg="#4ecdc4")
        humidity_frame.grid(row=0, column=1, padx=25)
        
        tk.Label(humidity_frame, text="HUMIDITY", font=("Arial", 9, "bold"),
                bg="#4ecdc4", fg="white").pack()
        self.humidity_label = tk.Label(humidity_frame, text="--",
                                       font=("Arial", 20, "bold"),
                                       bg="#4ecdc4", fg="white")
        self.humidity_label.pack()
        tk.Label(humidity_frame, text="%", font=("Arial", 8),
                bg="#4ecdc4", fg="white").pack()
        
        # Description
        desc_frame = tk.Frame(details_inner, bg="#4ecdc4")
        desc_frame.grid(row=0, column=2, padx=25)
        
        tk.Label(desc_frame, text="CONDITION", font=("Arial", 9, "bold"),
                bg="#4ecdc4", fg="white").pack()
        self.desc_label = tk.Label(desc_frame, text="--",
                                   font=("Arial", 11, "bold"),
                                   bg="#4ecdc4", fg="white",
                                   wraplength=100)
        self.desc_label.pack()
        
        # Pressure
        pressure_frame = tk.Frame(details_inner, bg="#4ecdc4")
        pressure_frame.grid(row=0, column=3, padx=25)
        
        tk.Label(pressure_frame, text="PRESSURE", font=("Arial", 9, "bold"),
                bg="#4ecdc4", fg="white").pack()
        self.pressure_label = tk.Label(pressure_frame, text="--",
                                       font=("Arial", 20, "bold"),
                                       bg="#4ecdc4", fg="white")
        self.pressure_label.pack()
        tk.Label(pressure_frame, text="hPa", font=("Arial", 8),
                bg="#4ecdc4", fg="white").pack()
        
        # ============= STATUS BAR =============
        self.status_label = tk.Label(self.root, text="Ready", 
                                     font=("Arial", 8), bg="#e0e0e0",
                                     fg="#666", anchor="w", padx=10)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def update_time(self):
        """Update the current time display every second"""
        current_time = datetime.now().strftime("%I:%M %p")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)
    
    def get_weather_icon(self, weather_main):
        """Return emoji icon based on weather condition"""
        icons = {
            'Clear': '☀️',
            'Clouds': '☁️',
            'Rain': '🌧️',
            'Drizzle': '🌦️',
            'Thunderstorm': '⛈️',
            'Snow': '❄️',
            'Mist': '🌫️',
            'Fog': '🌫️',
            'Haze': '🌫️',
            'Smoke': '💨',
            'Dust': '🌪️',
            'Sand': '🌪️',
            'Ash': '🌋',
            'Squall': '💨',
            'Tornado': '🌪️'
        }
        return icons.get(weather_main, '🌤️')
    
    def search_city(self, city_name):
        """Quick search helper"""
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, city_name)
        self.get_weather()
    
    def get_weather(self):
        """Fetch weather data from OpenWeatherMap API"""
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Input Required", 
                                 "Please enter a city name!")
            return
        
        # Disable button during fetch
        self.search_btn.config(state=tk.DISABLED, text="⏳")
        self.status_label.config(text=f"Fetching weather for {city}...", fg="#1976d2")
        self.root.update()
        
        try:
            # Build API URL
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            # Make API request
            response = requests.get(url, params=params, timeout=10)
            
            # Check response status
            if response.status_code == 200:
                data = response.json()
                self.display_weather(data)
                self.status_label.config(
                    text=f"✓ Successfully loaded weather for {data['name']}, {data['sys']['country']}", 
                    fg="#2e7d32"
                )
            elif response.status_code == 404:
                messagebox.showerror("City Not Found", 
                                   f'City "{city}" not found!\n\n'
                                   'Please check the spelling and try again.')
                self.status_label.config(text="✗ City not found", fg="#d32f2f")
            elif response.status_code == 401:
                messagebox.showerror("API Error", 
                                   "API authentication failed!\n\n"
                                   "Please check your API key.")
                self.status_label.config(text="✗ API authentication failed", fg="#d32f2f")
            else:
                error_data = response.json()
                error_msg = error_data.get('message', 'Unknown error')
                messagebox.showerror("Error", 
                                   f"Error {response.status_code}:\n{error_msg}")
                self.status_label.config(text=f"✗ Error: {error_msg}", fg="#d32f2f")
                
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Connection Error", 
                               "No internet connection!\n\n"
                               "Please check your network and try again.")
            self.status_label.config(text="✗ No internet connection", fg="#d32f2f")
        except requests.exceptions.Timeout:
            messagebox.showerror("Timeout Error", 
                               "Request timed out!\n\n"
                               "Please try again.")
            self.status_label.config(text="✗ Request timed out", fg="#d32f2f")
        except Exception as e:
            messagebox.showerror("Unexpected Error", 
                               f"An error occurred:\n{str(e)}")
            self.status_label.config(text=f"✗ Error: {str(e)}", fg="#d32f2f")
        finally:
            # Re-enable button
            self.search_btn.config(state=tk.NORMAL, text="🔍")
    
    def display_weather(self, data):
        """Display weather data on the UI"""
        try:
            # Temperature
            temp = round(data['main']['temp'])
            feels_like = round(data['main']['feels_like'])
            self.temp_label.config(text=f"{temp}°")
            
            # Weather description
            weather_main = data['weather'][0]['main']
            weather_desc = data['weather'][0]['description'].title()
            
            self.description_label.config(
                text=f"{weather_desc} | Feels like {feels_like}°"
            )
            
            # City and country
            city_name = data['name']
            country = data['sys']['country']
            self.city_label.config(text=f"{city_name}, {country}")
            
            # Weather icon
            icon = self.get_weather_icon(weather_main)
            self.weather_icon.config(text=icon)
            
            # Wind speed
            wind_speed = round(data['wind']['speed'], 2)
            self.wind_label.config(text=f"{wind_speed}")
            
            # Humidity
            humidity = data['main']['humidity']
            self.humidity_label.config(text=f"{humidity}")
            
            # Description
            self.desc_label.config(text=weather_desc)
            
            # Pressure
            pressure = data['main']['pressure']
            self.pressure_label.config(text=f"{pressure}")
            
        except KeyError as e:
            messagebox.showerror("Data Error", 
                               f"Incomplete weather data received.\n"
                               f"Missing: {e}")
        except Exception as e:
            messagebox.showerror("Display Error", 
                               f"Error displaying weather:\n{str(e)}")

def main():
    """Main application entry point"""
    root = tk.Tk()
    app = WeatherApp(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()