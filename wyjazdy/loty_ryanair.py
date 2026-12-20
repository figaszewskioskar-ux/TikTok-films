#!/usr/bin/env python3
"""Najtańsze loty Ryanair w obie strony z polskich lotnisk (publiczne API cen Ryanair).
Przykład: python3 wyjazdy/loty_ryanair.py --z KTW,KRK,WAW --od 2026-12-21 --do 2027-02-28 --dni 3-8 --max 600 --cieplo
"""
import argparse, json, urllib.request, datetime

CIEPLE = {'es', 'pt', 'it', 'gr', 'cy', 'mt', 'ma', 'jo', 'il', 'eg', 'tr', 'hr'}  # słońce / ciepło zimą (orientacyjnie)
URL = ('https://services-api.ryanair.com/farfnd/v4/roundTripFares?departureAirportIataCode={z}'
       '&outboundDepartureDateFrom={od}&outboundDepartureDateTo={do}&inboundDepartureDateFrom={od}&inboundDepartureDateTo={do2}'
       '&durationFrom={d1}&durationTo={d2}&currency=PLN&market=pl-pl')

def pobierz(z, od, do, d1, d2):
    do2 = (datetime.date.fromisoformat(do) + datetime.timedelta(days=d2)).isoformat()
    req = urllib.request.Request(URL.format(z=z, od=od, do=do, do2=do2, d1=d1, d2=d2), headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get('fares', [])

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--z', default='KTW,KRK,WAW,WMI,GDN,WRO,POZ')
    p.add_argument('--od', default=datetime.date.today().isoformat())
    p.add_argument('--do', default=(datetime.date.today() + datetime.timedelta(days=60)).isoformat())
    p.add_argument('--dni', default='3-8')
    p.add_argument('--max', type=float, default=10000)
    p.add_argument('--cieplo', action='store_true', help='tylko ciepłe kraje')
    p.add_argument('--top', type=int, default=20)
    a = p.parse_args(); d1, d2 = map(int, a.dni.split('-'))
    wyn = []
    for z in a.z.split(','):
        try: fs = pobierz(z.strip(), a.od, a.do, d1, d2)
        except Exception as e: print(f'# {z}: błąd {e}'); continue
        for f in fs:
            o, i = f['outbound'], f['inbound']; cc = o['arrivalAirport']['city']['countryCode']
            if a.cieplo and cc not in CIEPLE: continue
            cena = round(o['price']['value'] + i['price']['value'], 2)
            if cena > a.max: continue
            dout, din = o['departureDate'][:10], i['departureDate'][:10]
            link = (f"https://www.ryanair.com/pl/pl/trip/flights/select?adults=1&teens=0&children=0&infants=0&dateOut={dout}&dateIn={din}"
                    f"&isReturn=true&originIata={o['departureAirport']['iataCode']}&destinationIata={o['arrivalAirport']['iataCode']}")
            wyn.append((cena, o['departureAirport']['iataCode'], o['arrivalAirport']['name'], o['arrivalAirport']['countryName'], dout, din, link))
    wyn.sort()
    print(f"| Cena (PLN, 1 os., tam i z powrotem) | Skąd | Dokąd | Wylot | Powrót | Link |\n|---|---|---|---|---|---|")
    for c, z, dk, kr, do_, dp, l in wyn[:a.top]:
        print(f"| {c:.2f} | {z} | {dk} ({kr}) | {do_} | {dp} | [rezerwuj]({l}) |")
    print(f"\n_Ceny Ryanair z {datetime.datetime.now():%d.%m.%Y %H:%M}, bez bagażu rejestrowanego; mogą się zmienić._")

if __name__ == '__main__':
    main()
