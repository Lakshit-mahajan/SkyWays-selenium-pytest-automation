from modules import *
from Page_object_model import Sky_ways_05_fare_families


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_05.json"

with open(data_file,"r") as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Skyways_05
@pytest.mark.parametrize("data",data_data)
def test_fare_families(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_05_fare_families
    test_.P2_Fare_families(driver, data["url"], data["from_"], data["to"], data["ticket_month"], data["ticket_date"])