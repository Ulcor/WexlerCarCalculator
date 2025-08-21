import calculator


if __name__ == '__main__':
    calc = calculator.Calculator(years=5)
    calc.add_car(
        calculator.Car("Mazzda", 100000, 8, 500, 1000)
    )
    calc.add_car(
        calculator.ElectricCar(name="Issa", price=200000, fuel_consumption=0, power_consumption=15, service_cost=100, insurance_cost=900)
    )
    calc.add_car(
        calculator.Car(name="5ka", price=123, fuel_consumption=999, service_cost=15, insurance_cost=25)
    )
    calc.add_car(
        calculator.Car(name="NissaNote", price=12900, fuel_consumption=3, service_cost=200, insurance_cost=500)
    )
    calc.add_car(
        calculator.Car(name="Abra", price=15900, fuel_consumption=5, service_cost=120, insurance_cost=950)
    )

    calc.print_cars()