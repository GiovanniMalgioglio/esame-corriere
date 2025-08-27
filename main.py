from delivery_manager import DeliveryManager
from elements import Package
from exceptions import DeliveryException


def main():
    manager = DeliveryManager()

    print("### R1: Pacchi e città ###")
    # Aggiunta pacchi
    pkg1 = manager.add_package("PKG1", 10.5, 7, 9)
    pkg2 = manager.add_package("PKG2", 5.0, 4, 8)
    pkg3 = manager.add_package("PKG3", 3.2, 2, 5)

    print(pkg1)  # atteso: "PKG1 10.5 7 9"
    print(pkg2)  # atteso: "PKG2 5.0 4 8"

    # Funzioni tariffa di esempio
    def tariff_a(pkg: Package, delay: float) -> float:
        return pkg.weight * (pkg.priority - delay)

    def tariff_b(pkg: Package, delay: float) -> float:
        return pkg.weight * pkg.fragility - (0.5 * delay)

    manager.add_city("Boston", tariff_a)
    manager.add_city("Atlanta", tariff_b)

    print(manager.get_cities())  # atteso: ["Atlanta", "Boston"]

    try:
        manager.add_city("Boston", tariff_b)  # duplicato
    except DeliveryException:
        print("Eccezione correttamente sollevata")  # atteso: eccezione


    print("\n### R2: Rete di consegna ###")
    manager.add_route("Boston", "Chicago", 5.0)
    manager.add_route("Boston", "Denver", 7.0)
    manager.add_route("Chicago", "Houston", 3.0)

    print(manager.get_connected("Boston"))   # atteso: ["Chicago", "Denver"] (perché 5.0 < 7.0)
    print(manager.get_connected("Chicago"))  # atteso: ["Houston"]
    print(manager.get_connected("Denver"))   # atteso: []

    # Richieste città
    added = manager.add_city_request("Chicago", pkg1, pkg2)
    print(added)  # atteso: 2
    added = manager.add_city_request("Chicago", pkg2, pkg3)
    print(added)  # atteso: 1 (pkg2 già richiesto)


    print("\n### R3: Furgoni ###")
    manager.add_van(101, 100, pkg1, pkg2)
    manager.add_van(102, 50, pkg3)

    vans_for_cities = manager.get_vans_for_cities()
    print(vans_for_cities)  
    # atteso: {"Chicago": [101]} 
    # (Chicago richiede pkg1 e pkg2, che sono nel furgone 101)


#     print("\n### R4: Ritardi ###")
#     delay1 = manager.get_total_delay("Boston", "Houston")
#     print(delay1)  # atteso: 5.0 + 3.0 = 8.0

#     delay2 = manager.get_total_delay("Boston", "Miami")
#     print(delay2)  # atteso: None (non esiste percorso)
# """

#     print("\n### R5: Valutazione ###")
#     value1 = manager.get_van_value(101, "Chicago", start_city="Boston")
#     print(round(value1, 2))  
#     # atteso: calcolato con tariff_a sui pacchi (ritardo = 5.0 da Boston a Chicago)
#     # pkg1: 10.5 * (9 - 5) = 42.0
#     # pkg2: 5.0 * (8 - 5) = 15.0
#     # totale = 57.0

#     value2 = manager.get_van_value(102, "Chicago", start_city="Boston")
#     print(round(value2, 2))  
#     # atteso: pkg3: 3.2 * (5 - 5) = 0.0 → totale = 0.0

#     best = manager.get_best_city(101)
#     print(round(best, 2))  
#     # atteso: massimo valore ottenuto con il furgone 101 tra Atlanta e Boston
#     # (dipende dalle funzioni tariffa, ma > 0)


if __name__ == "__main__":
    main()
