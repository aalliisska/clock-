import tkinter as tk
import math
from datetime import datetime
import pytz

class Clock:
    def __init__(self, root):
        self.root = root
        self.root.title("Часы")
        self.root.configure(bg='black')
        self.root.geometry("500x500")
        
        self.main_frame = tk.Frame(root, bg='black')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(self.main_frame, width=400, height=400, bg='black', highlightthickness=0)
        self.canvas.pack(padx=20, pady=20)
        
        self.next_button = tk.Button(
            self.main_frame, 
            text="→", 
            command=self.show_next_screen,
            fg='black',
            border=0,
            borderwidth=0,
            height=1,
            highlightbackground='black',
            highlightcolor='black',
            highlightthickness=0,
            width=1
        )
        self.next_button.place(x=225, y=460) 
        
        self.center_x = 200
        self.center_y = 200
        self.radius = 180
        
        self.hour_hand_length = self.radius * 0.5
        self.minute_hand_length = self.radius * 0.7
        self.second_hand_length = self.radius * 0.8
        
        self.second_screen_frame = None
        
        self.timezones = {
            'Москва': 'Europe/Moscow',
            'Лондон': 'Europe/London',
            'Париж': 'Europe/Paris',
            'Берлин': 'Europe/Berlin',
            'Нью-Йорк': 'America/New_York',
            'Лос-Анджелес': 'America/Los_Angeles',
            'Токио': 'Asia/Tokyo',
            'Пекин': 'Asia/Shanghai',
            'Дели': 'Asia/Kolkata',
            'Сидней': 'Australia/Sydney'
        }
        
        self.update_clock()
    
    def draw_hand(self, angle, length, width, color, tag=None):
        angle_rad = math.radians(angle - 90)

        x = self.center_x + length * math.cos(angle_rad)
        y = self.center_y + length * math.sin(angle_rad)

        return self.canvas.create_line(
            self.center_x, self.center_y, x, y,
            width=width, fill=color, capstyle=tk.ROUND, tags=tag
        )
    
    def update_clock(self):
        now = datetime.now()
        hours = now.hour % 12
        minutes = now.minute
        seconds = now.second
        
        hour_angle = (hours * 30) + (minutes * 0.5)
        minute_angle = minutes * 6
        second_angle = seconds * 6
        
        self.canvas.delete("hand")
        
        self.draw_hand(hour_angle, self.hour_hand_length, 7, '#98FB98', "hand") 
        self.draw_hand(minute_angle, self.minute_hand_length, 5, '#D8BFD8', "hand")  
        self.draw_hand(second_angle, self.second_hand_length, 3, '#FFB6C1', "hand") 
        
        self.root.after(1000, self.update_clock)
    
    def show_next_screen(self):
        self.main_frame.pack_forget()
        
        if self.second_screen_frame is None:
            self.create_second_screen()
        
        self.second_screen_frame.pack(fill=tk.BOTH, expand=True)
        self.update_digital_clock()
    
    def get_world_time(self, timezone_name):
        tz = pytz.timezone(timezone_name)
        now = datetime.now(tz)
        return now.strftime("%H:%M:%S")

    
    def create_second_screen(self):
        self.second_screen_frame = tk.Frame(self.root, bg='black')
        
        self.time_label = tk.Label(
            self.second_screen_frame,
            font=("Times 24 italic"),
            fg='#D8BFD8',
            bg='black',
            text="Местное время:"
        )
        self.time_label.pack(pady=10)
        
        self.local_time_label = tk.Label(
            self.second_screen_frame,
            font=("Times 20 italic"),
            fg='#98FB98',
            bg='black'
        )
        self.local_time_label.pack(pady=5)
        
        self.date_label = tk.Label(
            self.second_screen_frame,
            font=("Times 20 italic"),
            fg='#FFB6C1',
            bg='black'
        )
        self.date_label.pack(pady=5)
        
        world_time_label = tk.Label(
            self.second_screen_frame,
            font=("Times 24 italic"),
            fg='#D8BFD8',
            bg='black',
            text="Время в столицах мира:"
        )
        world_time_label.pack(pady=10)
        
        self.world_time_frame = tk.Frame(self.second_screen_frame, bg='black')
        self.world_time_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.timezone_labels = {}
        
        left_frame = tk.Frame(self.world_time_frame, bg='black')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        right_frame = tk.Frame(self.world_time_frame, bg='black')
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        timezones_list = list(self.timezones.items())
        mid = len(timezones_list) // 2
        
        for i, (city, timezone) in enumerate(timezones_list):
            if i < mid:
                parent = left_frame
            else:
                parent = right_frame
                
            city_frame = tk.Frame(parent, bg='black')
            city_frame.pack(fill=tk.X, pady=3)
            
            city_label = tk.Label(
                city_frame,
                font=("Times 12 italic"),
                fg='#FFB6C1',
                bg='black',
                text=f"{city}:",
                width=15,
                anchor='w'
            )
            city_label.pack(side=tk.LEFT)
            
            time_label = tk.Label(
                city_frame,
                font=("Times 12 bold"),
                fg='#98FB98',
                bg='black',
                width=10,
                anchor='w'
            )
            time_label.pack(side=tk.RIGHT)
            
            self.timezone_labels[city] = time_label
        
        back_button = tk.Button(
            self.second_screen_frame,
            text="←",
            command=self.show_first_screen,
            fg='black',
            border=0,
            borderwidth=0,
            height=1,
            highlightbackground='black',
            highlightcolor='black',
            highlightthickness=0,
            width=1
        )
        back_button.place(x=225, y=460)
    
    def update_digital_clock(self):
        now = datetime.now()

        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%d.%m.%Y")

        self.local_time_label.config(text=time_str)
        self.date_label.config(text=date_str)
        
        for city, timezone in self.timezones.items():
            world_time = self.get_world_time(timezone)
            self.timezone_labels[city].config(text=world_time)
        
        self.root.after(1000, self.update_digital_clock)
    
    def show_first_screen(self):
        self.second_screen_frame.pack_forget()
        self.main_frame.pack(fill=tk.BOTH, expand=True)

def main():
    root = tk.Tk()
    clock = Clock(root)
    root.mainloop()

if __name__ == "__main__":
    main()