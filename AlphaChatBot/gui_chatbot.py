import tkinter as tk
from tkinter import scrolledtext

# --- Chatbot logic ---
def chatbot_reply(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm fine, thanks for asking!"
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "I didn’t understand that."

# --- Send message ---
def send_message(event=None):
    user_text = entry.get()
    if user_text.strip() == "":
        return

    chat_window.config(state="normal")
    chat_window.insert(tk.END, "You: " + user_text + "\n")
    chat_window.config(state="disabled")
    entry.delete(0, tk.END)

    bot_reply = chatbot_reply(user_text)

    chat_window.config(state="normal")
    chat_window.insert(tk.END, "Bot: " + bot_reply + "\n\n")
    chat_window.config(state="disabled")

    # auto-scroll to the bottom
    chat_window.yview(tk.END)

# --- GUI Window ---
root = tk.Tk()
root.title("Alpha Chatbot")
root.geometry("400x500")

chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12), state="disabled")
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=10, fill=tk.X)

# Bind ENTER key to send message
entry.bind("<Return>", send_message)

send_button = tk.Button(root, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(padx=10, pady=5)

root.mainloop()
