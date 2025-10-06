# doomsday algorithm 

def doomsday(day, month,year):

    weeks = ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]
        #      0         1           2          3         4         5         6

    days_of_doom = {1900: weeks[2], # wednesday
                    2000: weeks[1], # tuesday
                    2100: weeks[6], # sunday
                    2200: weeks[4]} # friday

    months = {1:31,
              2:28,
              3:14,
              4:4,
              5:9,
              6:6,
              7:11,
              8:8,
              9:5,
              10:10,
              11:7,
              12:12}
    
    
    

    step1 = int(str(year)[2:])
    step2 = (step1 //4) + step1

    for key, value in days_of_doom.items():
        if str(year)[:2] == str(key)[:2]:
            if value in weeks:
                index = weeks.index(value)
                counting =(index + step2) %7
                the_day = weeks[counting]

    if month in months:
        days = months[month]

        if day == days:
            return the_day
        
        elif day > days:
            x = day - days
            index2 = weeks.index(the_day) 
            counting2 = (index2 + x ) %7   
            final_day = weeks[counting2]
            return final_day

        elif day < days:
            y = days - day
            index3 = weeks.index(the_day) 
            counting3 = (index3 - y) %7    
            final_dayy = weeks[counting3]
            return final_dayy


# for exemple :
print(doomsday(4,7,2025))   # result is friday

print(doomsday(6,9,1988))   # result is tuesday








     





