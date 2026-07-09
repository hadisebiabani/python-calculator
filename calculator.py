import math

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("تقسیم بر صفر امکان‌پذیر نیست!")
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        raise ValueError("جذر عدد منفی در اعداد حقیقی تعریف نشده است!")
    return math.sqrt(a)


def get_number(prompt):
    """Get a valid number from the user, keep asking until valid."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ لطفاً یک عدد معتبر وارد کنید.")


def show_menu():
    print("\n===== ماشین‌حساب =====")
    print("1. جمع (+)")
    print("2. تفریق (-)")
    print("3. ضرب (*)")
    print("4. تقسیم (/)")
    print("5. توان (^)")
    print("6. جذر (√)")
    print("7. خروج")
    print("=======================")


def main():
    while True:
        show_menu()
        choice = input("یک گزینه انتخاب کنید (1-5): ")

        if choice == "7":
            print("خدانگهدار! 👋")
            break

        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("❌ گزینه‌ی نامعتبر. لطفاً عددی بین 1 تا 7 وارد کنید.")
            continue

        if choice == "6":
            num1 = get_number("عدد را وارد کنید: ")
            try:
                result = square_root(num1)
                print(f"✅ نتیجه: √{num1} = {result}")
            except ValueError as e:
                print(f"❌ خطا: {e}")
            continue

        num1 = get_number("عدد اول را وارد کنید: ")
        num2 = get_number("عدد دوم را وارد کنید: ")

        try:
            if choice == "1":
                result = add(num1, num2)
                print(f"✅ نتیجه: {num1} + {num2} = {result}")
            elif choice == "2":
                result = subtract(num1, num2)
                print(f"✅ نتیجه: {num1} - {num2} = {result}")
            elif choice == "3":
                result = multiply(num1, num2)
                print(f"✅ نتیجه: {num1} * {num2} = {result}")
            elif choice == "4":
                result = divide(num1, num2)
                print(f"✅ نتیجه: {num1} / {num2} = {result}")
            elif choice == "5":
                result = power(num1, num2)
                print(f"✅ نتیجه: {num1} ^ {num2} = {result}")
        except ZeroDivisionError as e:
            print(f"❌ خطا: {e}")
        except Exception as e:
            print(f"❌ خطای غیرمنتظره: {e}")


if __name__ == "__main__":
    main()