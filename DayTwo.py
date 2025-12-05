import math
import re

double_block_pattern = re.compile(r'^(\d+)\1+$')

def is_valid_number(s: str) -> bool:
    if not s.isdigit():
        return False

    if double_block_pattern.fullmatch(s):
        return False

    return True

def get_product_id_ranges():
    product_id_ranges_array = []
    with open("inputDayTwo.txt") as f:
        for x in f:
            product_id_ranges_array.append(x.strip())
    return ''.join(product_id_ranges_array)

# product_id_ranges = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
product_id_ranges = get_product_id_ranges()

product_id_ranges_array = product_id_ranges.split(",")

invalid_product_ids = []
for product_id_range in product_id_ranges_array:
    product_id_range = product_id_range.split("-")

    for product_id in range(int(product_id_range[0]), int(product_id_range[1]) + 1):
        if str(product_id)[0] == 0:
            invalid_product_ids.append(product_id)
            continue
        if not is_valid_number(str(product_id)):
            invalid_product_ids.append(product_id)

print(invalid_product_ids)
summed_product_id_ranges = math.fsum(invalid_product_ids)

print("Product ID Range summed up is: " + str(summed_product_id_ranges))