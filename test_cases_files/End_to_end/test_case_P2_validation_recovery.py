from modules import *
from Page_object_model import Sky_ways_15_validation_recovery



data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_15.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_15
@pytest.mark.parametrize("data",data_data)
def test_end_to_end_round_trip(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_15_validation_recovery
    test_.p2_validation_recovery(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["wrong_first_name"],data["first_name"],data["last_name"],data["email"],data["phone"])
    