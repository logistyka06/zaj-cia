import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
import random

# Konfiguracja strony
st.set_page_config(page_title="Świąteczna Kartka z Mikołajem", page_icon=":santa:")
st.title("Kreator Świątecznej Kartki")

# Funkcja pomocnicza do rysowania kół
def narysuj_kolo(ax, x, y, promien, kolor, warstwa):
    kolo = plt.Circle((x, y), promien, color=kolor, zorder=warstwa)
    ax.add_patch(kolo)

# Funkcja rysująca pojedynczy płatek śniegu
def narysuj_platek(ax, x, y, rozmiar):
    # Rysujemy płatek tylko poza obszarem twarzy i czapki
    if not (-2.6 < x < 2.6 and 0.2 < y < 4.8):
        ax.plot(x, y, marker='*', color='white', markersize=rozmiar, linestyle='none', zorder=1)

# Główna funkcja rysująca Mikołaja i zwracająca obiekt figury (fig)
def narysuj_mikolaja(kolor_tla, liczba_platkow):
    kolor_stroju = '#D62828'   # Czerwony
    kolor_skory = '#FFE5D9'    # Beżowy

    fig, ax = plt.subplots(figsize=(8, 8))

    # 1. Tło wybrane przez użytkownika
    tlo = plt.Rectangle((-10, -10), 20, 20, color=kolor_tla, zorder=0)
    ax.add_patch(tlo)

    # 2. Płatki śniegu generowane w pętli
    random.seed(12)
    for _ in range(liczba_platkow):
        los_x = random.uniform(-9.5, 9.5)
        los_y = random.uniform(-9.5, 9.5)
        los_rozmiar = random.uniform(4, 12)
        narysuj_platek(ax, los_x, los_y, los_rozmiar)

    # 3. Worek prezentów (po lewej stronie za Mikołajem)
    narysuj_kolo(ax, -3.4, -3.2, 2.0, '#8B4513', 2)
    wiazanie = plt.Polygon([[-4.0, -1.3], [-2.8, -1.3], [-3.4, -0.5]], color='#8B4513', zorder=2)
    ax.add_patch(wiazanie)
    ax.plot([-3.9, -2.9], [-1.3, -1.3], color='gold', linewidth=4, zorder=3)

    # 4. Nogi i buty
    ax.add_patch(plt.Rectangle((-1.8, -6.2), 1.1, 1.5, color=kolor_stroju, zorder=2))
    ax.add_patch(plt.Rectangle((0.7, -6.2), 1.1, 1.5, color=kolor_stroju, zorder=2))
    ax.add_patch(plt.Rectangle((-2.1, -7.0), 1.4, 0.9, color='black', zorder=3))
    ax.add_patch(plt.Rectangle((0.7, -7.0), 1.4, 0.9, color='black', zorder=3))

    # 5. Gruby brzuch (czerwony strój)
    narysuj_kolo(ax, 0, -2.2, 3.6, kolor_stroju, 3)

    # Ręce i białe mankiety
    lewa_reka = plt.Polygon([[-2.8, -0.8], [-4.8, -2.6], [-4.0, -3.4], [-2.2, -1.8]], color=kolor_stroju, zorder=2)
    prawa_reka = plt.Polygon([[2.8, -0.8], [4.8, -2.6], [4.0, -3.4], [2.2, -1.8]], color=kolor_stroju, zorder=2)
    ax.add_patch(lewa_reka)
    ax.add_patch(prawa_reka)
    narysuj_kolo(ax, -4.4, -3.0, 0.65, 'white', 3)
    narysuj_kolo(ax, 4.4, -3.0, 0.65, 'white', 3)

    # 6. Czarny pasek ze złotą klamrą
    pasek = plt.Rectangle((-3.55, -2.7), 7.1, 0.9, color='black', zorder=4)
    ax.add_patch(pasek)

    klamra_zlota = plt.Rectangle((-0.8, -2.9), 1.6, 1.3, color='gold', zorder=5)
    klamra_srodek = plt.Rectangle((-0.45, -2.55), 0.9, 0.6, color='black', zorder=6)
    ax.add_patch(klamra_zlota)
    ax.add_patch(klamra_srodek)

    # 7. Duża biała broda
    broda_wspolrzedne = [
        (-1.8, 0.5), (1.8, 0.5),
        (-1.9, -0.4), (1.9, -0.4),
        (-1.3, -1.3), (1.3, -1.3),
        (0.0, -1.8), (0.0, -0.6)
    ]
    for bx, by in broda_wspolrzedne:
        narysuj_kolo(ax, bx, by, 1.25, 'white', 5)

    # Szersza twarz (elipsa)
    twarz = Ellipse((0, 1.55), width=4.3, height=3.2, color=kolor_skory, zorder=4)
    ax.add_patch(twarz)

    # 8. Różowe kółka na policzkach, oczy i nos
    narysuj_kolo(ax, -1.3, 1.15, 0.45, '#FF8FA3', 6)
    narysuj_kolo(ax, 1.3, 1.15, 0.45, '#FF8FA3', 6)
    narysuj_kolo(ax, -0.75, 1.9, 0.16, 'black', 6)
    narysuj_kolo(ax, 0.75, 1.9, 0.16, 'black', 6)
    narysuj_kolo(ax, 0, 1.45, 0.32, '#D62828', 6)

    # 9. Czerwona czapka z białym otokiem i pomponem
    czapka_trojkat = plt.Polygon([[-2.0, 2.7], [2.0, 2.7], [0.2, 5.3]], color=kolor_stroju, zorder=6)
    ax.add_patch(czapka_trojkat)
    otok_czapki = plt.Rectangle((-2.15, 2.35), 4.3, 0.7, color='white', zorder=7)
    ax.add_patch(otok_czapki)
    narysuj_kolo(ax, 0.2, 5.4, 0.48, 'white', 7)

    # Ustawienia widoku
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_aspect('equal')
    ax.axis('off')

    return fig

# --- INTERFEJS UŻYTKOWNIKA STREAMLIT ---
st.sidebar.header("Dostosuj swoją kartkę")

imie = st.sidebar.text_input("Wpisz imię odbiorcy życzeń:", value="Kasiu")
liczba_platkow = st.sidebar.slider("Liczba płatków śniegu:", min_value=0, max_value=200, value=70)
kolor_tla = st.sidebar.color_picker("Wybierz kolor tła:", value="#87CEFA")

# Spersonalizowane życzenia
if imie.strip():
    st.subheader(f"Wesołych Świąt, {imie.strip()}!")
    st.write("Niech ten magiczny czas przyniesie Ci mnóstwo radości, uśmiechu i wymarzonych prezentów pod choinką!")
else:
    st.subheader("Wesołych Świąt!")
    st.write("Niech ten magiczny czas przyniesie mnóstwo radości i wymarzonych prezentów pod choinką!")

# Wygenerowanie i wyświetlenie rysunku w Streamlit
fig = narysuj_mikolaja(kolor_tla, liczba_platkow)
st.pyplot(fig)
plt.close(fig)
