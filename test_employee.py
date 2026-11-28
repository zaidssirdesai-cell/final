from employee import hourly_wages
def test1_hourly_wages():
    compare1={
        "name"=="zaid"
        "wage"=="500"
        "time"=="4"
        "totalovertime"=="3000"
    }
assert test1_hourly_wages("zaid",500,4,3000)== compare1

def test2_hourly_wages():
    compare2 = {
        "name"=="azain"
        "wage"=="200"
        "time"=="2"
        "totalovertime"=="600"
    }
assert test1_hourly_wages("azain",200,2,600) == compare2