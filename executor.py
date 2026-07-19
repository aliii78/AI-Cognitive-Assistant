from memory import save_memory, get_user_info


def executor(decision, user_input, memory):

    if decision == "GET_PRICE":
        return "💰 قیمت"

    elif decision == "GET_NEWS":
        return "📰 خبر"

    elif decision == "SAVE_USER_INFO":

        parts = user_input.split()

        if len(parts) < 3:
            return "❌ اسم پیدا نشد."

        name = parts[2]

        if "user" not in memory:
            memory["user"] = {}

        memory["user"]["name"] = name

        save_memory(memory)

        return f"✅ خوشبختم {name}، اسمت ذخیره شد."

    elif decision == "GET_USER_INFO":

        name = get_user_info(memory, "name")

        if name:
            return f"👤 اسم شما {name} است."

        else:
            return "❌ هنوز اسم شما را نمی‌دانم."

    else:
        return "UNKNOWN"