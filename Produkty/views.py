from django.shortcuts import render, get_object_or_404, redirect
from .models import Produkty, Kategoria


# 🔧 FUNKCJA POMOCNICZA (liczniki do headera)
def licznik(request):
    koszyk = request.session.get('koszyk', {})
    ulubione = request.session.get('ulubione', {})

    liczba_koszyk = sum(koszyk.values())
    liczba_ulubione = len(ulubione)

    return liczba_koszyk, liczba_ulubione


from django.db.models import Q

def index(request):
    kategorie = Kategoria.objects.all()

    query = request.GET.get('q')
    produkty = []

    if query:
        produkty = Produkty.objects.filter(
            Q(nazwa__icontains=query) |
            Q(opis__icontains=query) |
            Q(kategoria__nazwa__icontains=query)
        )

    bestsellery = []

    for kategoria in kategorie:
        produkt = Produkty.objects.filter(kategoria=kategoria).order_by('-id').first()
        if produkt:
            bestsellery.append({
                'kategoria': kategoria,
                'produkt': produkt
            })

    koszyk = request.session.get('koszyk', {})
    liczba_koszyk = sum(koszyk.values())

    ulubione = request.session.get('ulubione', [])
    liczba_ulubione = len(ulubione)

    return render(request, 'szablon.html', {
        'kategorie': kategorie,
        'bestsellery': bestsellery,
        'produkty': produkty,
        'query': query,
        'liczba_koszyk': liczba_koszyk,
        'liczba_ulubione': liczba_ulubione,
    })

# 📂 STRONA KATEGORII
def kategoria(request, id):
    kat = get_object_or_404(Kategoria, id=id)
    produkty = Produkty.objects.filter(kategoria=kat)

    liczba_koszyk, liczba_ulubione = licznik(request)

    return render(request, 'szablon.html', {
        'kategorie': Kategoria.objects.all(),
        'produkty': produkty,
        'wybrana_kategoria': kat,
        'liczba_koszyk': liczba_koszyk,
        'liczba_ulubione': liczba_ulubione
    })


# 📦 STRONA PRODUKTU
def produkt(request, id):
    produkt = get_object_or_404(Produkty, id=id)

    liczba_koszyk, liczba_ulubione = licznik(request)

    return render(request, 'produkt.html', {
        'produkt': produkt,
        'liczba_koszyk': liczba_koszyk,
        'liczba_ulubione': liczba_ulubione
    })


# 🛒 DODAJ DO KOSZYKA
def dodaj_do_koszyka(request, id):
    koszyk = request.session.get('koszyk', {})

    if str(id) in koszyk:
        koszyk[str(id)] += 1
    else:
        koszyk[str(id)] = 1

    request.session['koszyk'] = koszyk

    return redirect('index')


# 🛒 WIDOK KOSZYKA
def koszyk(request):
    koszyk = request.session.get('koszyk', {})
    produkty = []
    suma = 0

    for id, ilosc in koszyk.items():
        produkt = get_object_or_404(Produkty, id=id)

        produkt.ilosc = ilosc
        produkt.suma = produkt.cena * ilosc

        suma += produkt.suma
        produkty.append(produkt)

    liczba_koszyk, liczba_ulubione = licznik(request)

    return render(request, 'koszyk.html', {
        'produkty': produkty,
        'suma': suma,
        'liczba_koszyk': liczba_koszyk,
        'liczba_ulubione': liczba_ulubione
    })


from django.shortcuts import render, redirect


def ulubione(request, id=None):
    ulubione = request.session.get('ulubione', [])

    # DODAWANIE
    if id:
        if id not in ulubione:
            ulubione.append(id)

        request.session['ulubione'] = ulubione
        return redirect('ulubione_lista')

    # WYŚWIETLANIE
    produkty = []
    for pid in ulubione:
        try:
            p = Produkty.objects.get(id=pid)
            produkty.append(p)
        except:
            pass

    liczba_koszyk, liczba_ulubione = licznik(request)

    return render(request, 'ulubione.html', {
        'produkty': produkty,
        'liczba_koszyk': liczba_koszyk,
        'liczba_ulubione': liczba_ulubione
    })


def usun_z_ulubionych(request, id):
    ulubione = request.session.get('ulubione', [])

    if id in ulubione:
        ulubione.remove(id)

    request.session['ulubione'] = ulubione
    return redirect('ulubione_lista')

def usun_z_koszyka(request, id):
    koszyk = request.session.get('koszyk', {})

    if str(id) in koszyk:
        del koszyk[str(id)]

    request.session['koszyk'] = koszyk
    return redirect('koszyk')