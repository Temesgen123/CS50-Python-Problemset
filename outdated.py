# Outdated

def main():
    months = {
        "January": "01",
        "February": "02",
        "March": "03",
        "April": "04",
        "May": "05",
        "June": "06",
        "July": "07",
        "August": "08",
        "September": "09",
        "October": "10",
        "November": "11",
        "December": "12"
        }

    while True:
      try:
        date_given = input("Enter date: ").strip()
        if not date_given:
            continue
        if "/" in date_given:
            month, day, year = date_given.split("/")
            monthint, dayint, yearint = int(month), int(day), int(year)
            if (monthint >= 1 and monthint <= 12) and (dayint >= 1 and dayint <= 31) and (yearint > 0) and len(year) == 4:
                print(f"{yearint}-{monthint:02}-{dayint:02}")
                return
            else:
                continue
        else:
            if "," in date_given:
                parts = date_given.replace(",", " ").split()
                if parts[0].capitalize() in months and len(parts) == 3 and parts[1].isdigit():
                    month = months[parts[0].capitalize()]
                    day = parts[1]
                    year = parts[2]
                    day = day.zfill(2)
                    monthint, dayint, yearint = int(month), int(day), int(year)
                    if (1 <= monthint <= 12 and 1 <= dayint <= 31 and yearint > 0) and len(year) == 4:
                        print(f"{yearint}-{monthint:02}-{dayint:02}")
                        return
      except (ValueError, KeyError, IndexError):
          continue
      except (EOFError, KeyboardInterrupt):
            return
if __name__ == "__main__":
    main()

