from employee import hourly_wages
def test1_hourly_wages():
    compare1={
        
        "wage"=="500"
        "time"=="4"
        
    }
assert hourly_wages(500,4)== compare1

def test2_hourly_wages():
    compare2 = {
       
        "wage"=="200"
        "time"=="2"
        
    }
assert hourly_wages(200,2) == compare2