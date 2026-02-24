from phone import Phone


def main() -> None:
    phone1 = Phone("Apple", "iPhone 17", 91500, "черный", 256, True)
    phone2 = Phone("Samsung", "Galaxy S25", 68000, "белый", 256, False)
    phone3 = Phone("Xiaomi", "Redmi Note 13", 20000, "синий", 128, True)
    phone4 = Phone("Google", "Pixel 10 Pro", 114999, "серый", 256, True)
    phone5 = Phone("Nothing", "Phone (3)", 34500, "прозрачный", 256, True)
    phone6 = Phone("OnePlus", "12R", 64599, "темно-синий", 128, True)
    phone7 = Phone("Realme", "GT Neo 7", 59999, "желтый", 256, False)
    phone8 = Phone("Apple", "iPhone 15", 54700, "зеленый", 128, True)

    phones = [phone1, phone2, phone3, phone4, phone5, phone6, phone7, phone8]

    for phone in phones:
        print(phone)
        print("Полное название:", phone.get_full_name())
        print("Наличие:", phone.check_availability())
        print("---")

    print("Цена до скидки:", phone1.price)
    phone1.apply_discount(10)
    print("Цена после 10% скидки:", phone1.price)


if __name__ == "__main__":
    main()

