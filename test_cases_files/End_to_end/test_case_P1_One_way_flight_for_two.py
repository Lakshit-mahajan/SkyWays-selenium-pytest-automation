from modules import *
from Page_object_model import Sky_ways_13_one_way_flight_for_two

data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_13.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_13
@pytest.mark.parametrize("data",data_data)
def test_one_way_flight_for_two(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_13_one_way_flight_for_two
    test_.P2_one_way_flight_for_two(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["first_name"],data["first_name_2"],data["last_name"],data["last_name_2"],data["email"],data["phone"],data["seat_1"],data["seat_2"],data["card_number"],data["card_expiry"],data["cvv"])