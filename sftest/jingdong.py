#一对兔子，3个月后生一对兔子，新生的兔子3个月又会生一对兔子，之后每个月都会生一对兔子，问n年后有多少对兔子
def calculate_rabbits(months):
    if months <= 2:
        return 1
    return calculate_rabbits(months - 1) + calculate_rabbits(months - 2)

def main():
    years = int(input("请输入年数: "))
    total_months = years * 12
    result = calculate_rabbits(total_months)
    print(f"{years}年后，兔子的数量为 {result} 对")

if __name__ == "__main__":
    main()