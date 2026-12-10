from modules import *
from Page_object_model import Sky_ways_14_round_trip



data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_14.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_14
@pytest.mark.parametrize("data",data_data)
def test_end_to_end_round_trip(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_14_round_trip
    test_.p1_end_to_end_Book_Round_trip(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["return_ticket_month"],data["return_ticket_date"],data["first_name"],data["last_name"],data["email"],data["phone"],data["card_number"],data["card_expiry"],data["cvv"])