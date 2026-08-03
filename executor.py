from memory import save_memory, get_user_info


def executor(decision, user_input, memory):

    intent = decision.get("intent")
    entities = decision.get("entities", {})
    confidence = decision.get("confidence", 0.0)

    # ---------- قیمت ----------
    if intent == "GET_PRICE":
        return "💰 قیمت"

    # ---------- خبر ----------
    elif intent == "GET_NEWS":
        return "📰 خبر"

    # ---------- ذخیره اطلاعات کاربر ----------
    elif intent == "SAVE_USER_INFO":

        name = entities.get("name")

        if not name:
            return "❌ اسم کاربر مشخص نیست."

        if "user" not in memory:
            memory["user"] = {}

        memory["user"]["name"] = name

        save_memory(memory)

        return f"✅ خوشبختم {name}، اسمت ذخیره شد."

    # ---------- گرفتن اطلاعات کاربر ----------
    elif intent == "GET_USER_INFO":

        name = get_user_info(memory, "name")

        if name:
            return f"👤 اسم شما {name} است."

        return "❌ هنوز اسم شما را نمی‌دانم."

    # ---------- ناشناخته ----------
    else:
        return "UNKNOWN"