def planner(user_input, memory):

    history = memory.get("history", [])

    scores = {
        "GET_PRICE": 0,
        "GET_NEWS": 0,
        "SAVE_USER_INFO": 0,
        "GET_USER_INFO": 0,
        "UNKNOWN": 0
    }

    # قیمت
    if "قیمت" in user_input:
        scores["GET_PRICE"] += 10

    # خبر
    if "خبر" in user_input:
        scores["GET_NEWS"] += 10

    # ادامه مکالمه
    if "دیروزش" in user_input:
        if history:
            if "قیمت" in history[-1]:
                scores["GET_PRICE"] += 8

    # ---------- سوال ----------
    if "چیه" in user_input or "چیست" in user_input:

        if "اسم" in user_input:
            scores["GET_USER_INFO"] += 20

    # ---------- ذخیره ----------
    elif "اسم من" in user_input:
        scores["SAVE_USER_INFO"] += 10

    if max(scores.values()) == 0:
        return "UNKNOWN"

    print("Scores:", scores)

    return max(scores, key=scores.get)