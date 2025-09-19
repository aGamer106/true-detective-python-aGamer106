
def is_twodigit_odd(number):
    if number % 2 != 0:
        return True
    else:
        return False


def has_access(user, users_groups, file_owner, writable_by_owner, file_group, writable_by_group, writable_by_others, sudo_mode):
    if sudo_mode == True:
        return True
    elif writable_by_others == True:
        return True
    elif writable_by_group == True:
        if file_group in users_groups:
            return True
    elif user == file_owner:
        if writable_by_owner == True:
            return True
    return False


def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 4 == 0:
        if year % 100 == 0:
            return False
        else:
            return True
    else:
        return False


def is_sunday(day, weekday_of_first):
    days = ['M', 'Tu', 'W', 'Th', 'F', 'Sa', 'Su']
    if day not in range(1, 32):
        return False
    elif (days.index(weekday_of_first) + day) % 7 == 0:
        return True
    return False 
    

def should_bring_umbrella(rains, wind_scale, cloudy, red_sky, strong_flower_smell, spiders_down, lying_cattle, strong_sunshine):
    if rains:
        if wind_scale < 7:
            return True
        else:
            return False
    if cloudy:
        if wind_scale < 7:
            if red_sky:
                return True
            elif strong_flower_smell:
                return True
            elif spiders_down:
                return True
            elif lying_cattle:
                return True
            else:
                return False
        else:
            return False
    if strong_sunshine:
        if wind_scale < 7:
            return True
        else:
            return False
    else:
        return False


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