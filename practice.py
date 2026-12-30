def get_modules(string):
    end_indx = string.index(":")
    start_indx = string.index(" ")
    strings = string[start_indx+1:end_indx].split(", ")
    for str in strings:
        str = str.strip()
    return strings

subject = "[FIX] website, website_sale: broken menu"
raw = [" website", "website_sale ", " portal "]
print(get_modules(raw))
