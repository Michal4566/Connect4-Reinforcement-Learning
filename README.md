# Connect4 RL (4x5)

Projekt badawczy porównujący klasyczne i przybliżone metody uczenia ze wzmocnieniem oraz planowania dla gry Connect4 na zredukowanej planszy **4x5**.
Projekt pokazuje, jak różne klasy metod (model-free, model-based i planning) zachowuja się w tym samym problemie decyzyjnym oraz przy tych samych zasadach środowiska.

## Opis notebookow

### 1) Connect4_QLearning.ipynb

Implementacja tablicowego Q-Learning z eksploracja epsilon-greedy i wygaszaniem epsilon. Agent uczy sie na podstawie interakcji epizodycznych i aktualizacji Bellmana dla par stan-akcja.

### 2) Connect4_LinearApprox_New.ipynb

Q-Learning z przyblizeniem liniowym. Zamiast tablicy Q, model estymuje wartosc akcji na podstawie wektora cech opisujacych plansze (m.in. zagrozenia, mozliwosci wygranej, kontrola centrum).

### 3) Connect4_PolicyImp.ipynb

Podejscie model-based oparte o iteracje polityki: naprzemienna ewaluacja biezacej polityki i jej ulepszanie, az do stabilizacji. Notebook zawiera tez scenariusz gry czlowiek vs AI.

### 4) Connect4_MCTS_Classic.ipynb

Implementacja MCTS (selection, expansion, simulation, backpropagation) z kryterium UCB. Metoda planowania online wybiera ruchy na podstawie wielokrotnych symulacji przyszlych przebiegow gry.

## Definicja srodowiska (MDP)

Srodowisko `Connect4`:

- plansza: **4 wiersze x 5 kolumn**
- akcja: wybor kolumny, do ktorej wpada pion
- stan: `(board_as_tuples..., current_player)`
- terminalnosc: wygrana jednego z graczy lub zapelnienie planszy
- nagroda:
  - `+1.0` za ruch konczacy sie wygrana gracza wykonujacego ruch
  - `0.0` dla remisu i stanow przejsciowych
  - `-10.0` za ruch niepoprawny

## Metryki i ewaluacja

W notebookach wykorzystywane sa m.in.:

- win rate / draw rate / loss rate
- srednia dlugosc gry
- wizualizacje trajektorii gry i zapisy GIF
- porownania agentow z przeciwnikiem losowym oraz miedzy algorytmami


## Podglad wynikow

### Linear Function Approximation (Q-learning z cechami)
![Linear Approximation Demo](connect4_approx_demo.gif)

### MCTS vs Policy Iteration
![MCTS vs Policy Iteration Demo](connect4_mcts_vs_pi.gif)

## Wyniki liczbowe

Ponizsza tabela zbiera metryki raportowane bezposrednio w notebookach.

| Metoda | Przeciwnik | Win rate | Draw rate | Loss rate | Sredni czas decyzji | Konfiguracja |
|---|---|---:|---:|---:|---:|---|
| Q-Learning (tablicowe) | Random Agent | 100% | 0% | 0% | n/a | 100 gier testowych po treningu |
| MCTS (classic) | Random Agent | 100% | 0% | 0% | 0.5416 +- 0.3527 s | 100 gier testowych |
| MCTS (2000 iteracji) | Policy Iteration Agent | 0% | 21% | 79% | 0.9896 +- 0.9021 s | 100 gier testowych |
| Linear Approx Q-Learning | Self-play (ostatnie 500 ep.) | ~48.6%* | - | - | n/a | 30 000 epizodow treningu |

\* Dla self-play win rate nie jest bezposrednio porownywalny z testem vs Random Agent, bo przeciwnik wspol-ewoluuje podczas treningu.

Uwagi do interpretacji:

- MCTS utrzymuje wysoka skutecznosc vs Random, ale koszt czasu decyzji rosnie wraz z liczba iteracji.
- W bezposrednim porownaniu z agentem z Policy Iteration, MCTS (w tej konfiguracji) przegrywa czesciej niz remisuje.
- Wyniki tablicowego Q-Learning i MCTS pokazuja, ze na planszy 4x5 mozna osiagnac bardzo wysoki poziom gry przy relatywnie prostych metodach.

## Struktura repozytorium

- `Connect4_QLearning.ipynb` - klasyczne tablicowe Q-Learning z epsilon-greedy
- `Connect4_LinearApprox_New.ipynb` - aproksymacja liniowa Q(s,a) na podstawie cech planszy
- `Connect4_PolicyImp.ipynb` - iteracja polityki (policy evaluation + policy improvement)
- `Connect4_MCTS_Classic.ipynb` - klasyczne MCTS (UCB + rollout)
- `env/Connect4MDP.py` - srodowisko gry (stany, akcje, nagrody, terminalnosc)
- `linear_q_weights.npy` - zapisane wagi modelu liniowego
- `connect4_policy.pkl` - zapisana polityka i wartosci stanow
- `connect4_approx_demo.gif`, `connect4_mcts_vs_pi.gif` - animacje demonstracyjne

## Srodowisko i zaleznosci

Minimalne wymagania:

- Python 3.9+
- Jupyter Notebook lub VS Code (Jupyter extension)
- Biblioteki: `numpy`, `matplotlib`, `imageio`, `ipython`

Instalacja pakietow:

```bash
pip install numpy matplotlib imageio ipython
```

## Jak uruchomic

1. Otworz repozytorium w VS Code lub Jupyter.
2. Uruchom wybrany notebook (`Connect4_*.ipynb`) od pierwszej komorki.
3. Dla szybkiego odtworzenia wynikow:
   - `Connect4_LinearApprox_New.ipynb` moze wczytac `linear_q_weights.npy`
   - `Connect4_PolicyImp.ipynb` moze wczytac `connect4_policy.pkl`
4. Dla pelnego treningu od zera uruchom komorki treningowe i ewaluacyjne.
