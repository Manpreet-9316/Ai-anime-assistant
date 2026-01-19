import subprocess

def suggest_action(action: dict):
    if action.get("type") == "pc":
        print(f"⚠️ Suggested PC action: {action['command']}")
        print("Type CONFIRM to execute or ignore.")
        confirmation = input("Your choice: ")
        if confirmation.strip().upper() == "CONFIRM":
            try:
                subprocess.run(action["command"], shell=True, check=True)
                print("✅ Action executed successfully.")
            except subprocess.CalledProcessError as e:
                print(f"❌ Error executing command: {e}")
