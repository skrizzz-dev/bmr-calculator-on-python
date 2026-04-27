from tkinter import *
import customtkinter

# Тема
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

# Насторйка окна
root = customtkinter.CTk()
root.title("Калькулятор BMR") 
root.geometry("900x400+600+250")
root.resizable(False, False)

# Вес
label = customtkinter.CTkLabel(root, text="Введите ваш вес (кг)")
label.pack(anchor="nw", padx=20, pady=20)

weight_entry = customtkinter.CTkEntry(root)
weight_entry.pack(anchor="nw", padx=20, pady=5)

# Рост
label = customtkinter.CTkLabel(root, text="Введите ваш рост (см)")
label.pack(anchor="nw", padx=20, pady=20)

height_entry = customtkinter.CTkEntry(root)
height_entry.pack(anchor="nw", padx=20, pady=5)

# Возраст
label = customtkinter.CTkLabel(root, text="Введите возраст")
label.pack(anchor="nw", padx=20, pady=20)

age_entry = customtkinter.CTkEntry(root)
age_entry.pack(anchor="nw", padx=20, pady=5)

# Пол
chose_var = StringVar(value="Не выбран")

def select_male():
    chose_var.set("Мужчина")

def select_female():
    chose_var.set("Женщина")
    
label_title = customtkinter.CTkLabel(root, text="Ваш пол:")
label_title.place(x=220, y=20)

label_status = customtkinter.CTkLabel(root, textvariable=chose_var, font=("Arial", 12, "bold"))
label_status.place(x=280, y=20)

sex_frame = customtkinter.CTkFrame(root)
sex_frame.place(x=200, y=72)

sex_btn_male = customtkinter.CTkButton(sex_frame, text="Мужчина", command=select_male)
sex_btn_female = customtkinter.CTkButton(sex_frame, text="Женщина", command=select_female)
sex_btn_male.pack(side=LEFT, padx=5)
sex_btn_female.pack(side=LEFT, padx=5)

# Активность
TDEE_var = StringVar(value="Не выбран")

def select_low():
    TDEE_var.set("Сидячий образ жизни")

def select_low_middle():
    TDEE_var.set("Легкая активность")
    
def select_middle():
    TDEE_var.set("Умеренная активность")
    
def select_middle_high():
    TDEE_var.set("Высокая активность")
    
def select_high():
    TDEE_var.set("Экстремальная активность")

label_title = customtkinter.CTkLabel(root, text="Ваша активность?")
label_title.place(x=220, y=135)

label_status_TDEE = customtkinter.CTkLabel(root, textvariable=TDEE_var, font=("Arial", 12, "bold"))
label_status_TDEE.place(x=350, y=135)

low_btn = customtkinter.CTkButton(root, text="Сидячий образ жизни", command=select_low, width=180)
low_middle_btn = customtkinter.CTkButton(root, text="Легкая активность", command=select_low_middle, width=180)
middle_btn = customtkinter.CTkButton(root, text="Умеренная активность", command=select_middle, width=180)
middle_high_btn = customtkinter.CTkButton(root, text="Высокая активность", command=select_middle_high, width=180)
high_btn = customtkinter.CTkButton(root, text="Экстремальная активность", command=select_high, width=180)
low_btn.place(x=220, y=170)
low_middle_btn.place(x=220, y=215)
middle_btn.place(x=220, y=260)
middle_high_btn.place(x=220, y=305)
high_btn.place(x=220, y=350)

# Расчет
result_var = StringVar(value="Ваш бмр...")
TDEE_variable = StringVar(value="Ваш TDEE...")
deficit_var = StringVar(value="Ваш дефицит калорий должно составлять...")

label_result = customtkinter.CTkLabel(root, textvariable=result_var, font=("Arial", 12, "bold"))
label_result.place(x=600, y=140) 
label_tdee = customtkinter.CTkLabel(root, textvariable=TDEE_variable, font=("Arial", 12, "bold"))
label_tdee.place(x=600, y=190)
label_deficit = customtkinter.CTkLabel(root, textvariable=deficit_var, font=("Arial", 12, "bold"))
label_deficit.place(x=600, y=240) 


def calculate():
    try:
        user_weight = float(weight_entry.get())
        user_height = float(height_entry.get())
        user_age = int(age_entry.get())
        user_sex = chose_var.get()
        user_activity = TDEE_var.get()
    
        if user_sex == "Не выбран":
            print("Пожалуйста, выберите пол")
            return
        
        if user_sex == "Мужчина":
            bmr = (10 * user_weight) + (6.25 * user_height) - (5 * user_age) + 5
        else:
            bmr = (10 * user_weight) + (6.25 * user_height) - (5 * user_age) - 161   
        
        if user_activity == "Сидячий образ жизни":
            activity_factor = 1.2
        elif user_activity == "Легкая активность":
            activity_factor = 1.375
        elif user_activity == "Умеренная активность":
            activity_factor = 1.55
        elif user_activity == "Высокая активность":
            activity_factor = 1.725
        elif user_activity == "Экстремальная активность":
            activity_factor = 1.9
        
        
        tdee = bmr * activity_factor
        deficit = tdee - 500
        
        result_var.set(f"Ваш бмр составляет - {bmr:.0f}")
        TDEE_variable.set(f"Ваш TDEE составляет - {tdee:.0f}")
        deficit_var.set(f"Ваш дефицит должен составлять - {deficit:.0f}")
    
    except ValueError:
        result_var.set(f"Ошибка! проверяйте корекктность данных")
        TDEE_var.set("...")
        deficit_var.set("...")


# Функция для очищения данных
def reset():
    weight_entry.delete(0, "end")
    height_entry.delete(0, "end")
    age_entry.delete(0, "end")
    
    chose_var.set("Не выбран")
    TDEE_var.set("Не выбран")
    
    result_var.set("Ваш бмр...")
    TDEE_variable.set("Ваш TDEE...")
    deficit_var.set("Ваш дефицит калорий должно составлять...")
    
# Кнопка расчета
btn_calculate = customtkinter.CTkButton(root, text="Рассчитать", command=calculate, width=150, height=50, font=("Arial", 16, "bold"))
btn_calculate.place(x=650, y=50)

# Кнопка сброса
btn_reset = customtkinter.CTkButton(root, text="Сброс", command=reset, width=150, height=40, font=("Arial", 16, "bold"))
btn_reset.place(x=650, y=325)

# Запуск
root.mainloop()