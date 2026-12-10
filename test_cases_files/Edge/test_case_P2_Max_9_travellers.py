from modules import *
from Page_object_model import Sky_ways_11_max_9_travellers


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\Sky_ways_11.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Skyways_11
@pytest.mark.parametrize("data",data_data)
def test_infants_limit(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_11_max_9_travellers
    test_.P2_max_9_travellers(driver,data["url"])