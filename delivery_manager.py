from typing import Callable, Optional, List
from elements import Package
from exceptions import DeliveryException


class DeliveryManager:
    def __init__(self):
        self._diz_pacchi = {}
        self._diz_citta = {}
        self._collegamenti = {}
        self._richieste = {}
        self._van = {}

    # R1
    def add_package(self, code: str, weight: float, fragility: int, priority: int) -> Package:
       self._diz_pacchi[code] = Package(code,weight,fragility,priority)
       return self._diz_pacchi[code]
    
    def add_city(self, name: str, tariff_fnc: Callable[[Package, float], float]) -> None:
        if name in self._diz_citta:
            raise DeliveryException
        else:
            self._diz_citta[name] = tariff_fnc

    def get_cities(self) -> List[str]:
        citta = []
        for name in self._diz_citta:
            citta.append(name)

        return sorted(citta)

    # R2
    def add_route(self, city_from: str, city_to: str, delay: float) -> None:
        #struttura ad albero

        if city_from not in self._collegamenti:
            self._collegamenti[city_from] = [] 
        self._collegamenti[city_from].append((city_to,delay)) #cosi creo una lista di tuple

    def get_connected(self, city_name: str) -> List[str]:
        citta_raggiungibili = []

        #se citta non ha collegamenti -> lista vuota
        if city_name not in self._collegamenti:
            return []
        
        collegamenti = self._collegamenti[city_name] #lista di tuple. Collegamenti = [("Roma", 3.5), ("Milano", 2.0)]
        collegamenti.sort(key = lambda x:x[1]) #ordina la lista di tuple in base al secondo elemento, delay

        for citta in collegamenti: #scorro la lista ordinata
            city_to,delay = citta # citta è la tupla intera, ad esempio ("Roma", 3.5)
            citta_raggiungibili.append(city_to) # city_to è solo il nome della città di destinazione, ad esempio "Roma".
        
        return citta_raggiungibili

    def add_city_request(self, city_name: str, *packages: Package) -> int:
        if city_name not in self._richieste: 
            self._richieste[city_name] = [] #associo ogni citta a una lista di pacchi richiesti

        pacchi_aggiunti = 0   
        for pacchi in packages: #ciclo sui pacchi passati dal metodo
            if pacchi not in self._richieste[city_name]: #se pacco non presente nella lista vuota, lo aggiungo
                self._richieste[city_name].append(pacchi)
                pacchi_aggiunti +=1
        
        return pacchi_aggiunti


    # R3
    def add_van(self, van_id: int, capacity: int, *packages: Package) -> None:
        if van_id not in self._van:
            self._van[van_id] = []  # inizializzo la lista per questo van_id

        # creo una tupla (capacity, [pacchi])
        self._van[van_id].append((capacity, list(packages)))

    def get_vans_for_cities(self) -> dict[str, List[int]]:
        city_vans = {}

        for city, richieste in self._richieste.items():
            vans_ammissibili = []
            for van_id, van_info_list in self._van.items():  # van_info_list = lista di tuple (capacity, pacchi)
                for capacity, pacchi in van_info_list:  # cicla sulle tuple dei pacchi
                    # controlla se almeno un pacco richiesto dalla città è nel furgone
                    if any(pacco in pacchi for pacco in richieste):
                        vans_ammissibili.append(van_id)
                        break  # non serve controllare le altre tuple del furgone

            if vans_ammissibili:
                city_vans[city] = sorted(vans_ammissibili)

        return city_vans
        

    # R4
    def get_total_delay(self, city_start: str, city_end: str) -> Optional[float]:
        pass



    # R5
    def get_van_value(self, van_id: int, city_name: str, start_city: str = None) -> float:
        pass

    def get_best_city(self, van_id: int) -> float:
        pass
