from planner import planner
from executor import executor
from memory import load_memory, save_memory
# ---- Main Program ----

memory = load_memory()

print("🎯 Goal:", memory.get("goal"))
print("🧠 Skills:", memory.get("skills"))

while True:

    user_input = input("\nدرخواستت را بنویس: ")

    if user_input == "خروج":
        print("👋 خداحافظ!")
        break

    decision = planner(user_input, memory)
    print("Planner Decision:", decision)

    result = executor(decision, user_input, memory)
    print("Executor Result:", result)

    memory["history"].append(user_input)
    save_memory(memory)

    print("آخرین درخواست ذخیره شد.")