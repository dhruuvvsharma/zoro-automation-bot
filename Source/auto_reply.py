import pyautogui
import pyperclip
import time

from client import client
def run_bot():
    # Safety feature
    pyautogui.FAILSAFE = True

    # Give yourself time to switch to the target window
    time.sleep(2)

    # Click the icon # EDGE BROWSER
    pyautogui.click(1266, 1170)
    time.sleep(1) # waits for 1 sec to insure the click is registered


    # Select the text by dragging
    pyautogui.moveTo(1243, 240)
    pyautogui.click(1243, 240)
    time.sleep(0.3)
    pyautogui.dragTo(1243, 1041, duration=2, button='left')

    time.sleep(1)

    # Copy selected text
    pyautogui.hotkey('ctrl', 'c')

    time.sleep(1)

    # Store clipboard content in a variable
    text = pyperclip.paste()

    if not text:
        print("Nothing copied!")
    else:
        print("Copied successfully \n")

    print(text)
        

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are Dhruv.
                You are funny, witty and concise.
                Analyze the chat history and generate,never use emoji but use humor,short replies in 10 words in hinglish,based on the latest messages.
                """
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )


    reply = response.choices[0].message.content


    # Copy AI reply to clipboard
    pyperclip.copy(reply)

    time.sleep(0.5)

    # Click message input box
    pyautogui.click(1123, 1085)

    time.sleep(0.2)

    # Paste
    pyautogui.hotkey('ctrl', 'v')

    time.sleep(0.2)

    # Send message
    pyautogui.press('enter')