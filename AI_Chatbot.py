import tkinter as tk

# Function to handle chatbot response
def get_response(event=None):  # event=None allows both button click and Enter key
    user_input = entry.get().lower().strip()
    chat_box.insert(tk.END, f"You: {user_input}\n")

    if user_input == "hello":
        reply = "Hi!"
    elif user_input == "how are you":
        reply = "I'm fine, thanks!"
    elif user_input == "what is your name":
        reply = "I'm a simple chatbot 🤖"
    elif user_input == "who made you":
        reply = "I was created by you!"
    elif user_input == "what can you do":
        reply = "I can chat with you using simple rules!"
    elif user_input == "tell me a joke":
        reply = "Why don’t scientists trust atoms? Because they make up everything! 😆"
    elif user_input == "good morning":
        reply = "Good morning! Hope you have a great day 🌞"
    elif user_input == "good night":
        reply = "Good night! Sweet dreams 🌙"
    elif user_input == "thank you":
        reply = "You're welcome!"
    elif user_input=="What are you doing ":   
        reply = "Taking to you" 
    elif user_input == "bye":
        reply = "Goodbye! See you soon 👋"    
    else:
        reply = "Sorry, I don't understand that."

    chat_box.insert(tk.END, f"🤖 Chatbot: {reply}\n\n")
    chat_box.see(tk.END)   # auto-scroll to latest message
    entry.delete(0, tk.END)

    if user_input == "bye":
        root.after(1000, root.destroy)  # close window after goodbye

# GUI setup
root = tk.Tk()
root.title("Basic Chatbot")
root.geometry("400x400")

# Frame for chat and scrollbar
frame = tk.Frame(root)
frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Scrollbar
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Chat display box with scrollbar
chat_box = tk.Text(frame, bg="white", fg="black", wrap=tk.WORD, yscrollcommand=scrollbar.set)
chat_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=chat_box.yview)

# Entry field (single line input)
entry = tk.Entry(root, width=40)
entry.pack(padx=10, pady=5, side=tk.LEFT, fill=tk.X, expand=True)
entry.bind("<Return>", get_response)  # Bind Enter key to send message
entry.focus()  # Auto-focus input field when app starts

# Send button
send_button = tk.Button(root, text="Send", command=get_response)
send_button.pack(padx=5, pady=5, side=tk.RIGHT)

# Start chatbot
chat_box.insert(tk.END, "🤖 Chatbot: Hello! Type 'bye' to exit.\n\n")
chat_box.see(tk.END)

root.mainloop()
