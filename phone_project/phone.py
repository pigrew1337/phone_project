class Phone:
    def __init__(
        self,
        brand: str,
        model: str,
        price: float,
        color: str,
        storage_gb: int,
        is_in_stock: bool,
    ) -> None:
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Скидка должна быть от 0 до 100 процентов")
        discount_amount = self.price * discount_percent / 100
        self.price -= discount_amount

    def check_availability(self) -> str:
        return "В наличии" if self.is_in_stock else "Нет в наличии"

    def __str__(self) -> str:
        stock_status = "в наличии" if self.is_in_stock else "нет в наличии"
        return (
            f"{self.get_full_name()} | цвет: {self.color}, "
            f"память: {self.storage_gb} ГБ, цена: {self.price:.2f} ₽, {stock_status}"
        )
