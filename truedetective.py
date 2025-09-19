def is_twodigit_odd(number):
    return True if number % 2 != 0 else False


def has_access(user, users_groups, file_owner, writable_by_owner, file_group, writable_by_group, writable_by_others, sudo_mode):
    return True if sudo_mode == True or writable_by_others == True or (writable_by_group == True and file_group in users_groups) or (user == file_owner and writable_by_owner == True) else False


def is_leap_year(year):
    return True if year % 400 == 0 and year % 4 == 0 or year % 100 == 0 else False


def is_sunday(day, weekday_of_first):
    return True if ((['M', 'Tu', 'W', 'Th', 'F', 'Sa', 'Su'].index(weekday_of_first) + day) % 7 == 0) and (day in range(1, 32)) else False


def should_bring_umbrella(rains, wind_scale, cloudy, red_sky, strong_flower_smell, spiders_down, lying_cattle, strong_sunshine):
    return True if (rains and wind_scale < 7) or (cloudy and wind_scale < 7) and (red_sky or strong_flower_smell or spiders_down or lying_cattle) or (strong_sunshine and wind_scale < 7) else False


def should_take_a_nap(want_to, trouble_sleeping, after_4pm, at_work, mad_boss, have_30m, have_10m):
    pass

def main():
    print(is_leap_year(1995))
    print(is_leap_year(1996))
    print(is_leap_year(1997))
    print(is_leap_year(1998))
    print(is_leap_year(1999))
    print(is_leap_year(2000))
    print(is_leap_year(1900))

main()