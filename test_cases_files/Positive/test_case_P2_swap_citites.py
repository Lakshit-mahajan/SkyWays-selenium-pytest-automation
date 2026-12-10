from modules import *
from Page_object_model import Sky_ways_03_Swap_cities


data_file = r"C:\Users\ASUS\Downloads\python\SkyWays\Data_files_json\sky_ways_03.json"

with open(data_file,"r") as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]


@pytest.mark.Skyways_03
@pytest.mark.parametrize("data",data_data)
def test_swap_cities(browser_fixture,data):
    driver = browser_fixture
    test_ = Sky_ways_03_Swap_cities
    test_.P2_swap_cities(driver,data["url"],data["from_"],data["to"])