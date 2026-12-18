import math
import fnmatch

def part1(barcodes):
    instructions_len = 0
    for barcode in barcodes:
        barcode_len = len(barcode)
        for i in range(1, barcode_len+1):
            raw_instructions = barcode[:i]
            fixed_instructions = ""
            for pos, c in enumerate(raw_instructions):
                temp_pos = pos
                while c == "?":
                    temp_pos += i
                    # leave c as ?
                    if temp_pos >= barcode_len:
                        break
                    c = barcode[temp_pos]
                fixed_instructions += c
            
            test_barcode = (fixed_instructions * math.ceil((barcode_len/(i))))[:barcode_len]

            if fnmatch.fnmatch(test_barcode,barcode):
                instructions_len += len(fixed_instructions)
                break
    return instructions_len


# this approach didn't work out
#
# def part1(barcodes):
#     for barcode in barcodes:
#         positions = defaultdict(list)
#         for pos, color in enumerate(barcode):
#             positions[color].append(pos)
#         for color in positions:
#             for n in range(1, len(barcode)+1):
#                 mod_res = all((pos+1) % (n) == 0 for pos in positions[color])
#                 print(f"color={color}, n={n}, result={mod_res}")
                        
#     return 


tests = [("rgbrgbrgbr",3),
("?rv",2),
("o??v???y",5),
("??bg?v??",4),
("??b?????",1),
("???",1),
("orv",3),
("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16)]

for barcode, expected in tests:
    result = part1([barcode])
    assert result == expected, f"expected {expected}, got {result} for:\n{barcode}"


with open("day04_input.txt", "r", encoding="utf-8") as file:
    barcodes = file.read().splitlines()

print(part1(barcodes))
print(part1(["".join(barcodes)]))