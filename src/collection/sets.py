monday = [101, 102, 103, 101, 104, 105, 102]
tuesday = [103, 104, 106, 107, 103, 108]

monday_user_set = set(monday)
tuesday_user_set = set(tuesday)

print(f'Users count on Monday: {len(monday_user_set)}')
print(f'Users count on Tuesday: {len(tuesday_user_set)}')

users_on_both_days = monday_user_set & tuesday_user_set
print(f'Users on both days: {users_on_both_days}')

users_only_on_monday = monday_user_set - tuesday_user_set
print(f'Users only on Monday: {users_only_on_monday}')

users_only_on_tuesday = tuesday_user_set - monday_user_set
print(f'Users only on Tuesday: {users_only_on_tuesday}')

all_users_on_both_days = monday_user_set | tuesday_user_set
print(f'Users on both days count: {len(all_users_on_both_days)}')

print(f'User 106 ahs visited on Monday: {106 in monday_user_set}')