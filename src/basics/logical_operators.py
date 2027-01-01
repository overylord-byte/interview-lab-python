def can_access(age, has_subscription, is_admin, is_banned):
    if not is_banned and (is_admin or (age >= 18 and has_subscription)):
        return True
    else:
        return False

print(can_access(18, True, False, False))