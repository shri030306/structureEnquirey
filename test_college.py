from college import get_college_details

def test_college_name():
    details = get_college_details()
    assert details["name"] == "KLE TECHNOLOGICAL UNIVERSITY"
