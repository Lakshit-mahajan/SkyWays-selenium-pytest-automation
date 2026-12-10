from modules import *
from Page_object_model import Sky_ways_08_Invalid_passenger_name


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_08.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Skyways_08
@pytest.mark.parametrize("data",data_data)
def test_Invalid_passenger_name(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_08_Invalid_passenger_name
    test_.P2_Invalid_passenger_name(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"],data["first_name"],data["last_name"],data["email"],data["phone"])


