def distinct(lines):
    trimmed = (line.strip() for line in lines)
    return list(dict.fromkeys(item for item in trimmed if item))
