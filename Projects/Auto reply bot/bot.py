import pyautogui
import time
import pyperclip
from openai import OpenAI  # Ensure the correct openai library is imported

client = OpenAI(
    api_key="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",
)

def is_last_message_from_sender(chat_history, sender_name="Beta Zakwan"):
    # Split the chat log into individual messages
    messages = chat_history.strip().split("/2024]")[-1]
    if sender_name in messages:
        return True
    return False


# Step 1: Click on the Chrome icon at coordinates (561, 346)
pyautogui.click(561, 346)
time.sleep(1)  # Wait for 1 second to ensure the click is registered

while True:
    # Step 2: Drag the mouse from (863, 286) to (1715, 953) to select the text
    pyautogui.moveTo(863, 286)
    time.sleep(1)  # Delay before the next selection
    pyautogui.dragTo(1715, 953, duration=1.0, button='left')  # Drag for 1 second

    # Step 3: Copy the selected text to the clipboard
    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click(993, 501)
    time.sleep(1)  # Wait for 1 second to ensure the copy command is completed

    # Step 4: Retrieve the text from the clipboard and store it in a variable
    chat_history = pyperclip.paste()

    # Print the copied text to verify
    print(chat_history)

    if is_last_message_from_sender(chat_history):
        print("Last message is from Beta Zakwan. Preparing response...")
        
        # Step 5: Generate response using OpenAI API
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a person named Beta Zain and you can talk in Urdu and English. You are a coder. You analyze chat history and respond like Beta Zain. Make the response just like message only and should be like human in their respective language."},
                {"role": "user", "content": chat_history}  # Content to work on
            ]
        )

        response = completion.choices[0].message.content  # Access response correctly

        # Step 6: Copy the response to the clipboard to paste it in the chatbox
        pyperclip.copy(response)  # Copy response to clipboard
        time.sleep(1)  # Optional: small delay to ensure copy is registered

        # Step 7: Click on the chatbox to ensure it's active (adjust the coordinates as needed)
        pyautogui.click(1258, 1030)  # Adjust these coordinates to the position of your chatbox

        # Step 8: Paste the text from the clipboard into the chatbox and send
        pyautogui.hotkey('ctrl', 'v')  # Simulate pasting the text
        pyautogui.press('enter')  # Send the message
        print("Response sent.")
    else:
        print("Last message is not from Tara U 91. No response sent.")
    
    # Optional: break the loop after copying once
    break  # Remove or comment out this line if you want to continue indefinitely
