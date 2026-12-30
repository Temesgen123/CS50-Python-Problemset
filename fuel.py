# Fuel gauge
def main():
    gas_volume = gas_volume_calc("Enter gas volume in fraction in x/y format. ")
    if gas_volume >= 99 and gas_volume <= 100:
        print("F")
    elif gas_volume <= 1 and gas_volume >= 0:
        print("E")
    else:
        print(f"{int(gas_volume)}%")   

def gas_volume_calc(prompt):
    while True:
        try:
            gas_volume = input(prompt).strip()
            num, den = gas_volume.split("/")
            if num.isdigit() and den.isdigit() and den != "0" and int(num) <= int(den):
                gas_volume_percent = round(int(num)/int(den)*100)
                return gas_volume_percent
            else:
                pass
        except:
            pass          
main()
