def planner(user_input, memory):

    history = memory.get("history", [])

    scores = {
        "GET_PRICE": 0,
        "GET_NEWS": 0,
        "SAVE_USER_INFO": 0,
        "GET_USER_INFO": 0,
        "UNKNOWN": 0
    }

    # ---------- قیمت ----------
    if "قیمت" in user_input:
        scores["GET_PRICE"] += 10

    # ---------- خبر ----------
    if "خبر" in user_input:
        scores["GET_NEWS"] += 10

    # ---------- ادامه مکالمه ----------
    if "دیروزش" in user_input:
        if history:
            if "قیمت" in history[-1]:
                scores["GET_PRICE"] += 8

    # ---------- گرفتن اطلاعات کاربر ----------
    if "چیه" in user_input or "چیست" in user_input:

        if "اسم" in user_input:
            return create_decision(
                "GET_USER_INFO",
                {},
                1.0
            )

    # ---------- ذخیره اطلاعات کاربر ----------
    elif "اسم من" in user_input:

        parts = user_input.split()

        if len(parts) >= 4:

            name = parts[2]

            return create_decision(
                "SAVE_USER_INFO",
                {"name": name},
                1.0
            )

        return create_decision(
            "SAVE_USER_INFO",
            {},
            0.5
        )

    # ---------- اگر هیچ چیز match نشد ----------
    if max(scores.values()) == 0:
        return create_decision(
            "UNKNOWN",
            {},
            0.0
        )

    # ---------- انتخاب بهترین تصمیم ----------
    decision = max(scores, key=scores.get)

    print("Scores:", scores)

    return create_decision(
        decision,
        {},
        1.0
    )


def create_decision(intent, entities=None, confidence=0.0):

    if entities is None:
        entities = {}

    return {
        "intent": intent,
        "entities": entities,
        "confidence": confidence
    }