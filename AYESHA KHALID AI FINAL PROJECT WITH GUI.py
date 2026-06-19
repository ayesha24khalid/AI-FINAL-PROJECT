import tkinter as tk
from tkinter import scrolledtext

# --- School Data ---
school_data = {
    "principal": "The principal of GBHS Rangilpur is Muhammad Khalid Mahmood.\nDesignation: Principal (BPS-18)\nQualification: MPhil Education",
    "contact": "You can reach the school office at 03007374159.",
    "address": "The school is located at: Suraj Kund Road, Rangeel Pur.",
    "timing": "The school timings are from 8:30 AM to 1:30 PM.",
    "strength": "Government Boys High School Rangilpur has a total of 850 students.",
    "staff": "The school has 20 Teaching Staff members and 5 Class-IV employees.",
    "classes_offered": "The school offers classes from Play Group (KG) all the way up to Matric (Class 10).",
    
    "subjects": {
        "kg": "KG Subjects: English, Urdu, Mathematics, and General Knowledge.",
        "play group": "Play Group/KG Subjects: English, Urdu, Mathematics, and General Knowledge.",
        "class 1": "Class 1 Subjects: English A, English B, Urdu A, Urdu B, Mathematics, Creative Writing, General Knowledge, and Islamiat.",
        "class 2": "Class 2 Subjects: English, Urdu, Mathematics, Science, General Science, and Islamiat.",
        "class 3": "Class 3 Subjects: English, Urdu, Mathematics, Science, Social Studies, and Islamiat.",
        "class 4": "Class 4 Subjects: English, Urdu, Mathematics, Science, Social Studies, Islamiat, and Communication Skills.",
        "class 5": "Class 5 Subjects: English, Urdu, Mathematics, Science, Social Studies, Islamiat, and Tarjamat-ul-Quran.",
        "class 6": "Class 6 Subjects: English, Urdu, Mathematics, Science, History, Geography, Islamiat, and Tarjamat-ul-Quran.",
        "class 7": "Class 7 Subjects: English, Urdu, Mathematics, Science, History, Geography, Islamiat, and Tarjamat-ul-Quran.",
        "class 8": "Class 8 Subjects: English, Urdu, Mathematics, Science, History, Geography, Islamiat, and Tarjamat-ul-Quran.",
        "matric biology": "Class 9-10 (Biology Group) Subjects: English, Urdu, Mathematics, Physics, Chemistry, Biology, Islamiat, and Pakistan Studies.",
        "matric computer": "Class 9-10 (Computer Group) Subjects: English, Urdu, Mathematics, Computer Science, Physics, Chemistry, Islamiat, and Pakistan Studies.",
        "matric arts": "Class 9-10 (Arts Group) Subjects: English, Urdu, Mathematics, Home Economics, Tarjamat-ul-Quran, Islamiat, and Pakistan Studies."
    }
}

# --- Chatbot Logic ---
def get_chatbot_response(user_input):
    user_input = user_input.lower()

    if "principal" in user_input or "head" in user_input or "qualification" in user_input:
        return school_data["principal"]
    elif "contact" in user_input or "phone" in user_input or "number" in user_input or "call" in user_input:
        return school_data["contact"]
    elif "address" in user_input or "location" in user_input or "where" in user_input or "road" in user_input:
        return school_data["address"]
    elif "timing" in user_input or "time" in user_input or "open" in user_input:
        return school_data["timing"]
    elif "student" in user_input or "total strength" in user_input or "how many boys" in user_input:
        return school_data["strength"]
    elif "teacher" in user_input or "staff" in user_input or "employee" in user_input:
        return school_data["staff"]
    elif "classes" in user_input or "levels" in user_input:
        return school_data["classes_offered"]
    elif "subject" in user_input or "course" in user_input or "study" in user_input or "teach" in user_input:
        if "kg" in user_input or "play" in user_input:
            return school_data["subjects"]["kg"]
        elif "1" in user_input or "one" in user_input:
            return school_data["subjects"]["class 1"]
        elif "2" in user_input or "two" in user_input:
            return school_data["subjects"]["class 2"]
        elif "3" in user_input or "three" in user_input:
            return school_data["subjects"]["class 3"]
        elif "4" in user_input or "four" in user_input:
            return school_data["subjects"]["class 4"]
        elif "5" in user_input or "five" in user_input:
            return school_data["subjects"]["class 5"]
        elif "6" in user_input or "six" in user_input:
            return school_data["subjects"]["class 6"]
        elif "7" in user_input or "seven" in user_input:
            return school_data["subjects"]["class 7"]
        elif "8" in user_input or "eight" in user_input:
            return school_data["subjects"]["class 8"]
        elif "9" in user_input or "10" in user_input or "matric" in user_input or "matriculation" in user_input:
            if "bio" in user_input:
                return school_data["subjects"]["matric biology"]
            elif "computer" in user_input or "comp" in user_input:
                return school_data["subjects"]["matric computer"]
            elif "arts" in user_input:
                return school_data["subjects"]["matric arts"]
            else:
                return "In Matric, we offer: Biology Group, Computer Group, and Arts Group. Which one would you like to know about?"
        else:
            return "Which class are you asking about? (e.g., 'Subjects for Class 5')"
    elif "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! Welcome to the GBHS Rangilpur Help Desk. How can I assist you today?"
    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return "Goodbye! Have a great day ahead."
    else:
        return "I'm sorry, I didn't quite catch that. You can ask me about the principal, contact number, address, timings, strength, or subjects!"

# --- GUI Functions ---
def send_message(event=None):
    user_text = message_input.get().strip()
    if not user_text:
        return
    
    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, "You: " + user_text + "\n", "user")
    
    bot_reply = get_chatbot_response(user_text)
    chat_window.insert(tk.END, "Bot: " + bot_reply + "\n\n", "bot")
    
    message_input.delete(0, tk.END)
    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)

# --- GUI Layout Setup ---
root = tk.Tk()
root.title("GBHS Rangilpur Chatbot")
root.geometry("450x550")
root.resizable(width=False, height=False)

BG_COLOR = "#F4F6F9"
HEADER_COLOR = "#1A365D"
TEXT_COLOR = "#333333"
BOT_MSG_COLOR = "#2B6CB0"
USER_MSG_COLOR = "#2D3748"

header_frame = tk.Frame(root, bg=HEADER_COLOR, height=60)
header_frame.pack(fill=tk.X)

header_label = tk.Label(header_frame, text="GBHS Rangilpur Help Desk", bg=HEADER_COLOR, fg="white", font=("Arial", 14, "bold"), pady=15)
header_label.pack()

chat_window = scrolledtext.ScrolledText(root, bd=0, bg=BG_COLOR, font=("Arial", 11), wrap=tk.WORD)
chat_window.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
chat_window.config(state=tk.DISABLED)

chat_window.tag_config("user", foreground=USER_MSG_COLOR, font=("Arial", 11, "bold"))
chat_window.tag_config("bot", foreground=BOT_MSG_COLOR, font=("Arial", 11))

input_frame = tk.Frame(root, bg="white", height=50)
input_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=10, pady=10)

message_input = tk.Entry(input_frame, bg="#E2E8F0", fg=TEXT_COLOR, font=("Arial", 12), borderwidth=0, highlightthickness=5)
message_input.config(highlightbackground="#E2E8F0", highlightcolor="#E2E8F0")
message_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
message_input.bind("<Return>", send_message)
message_input.focus()

send_button = tk.Button(input_frame, text="Send", font=("Arial", 11, "bold"), bg=HEADER_COLOR, fg="white", activebackground="#2B6CB0", activeforeground="white", borderwidth=0, width=8, command=send_message)
send_button.pack(side=tk.RIGHT, fill=tk.Y)

# Initial Greeting
chat_window.config(state=tk.NORMAL)
chat_window.insert(tk.END, "Bot: Hello! Welcome to the Government Boys High School Rangilpur support system. Ask me about our school location, contact details, principal qualification, timings, or class subjects!\n\n", "bot")
chat_window.config(state=tk.DISABLED)

root.mainloop()
