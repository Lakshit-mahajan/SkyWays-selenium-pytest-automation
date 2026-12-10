from modules import *
from Page_object_model import Sky_ways_10_infants_limit


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_10.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Skyways_10
@pytest.mark.parametrize("data",data_data)
def test_infants_limit(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_10_infants_limit
    test_.P2_infants_limit(driver,data["url"],data["from_"],data["to"],data["ticket_month"],data["ticket_date"])
