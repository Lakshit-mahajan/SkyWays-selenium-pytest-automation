from modules import *
from Page_object_model import Sky_ways_09_no_seats_chosen


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_09.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Skyways_09
@pytest.mark.parametrize("data",data_data)
def test_no_seats_chosen(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_09_no_seats_chosen
    test_.P2_no_seats_chosen(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["first_name"],data["last_name"],data["email"],data["phone"])


