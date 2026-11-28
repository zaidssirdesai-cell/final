import sys
def hourly_wages(wage,time):
    overtime=wage*1.5
    totalovertime=overtime*time
    return totalovertime

if __name__=="__main__":
    name = sys.argv[1]
    wage = sys.argv[2]
    time = sys.argv[3]
    totalovertime=float(hourly_wages(wage,time))
    print("Name:",name)
    print("Wage:",wage)
    print("Time:",time)
    print("Total overtime wage:",totalovertime)
