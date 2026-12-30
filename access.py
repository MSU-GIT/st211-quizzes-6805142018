def check_access(user_role, is_active):
    if user_role == "admin" and is_active:
        return "granted"
    return "denied"
