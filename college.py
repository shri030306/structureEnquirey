def get_college_details():
    return {
        "name": "KLE TECHNOLOGICAL UNIVERSITY",
        "location": "Hubli",
        "courses": ["BCA", "BBA", "BCOM"],
        "fees": 150000
    }


if __name__ == "__main__":
    details = get_college_details()
    print("College Name:", details["name"])
    print("Location:", details["location"])
    print("Courses:", details["courses"])
    print("Fees:", details["fees"])
