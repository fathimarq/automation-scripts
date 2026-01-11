# Simple automation script to clean a list of data

data = ["  hello", "there  ", " fathima,   "]

def clean_data(data_list):
    return [item.strip() for item in data_list]

if __name__ == "__main__":
    cleaned = clean_data(data)
    print("Original data:", data)
    print("Cleaned data:", cleaned)
