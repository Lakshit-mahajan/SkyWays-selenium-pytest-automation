from modules import *
from Page_object_model import Sky_ways_01_Book_a_one_way_flight



data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_01.json"

with open(data_file,"r") as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_01
@pytest.mark.parametrize("data",data_data)
def test_Book_a_one_way_flight(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_01_Book_a_one_way_flight
    test_.P1_book_a_one_way_flight(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["first_name"],data["last_name"],data["email"],data["phone"],data["seat_number_"],data["card_number"],data["card_expiry"],data["cvv"])
