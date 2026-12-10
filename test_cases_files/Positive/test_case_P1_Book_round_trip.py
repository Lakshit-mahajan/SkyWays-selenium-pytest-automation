from modules import *
from Page_object_model import Sky_ways_02_Round_trip


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\sky_ways_02.json"

with open(data_file,"r") as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_02
@pytest.mark.parametrize("data",data_data)
def test_Book_round_trip(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_02_Round_trip
    test_.p1_Book_Round_trip(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["first_name"],data["last_name"],data["email"],data["phone"],data["seat_number_"],data["card_number"],data["card_expiry"],data["cvv"])
