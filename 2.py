import random
import time
def generate_random_date(startdate, enddate):
    randomgenerator=random.random()
    dateformat = "%d/%m/%Y"
    starttime = time.mktime(time.strptime(startdate, dateformat))
    endtime = time.mktime(time.strptime(enddate, dateformat))
    randomtime = starttime+randomgenerator*(endtime-starttime)
    randomdate= time.strftime(dateformat, time.localtime(randomtime))
    return randomdate
print(generate_random_date("1/01/0001", "19/04/2026"))