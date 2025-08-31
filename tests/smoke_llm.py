import config
config.validate()

from services.llm import ask_llm

print("שולח שאלה...")
reply = ask_llm("שלום! איך קובעים תור?")
print("תשובה מהבוט:", reply)
