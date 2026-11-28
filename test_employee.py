from employee import hourly_wages
def test1_hourly_wages():
    assert hourly_wages(500,4)== (3000,3050)

def test2_hourly_wages():
    assert hourly_wages(200,2) == (600,650)