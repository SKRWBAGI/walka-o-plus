import io
import math
import os
import random
import struct
import tempfile
import threading
import time
import tkinter as tk
import wave

try:
    import winsound
except ImportError:
    winsound = None

QUESTIONS_DB = [
    # PYTHON
    {"cat": "PYTHON", "q": "Która funkcja w Pythonie wypisuje tekst na ekranie?", "opts": ["print()", "echo()", "show()"], "correct": 0},
    {"cat": "PYTHON", "q": "Jaki znak w Pythonie rozpoczyna komentarz jednoliniowy?", "opts": ["//", "#", "/*"], "correct": 1},
    {"cat": "PYTHON", "q": "Która funkcja zwraca długość listy?", "opts": ["len()", "size()", "count()"], "correct": 0},
    {"cat": "PYTHON", "q": "Jaki typ danych przechowuje wartość True lub False?", "opts": ["int", "bool", "str"], "correct": 1},
    {"cat": "PYTHON", "q": "Jakim słowem kluczowym definiuje się funkcję w Pythonie?", "opts": ["def", "func", "function"], "correct": 0},
    {"cat": "PYTHON", "q": "Który operator w Pythonie służy do potęgowania?", "opts": ["^", "**", "//"], "correct": 1},
    {"cat": "PYTHON", "q": "Jak odwołać się do pierwszego elementu listy `dane`?", "opts": ["dane[0]", "dane[1]", "dane.first()"], "correct": 0},
    {"cat": "PYTHON", "q": "Jaki wynik zwróci działanie `10 // 3` w Pythonie?", "opts": ["3", "3.33", "1"], "correct": 0},
    {"cat": "PYTHON", "q": "Która metoda dodaje element na koniec listy?", "opts": ["append()", "add()", "push()"], "correct": 0},
    {"cat": "PYTHON", "q": "W jakich nawiasach zapisujemy słownik (`dict`) w Pythonie?", "opts": ["{}", "[]", "()"], "correct": 0},
    {"cat": "PYTHON", "q": "Które słowo kluczowe przerywa działanie pętli `for` lub `while`?", "opts": ["break", "stop", "exit"], "correct": 0},
    {"cat": "PYTHON", "q": "Co zwraca funkcja `type(3.14)` w Pythonie?", "opts": ["float", "int", "decimal"], "correct": 0},

    # EXCEL
    {"cat": "EXCEL", "q": "Od jakiego znaku zawsze zaczyna się formuła w Excelu?", "opts": ["=", "@", "+"], "correct": 0},
    {"cat": "EXCEL", "q": "Jaka funkcja w Excelu sumuje liczby?", "opts": ["SUMA", "DODAJ", "RAZEM"], "correct": 0},
    {"cat": "EXCEL", "q": "Który symbol tworzy adres bezwzględny komórki (np. $A$1)?", "opts": ["$", "#", "%"], "correct": 0},
    {"cat": "EXCEL", "q": "Jak nazywa się przecięcie kolumny i wiersza w arkuszu?", "opts": ["Komórka", "Węzeł", "Pole"], "correct": 0},
    {"cat": "EXCEL", "q": "Jaka funkcja w Excelu liczy średnią arytmetyczną?", "opts": ["ŚREDNIA", "MEDIANA", "ILE.LICZB"], "correct": 0},
    {"cat": "EXCEL", "q": "Jaka funkcja w Excelu zwraca największą wartość?", "opts": ["MAX", "GÓRA", "WIĘKSZA"], "correct": 0},
    {"cat": "EXCEL", "q": "Która funkcja w Excelu sprawdza warunek logiczny?", "opts": ["JEŻELI", "GDY", "SPRAWDŹ"], "correct": 0},
    {"cat": "EXCEL", "q": "Jaka funkcja zlicza niepuste komórki w zakresie?", "opts": ["ILE.NIEPUSTYCH", "ILE.LICZB", "SUMA.JEŻELI"], "correct": 0},
    {"cat": "EXCEL", "q": "Która funkcja wyszukuje wartość pionowo w tabeli?", "opts": ["WYSZUKAJ.PIONOWO", "SZUKAJ.TEKST", "INDEKS.LINII"], "correct": 0},
    {"cat": "EXCEL", "q": "Co oznacza błąd `#DZIEL/0!` w komórce Excela?", "opts": ["Próbę dzielenia przez zero", "Za wąską kolumnę", "Nieznaną nazwę funkcji"], "correct": 0},

    # STATYSTYKA & METODY ILOŚCIOWE
    {"cat": "STATYSTYKA", "q": "Średnia arytmetyczna liczb 2, 4 i 6 wynosi:", "opts": ["3", "4", "6"], "correct": 1},
    {"cat": "STATYSTYKA", "q": "Mediana liczb 1, 5 i 9 to:", "opts": ["1", "5", "9"], "correct": 1},
    {"cat": "STATYSTYKA", "q": "Jaką wartość ma zawsze odchylenie standardowe?", "opts": ["Większą lub równą 0", "Zawsze ujemną", "Zawsze równą 1"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Jaka jest moda (dominanta) w zbiorze [3, 7, 7, 2, 9]?", "opts": ["7", "2", "3"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Która miara najlepiej chroni przed pojedynczą skrajną wartością?", "opts": ["Mediana", "Średnia", "Suma"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Jaki jest zakres prawdopodobieństwa każdego zdarzenia?", "opts": ["Od 0 do 1", "Od -1 do 1", "Od 1 do 100"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Jak nazywa się pierwiastek kwadratowy z wariancji?", "opts": ["Odchylenie standardowe", "Kowariancja", "Rozstęp ćwiartkowy"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Współczynnik korelacji liniowej Pearsona przyjmuje wartości z przedziału:", "opts": ["[-1, 1]", "[0, 1]", "[-100, 100]"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Który kwartyl odpowiada dokładnie medianie?", "opts": ["Drugi (Q2)", "Pierwszy (Q1)", "Trzeci (Q3)"], "correct": 0},
    {"cat": "STATYSTYKA", "q": "Co oznacza współczynnik determinacji R² bliski 1 w regresji?", "opts": ["Bardzo dobre dopasowanie modelu", "Brak zależności zmiennych", "Błąd w obliczeniach"], "correct": 0},
    {"cat": "ILOŚCIOWE", "q": "Czym w programowaniu liniowym jest funkcja celu?", "opts": ["Wyrażeniem do max lub min", "Ograniczeniem budżetu", "Liczbą zmiennych"], "correct": 0},
    {"cat": "ILOŚCIOWE", "q": "Jak nazywa się punkt przecięcia przychodów całkowitych i kosztów?", "opts": ["Próg rentowności (BEP)", "Punkt przegięcia", "Koszt krańcowy"], "correct": 0},

    # AI & DANE
    {"cat": "AI", "q": "Co oznacza skrót AI po polsku?", "opts": ["Sztuczna Inteligencja", "Automatyczny Indeks", "Analiza Interfejsu"], "correct": 0},
    {"cat": "AI", "q": "Czym jest chatbot typu ChatGPT?", "opts": ["Modelem językowym", "Arkuszem kalkulacyjnym", "Sterownikiem karty sieciowej"], "correct": 0},
    {"cat": "AI", "q": "Co pomaga uzyskać lepszą odpowiedź od AI?", "opts": ["Jasny i konkretny prompt", "Wyłączenie internetu", "Usunięcie pytania"], "correct": 0},
    {"cat": "AI", "q": "Czym jest „halucynacja” modelu AI?", "opts": ["Zmyśleniem brzmiącym pewnie", "Spadkiem FPS w grze", "Błędem klawiatury"], "correct": 0},
    {"cat": "AI", "q": "Co oznacza skrót LLM w kontekście AI?", "opts": ["Large Language Model", "Local Linux Machine", "Linear Logic Map"], "correct": 0},
    {"cat": "AI", "q": "Na jakie zbiory dzielimy dane podczas trenowania modelu ML?", "opts": ["Treningowy i testowy", "Wejściowy i wyjściowy", "Prawdziwy i losowy"], "correct": 0},
    {"cat": "AI", "q": "Czym jest overfitting (przeuczenie) modelu?", "opts": ["Zbyt dokładnym dopasowaniem do szumu", "Zbyt małą liczbą warstw", "Brakiem karty graficznej"], "correct": 0},
    {"cat": "SQL / DANE", "q": "Które polecenie SQL służy do pobierania danych z tabeli?", "opts": ["SELECT", "GET", "FETCH"], "correct": 0},
    {"cat": "SQL / DANE", "q": "Która klauzula SQL filtruje wiersze według warunku?", "opts": ["WHERE", "GROUP BY", "ORDER BY"], "correct": 0},
    {"cat": "SQL / DANE", "q": "Co oznacza skrót CSV w plikach z danymi?", "opts": ["Comma-Separated Values", "Column System View", "Central Sheet Value"], "correct": 0},
    {"cat": "SQL / DANE", "q": "Do czego służy klauzula `GROUP BY` w SQL?", "opts": ["Do grupowania wierszy do agregacji", "Do usuwania duplikatów", "Do sortowania malejąco"], "correct": 0},
]

DIFFICULTY_PRESETS = {
    "LUZ": {
        "label": "LUZ",
        "speed_mult": 1.15,
        "acc_delta": -0.06,
        "steal_normal": 0.25,
        "steal_bonus": 0.34,
        "burst_chance": 0.38,
    },
    "WYKLAD": {
        "label": "WYKLAD",
        "speed_mult": 0.88,
        "acc_delta": 0.04,
        "steal_normal": 0.44,
        "steal_bonus": 0.54,
        "burst_chance": 0.52,
    },
    "EGZAMIN": {
        "label": "EGZAMIN",
        "speed_mult": 0.72,
        "acc_delta": 0.09,
        "steal_normal": 0.58,
        "steal_bonus": 0.68,
        "burst_chance": 0.65,
    },
}

ATTENDANCE_KEYS = ["Q", "E", "R", "F", "G", "H", "J", "K", "L", "Z", "X", "C", "V"]

GRID_W = 178
GRID_H = 122
OUTLINE = "#18152b"


class RetroSoundEngine:
    """Generator efektów 8-bit oraz rozbudowanej, spokojnej muzyczki chiptune w tle."""

    def __init__(self, initial_volume=60):
        self.sfx_enabled = True
        self.bgm_enabled = True
        self.volume = max(0, min(100, int(initial_volume)))
        self._sample_rate = 22050
        self._sfx_specs = {}
        self._sfx_cache = {}
        self._bgm_tracks = []
        self._bgm_path = None
        self._bgm_playing = False
        self._bgm_lock = threading.Lock()
        self._sfx_until_ts = 0.0
        self._watcher_stop = threading.Event()

        self._define_audio()
        self._rebuild_all_audio()
        self._start_bgm_watcher()
        self._sync_bgm_state()

    def _amp_scale(self):
        norm = max(0.0, min(1.0, self.volume / 100.0))
        return norm ** 1.35

    def _render_single_track(self, events, wave_type="triangle", base_volume=0.14):
        eff_vol = base_volume * self._amp_scale()
        samples = []
        for freq, dur in events:
            n_samples = max(1, int(self._sample_rate * dur))
            attack = max(1, int(self._sample_rate * 0.012))
            release = max(1, int(n_samples * 0.28))
            for i in range(n_samples):
                if freq <= 0 or eff_vol <= 0.0:
                    samples.append(0.0)
                    continue

                t = i / self._sample_rate
                env = 1.0
                if i < attack:
                    env = i / attack
                elif i > n_samples - release:
                    env = (n_samples - i) / release

                phase = (freq * t) % 1.0
                if wave_type == "square":
                    val = 1.0 if phase < 0.5 else -1.0
                elif wave_type == "pulse25":
                    val = 1.0 if phase < 0.25 else -0.6
                elif wave_type == "triangle":
                    val = 4.0 * abs(phase - 0.5) - 1.0
                else:
                    val = math.sin(2.0 * math.pi * freq * t)

                samples.append(val * eff_vol * env)
        return samples

    def _mix_tracks_to_wav(self, track_list):
        rendered = [
            self._render_single_track(ev, wtype, bvol)
            for ev, wtype, bvol in track_list
        ]
        max_len = max((len(t) for t in rendered), default=1)
        buf = io.BytesIO()
        with wave.open(buf, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(self._sample_rate)

            frames = bytearray()
            for idx in range(max_len):
                mix_val = 0.0
                for tr in rendered:
                    if idx < len(tr):
                        mix_val += tr[idx]
                mix_val = max(-0.92, min(0.92, mix_val))
                frames.extend(struct.pack("<h", int(mix_val * 32767)))
            wf.writeframes(bytes(frames))
        return buf.getvalue()

    def _define_audio(self):
        self._sfx_specs = {
            "race_start": [([(659.25, 0.055), (880.0, 0.075)], "pulse25", 0.22)],
            "hand_player": [([(523.25, 0.045), (783.99, 0.065)], "pulse25", 0.24)],
            "hand_bot": [([(440.0, 0.045), (554.37, 0.045)], "triangle", 0.22)],
            "foul": [([(196.0, 0.08), (146.83, 0.11)], "square", 0.22)],
            "correct": [
                ([(523.25, 0.06), (659.25, 0.06), (783.99, 0.06), (1046.5, 0.13)], "pulse25", 0.24),
                ([(261.63, 0.18), (523.25, 0.13)], "triangle", 0.18),
            ],
            "combo": [
                ([(659.25, 0.055), (783.99, 0.055), (987.77, 0.055), (1318.5, 0.15)], "pulse25", 0.25),
                ([(329.63, 0.16), (659.25, 0.15)], "triangle", 0.18),
            ],
            "wrong": [([(311.13, 0.08), (233.08, 0.14)], "triangle", 0.25)],
            "reopen": [([(587.33, 0.05), (739.99, 0.065)], "pulse25", 0.20)],
            "timeout": [([(261.63, 0.08), (196.0, 0.14)], "triangle", 0.23)],
            "fanfare": [
                ([(523.25, 0.08), (659.25, 0.08), (783.99, 0.08), (1046.5, 0.24)], "pulse25", 0.25),
                ([(261.63, 0.24), (523.25, 0.24)], "triangle", 0.20),
            ],
        }

        q = 0.21
        e = q / 2.0

        mel_A = [
            (523.25, q), (659.25, e), (587.33, e), (523.25, q), (392.00, q),
            (440.00, q), (523.25, e), (493.88, e), (440.00, q), (0, q),
            (349.23, q), (440.00, e), (523.25, e), (587.33, q), (523.25, q),
            (493.88, q), (440.00, e), (392.00, e), (392.00, q * 1.5), (0, e),
        ]
        bass_A = [
            (130.81, q), (0, e), (196.00, e), (130.81, q), (196.00, q),
            (110.00, q), (0, e), (164.81, e), (110.00, q), (164.81, q),
            (174.61, q), (0, e), (130.81, e), (174.61, q), (130.81, q),
            (196.00, q), (146.83, q), (196.00, q * 1.5), (0, e),
        ]

        mel_B = [
            (698.46, q), (659.25, e), (587.33, e), (523.25, q), (440.00, q),
            (587.33, q), (659.25, e), (698.46, e), (783.99, q), (0, q),
            (659.25, q), (587.33, e), (523.25, e), (493.88, q), (523.25, q),
            (440.00, q * 1.5), (0, e), (392.00, q), (493.88, q),
        ]
        bass_B = [
            (174.61, q), (130.81, q), (174.61, q), (130.81, q),
            (196.00, q), (146.83, q), (196.00, q), (146.83, q),
            (164.81, q), (123.47, q), (164.81, q), (123.47, q),
            (110.00, q), (164.81, q), (196.00, q), (246.94, q),
        ]

        mel_C = [
            (523.25, e), (587.33, e), (659.25, q), (783.99, q), (659.25, q),
            (698.46, e), (659.25, e), (587.33, q), (440.00, q), (0, q),
            (493.88, q), (587.33, e), (659.25, e), (587.33, q), (493.88, q),
            (523.25, q * 2.0), (0, q * 2.0),
        ]
        bass_C = [
            (130.81, q), (196.00, q), (130.81, q), (164.81, q),
            (174.61, q), (130.81, q), (174.61, q), (196.00, q),
            (196.00, q), (146.83, q), (196.00, q), (246.94, q),
            (130.81, q * 2.0), (0, q * 2.0),
        ]

        self._bgm_tracks = [
            (mel_A + mel_B + mel_A + mel_C, "sine", 0.14),
            (bass_A + bass_B + bass_A + bass_C, "triangle", 0.12),
        ]

    def _rebuild_all_audio(self):
        for key, track_spec in self._sfx_specs.items():
            self._sfx_cache[key] = self._mix_tracks_to_wav(track_spec)

        wav_bytes = self._mix_tracks_to_wav(self._bgm_tracks)
        with self._bgm_lock:
            was_playing = self._bgm_playing
            if was_playing:
                self._stop_bgm_locked()

            if not self._bgm_path:
                tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
                tmp.write(wav_bytes)
                tmp.close()
                self._bgm_path = tmp.name
            else:
                with open(self._bgm_path, "wb") as f:
                    f.write(wav_bytes)

            if was_playing and self.bgm_enabled and self.volume > 0:
                self._start_bgm_loop_locked()

    def set_volume(self, value):
        new_vol = max(0, min(100, int(float(value))))
        if new_vol == self.volume:
            return
        self.volume = new_vol
        self._rebuild_all_audio()
        self._sync_bgm_state()

    def _start_bgm_loop_locked(self):
        if os.name != "nt" or winsound is None or not self._bgm_path:
            return
        if self._bgm_playing or self.volume <= 0:
            return
        try:
            flags = winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP | winsound.SND_NODEFAULT
            winsound.PlaySound(self._bgm_path, flags)
            self._bgm_playing = True
        except Exception:
            self._bgm_playing = False

    def _stop_bgm_locked(self):
        if os.name != "nt" or winsound is None:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            pass
        self._bgm_playing = False

    def _sync_bgm_state(self):
        with self._bgm_lock:
            should_play = self.bgm_enabled and (self.volume > 0) and (time.monotonic() >= self._sfx_until_ts)
            if should_play and not self._bgm_playing:
                self._start_bgm_loop_locked()
            elif not should_play and self._bgm_playing:
                self._stop_bgm_locked()

    def _start_bgm_watcher(self):
        if os.name != "nt" or winsound is None:
            return

        def _watch():
            while not self._watcher_stop.is_set():
                self._sync_bgm_state()
                time.sleep(0.08)

        threading.Thread(target=_watch, daemon=True).start()

    def set_bgm_enabled(self, enabled):
        self.bgm_enabled = enabled
        self._sync_bgm_state()

    def play(self, sound_key):
        if not self.sfx_enabled or self.volume <= 0:
            return
        wav_data = self._sfx_cache.get(sound_key)
        if not wav_data:
            return

        if os.name == "nt" and winsound is not None:
            with self._bgm_lock:
                self._sfx_until_ts = time.monotonic() + 0.36
                self._stop_bgm_locked()

            def _worker():
                try:
                    winsound.PlaySound(wav_data, winsound.SND_MEMORY | winsound.SND_NODEFAULT)
                except Exception:
                    pass
                finally:
                    self._sync_bgm_state()

            threading.Thread(target=_worker, daemon=True).start()
        else:
            try:
                print("\a", end="", flush=True)
            except Exception:
                pass

    def shutdown(self):
        self._watcher_stop.set()
        with self._bgm_lock:
            self.bgm_enabled = False
            self._stop_bgm_locked()
        if self._bgm_path and os.path.exists(self._bgm_path):
            try:
                os.remove(self._bgm_path)
            except Exception:
                pass


class DetailedChibiLectureGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Walka o Plusy — Detailed Chibi Pixel Lecture")
        self.root.configure(bg="#18152b")
        self.root.resizable(True, True)
        self.root.geometry("1280x820")

        self.sound = RetroSoundEngine(initial_volume=60)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.is_fullscreen = False
        self.px = 5
        self.max_rounds = 15
        self.difficulty = "WYKLAD"
        self.answer_total_ms = 10000
        self.attendance_total_ms = 2200

        archetypes = [
            {
                "archetype": "red_boy",
                "skin": "#f7caa8",
                "skin_hi": "#ffe0c4",
                "cheek": "#df9bb4",
                "hair": "#6d4c3d",
                "hair_dark": "#472f25",
                "shirt": "#d63c2f",
                "shirt_dark": "#962218",
                "pants": "#4db8a8",
                "pants_dark": "#2d8276",
            },
            {
                "archetype": "beanie_dark",
                "skin": "#8a4b29",
                "skin_hi": "#c47647",
                "cheek": "#a85a34",
                "hair": "#9b7ede",
                "hair_dark": "#5f4599",
                "shirt": "#4b2382",
                "shirt_dark": "#2e1354",
                "pants": "#7ba4d9",
                "pants_dark": "#5275a6",
            },
            {
                "archetype": "blue_sweep",
                "skin": "#f7caa8",
                "skin_hi": "#ffe0c4",
                "cheek": "#df9bb4",
                "hair": "#4ea8de",
                "hair_dark": "#2b74a3",
                "shirt": "#f3f5fa",
                "shirt_dark": "#c5cde0",
                "pants": "#efe054",
                "pants_dark": "#bfb02c",
            },
            {
                "archetype": "hat_ranger",
                "skin": "#f7caa8",
                "skin_hi": "#ffe0c4",
                "cheek": "#df9bb4",
                "hair": "#664633",
                "hair_dark": "#422b1e",
                "shirt": "#499e8d",
                "shirt_dark": "#2d6e61",
                "pants": "#a3815b",
                "pants_dark": "#75593b",
            },
        ]

        bot_profiles = [
            ("Bartek", "Szybki Bartek", (130, 380), 0.78, 0),
            ("Ania", "Kujon Ania", (175, 510), 0.94, 2),
            ("Marek", "ChatGPT Marek", (220, 620), 0.96, 1),
            ("Kuba", "Nerwowy Kuba", (135, 395), 0.80, 0),
            ("Zosia", "Ścisła Zosia", (185, 530), 0.95, 2),
            ("Tomek", "Zaspany Tomek", (260, 680), 0.82, 3),
            ("Ola", "Błyskawica Ola", (145, 420), 0.90, 2),
            ("Piotr", "Analityk Piotr", (200, 560), 0.94, 3),
            ("Maja", "Pragmatyczka Maja", (170, 480), 0.90, 1),
            ("Leon", "Ryzykant Leon", (140, 405), 0.79, 0),
        ]

        row_ys = [44, 64, 84, 104]
        col_xs = [25, 57, 89, 121, 153]

        player_slot = (3, 2)
        bot_slots = [
            (3, 0),
            (3, 1),
            (3, 3),
            (3, 4),
            (2, 0),
            (2, 2),
            (2, 4),
            (1, 1),
            (1, 3),
            (0, 2),
        ]

        self.seats = []
        self.competitors = []
        bot_idx = 0
        filler_idx = 0

        for r_i, gy in enumerate(row_ys):
            for c_i, gx in enumerate(col_xs):
                prop_variant = (r_i * 5 + c_i) % 3
                anim_seed = (r_i * 7 + c_i * 11) % 32
                if (r_i, c_i) == player_slot:
                    arch = archetypes[0]
                    student = {
                        "id": "player",
                        "name": "Ty",
                        "short": "TY",
                        "pluses": 0,
                        "streak": 0,
                        "gx": gx,
                        "gy": gy,
                        "row": r_i,
                        "prop": 0,
                        "anim_seed": anim_seed,
                        "mood": "neutral",
                        "emote": "",
                        "emote_ttl": 0,
                        "is_player": True,
                        "is_filler": False,
                        **arch,
                    }
                    self.seats.append(student)
                    self.competitors.append(student)
                elif (r_i, c_i) in bot_slots:
                    short, full, spd, acc, a_idx = bot_profiles[bot_idx]
                    bot_idx += 1
                    arch = archetypes[a_idx]
                    student = {
                        "id": f"bot_{bot_idx}",
                        "name": full,
                        "short": short,
                        "pluses": 0,
                        "streak": 0,
                        "gx": gx,
                        "gy": gy,
                        "row": r_i,
                        "prop": prop_variant,
                        "anim_seed": anim_seed,
                        "mood": "neutral",
                        "emote": "",
                        "emote_ttl": 0,
                        "speed_range": spd,
                        "accuracy": acc,
                        "is_player": False,
                        "is_filler": False,
                        **arch,
                    }
                    self.seats.append(student)
                    self.competitors.append(student)
                else:
                    arch = archetypes[filler_idx % len(archetypes)]
                    filler_idx += 1
                    self.seats.append(
                        {
                            "id": f"filler_{filler_idx}",
                            "name": "Uczeń",
                            "short": "",
                            "pluses": 0,
                            "streak": 0,
                            "gx": gx,
                            "gy": gy,
                            "row": r_i,
                            "prop": prop_variant,
                            "anim_seed": anim_seed,
                            "mood": "neutral",
                            "emote": "",
                            "emote_ttl": 0,
                            "is_player": False,
                            "is_filler": True,
                            **arch,
                        }
                    )

        self.state = "menu"
        self.round = 0
        self.deck = []
        self.attendance_rounds = set()
        self.attendance_key = None
        self.attendance_timer_id = None
        self.attendance_left_ms = 0
        self.attendance_player_checked = False
        self.current_q = None
        self.is_bonus_round = False
        self.raised_id = None
        self.active_bot = None
        self.active_bot_stolen = False
        self.reopen_after_miss = False
        self.false_start_locked = False
        self.stolen_streak = 0
        self.scheduled_ids = []
        self.answer_timer_id = None
        self.reading_timer_id = None
        self.reading_total_ms = 2400
        self.reading_left_ms = 0
        self.answer_left_ms = 0
        self.player_hits = 0
        self.player_attempts = 0
        self.player_streak = 0
        self.best_streak = 0
        self.prof_mood = "neutral"
        self.bubble_msg = "WYBIERZ RUNDY I POZIOM, A POTEM KLIKNIJ START"
        self.status_msg = "Co 5. runda za +2 • Szybka lista obecności • created by BAGI"
        self.anim_frame = 0
        self.plus_popups = []
        self._resize_after_id = None
        self._vol_after_id = None

        self._build_ui()
        self.render_leaderboard()
        self._apply_scale_from_window()
        self.draw_scene()
        self._loop_anim()

        self.root.bind("<Configure>", self._on_window_configure)
        self.root.bind("<KeyPress>", self._on_key_press)
        self.root.bind("<F11>", lambda e: self.toggle_fullscreen())
        self.root.bind("<Escape>", lambda e: self.exit_fullscreen())
        self.root.bind("m", lambda e: self.toggle_sfx())
        self.root.bind("M", lambda e: self.toggle_sfx())
        self.root.bind("b", lambda e: self.toggle_bgm())
        self.root.bind("B", lambda e: self.toggle_bgm())
        self.root.bind("+", lambda e: self._nudge_volume(10))
        self.root.bind("=", lambda e: self._nudge_volume(10))
        self.root.bind("-", lambda e: self._nudge_volume(-10))

    def _on_close(self):
        self.sound.shutdown()
        self.root.destroy()

    def _on_key_press(self, event):
        if self.state == "attendance":
            pressed = (event.keysym or "").upper()
            if self.attendance_key and pressed == self.attendance_key:
                self._handle_attendance_hit()
            elif len(pressed) == 1 and pressed.isalnum() and pressed not in ("M", "B"):
                player = next(s for s in self.competitors if s.get("is_player"))
                self.set_emote(player, "!", 14)
                self.sound.play("foul")
                self.status_msg = f"Zły klawisz ({pressed}) — kliknij [{self.attendance_key}]"
                self.lbl_status.config(text=self.status_msg)
            return

        if event.keysym == "space":
            self.handle_space_key()
        elif event.char == "1":
            self.submit_player_answer(0)
        elif event.char == "2":
            self.submit_player_answer(1)
        elif event.char == "3":
            self.submit_player_answer(2)

    def _build_ui(self):
        self.outer = tk.Frame(self.root, bg="#18152b")
        self.outer.pack(fill="both", expand=True)

        self.wrapper = tk.Frame(self.outer, bg="#18152b")
        self.wrapper.pack(fill="both", expand=True, padx=16, pady=12)

        self.top = tk.Frame(
            self.wrapper,
            bg="#26243d",
            padx=14,
            pady=8,
            highlightthickness=2,
            highlightbackground="#46426e",
        )
        self.top.pack(fill="x", pady=(0, 10))

        self.lbl_title = tk.Label(
            self.top,
            text="METODY ILOŚCIOWE",
            bg="#26243d",
            fg="#f4f1de",
            font=("Consolas", 12, "bold"),
        )
        self.lbl_title.pack(side="left")

        self.lbl_credit = tk.Label(
            self.top,
            text="created by BAGI",
            bg="#26243d",
            fg="#9a94c7",
            font=("Consolas", 10, "italic"),
        )
        self.lbl_credit.pack(side="left", padx=(10, 0))

        self.btn_fs = tk.Button(
            self.top,
            text="[F11] FULL",
            bg="#353254",
            fg="#f4f1de",
            activebackground="#484473",
            activeforeground="#ffffff",
            font=("Consolas", 9, "bold"),
            relief="flat",
            padx=8,
            pady=4,
            command=self.toggle_fullscreen,
        )
        self.btn_fs.pack(side="right")

        self.btn_bgm = tk.Button(
            self.top,
            text="[B] BGM",
            bg="#3d3566",
            fg="#e0d9ff",
            activebackground="#524887",
            activeforeground="#ffffff",
            font=("Consolas", 9, "bold"),
            relief="flat",
            padx=8,
            pady=4,
            command=self.toggle_bgm,
        )
        self.btn_bgm.pack(side="right", padx=(0, 6))

        self.btn_snd = tk.Button(
            self.top,
            text="[M] SFX",
            bg="#2d5a4c",
            fg="#d8f3dc",
            activebackground="#3a7361",
            activeforeground="#ffffff",
            font=("Consolas", 9, "bold"),
            relief="flat",
            padx=8,
            pady=4,
            command=self.toggle_sfx,
        )
        self.btn_snd.pack(side="right", padx=(0, 6))

        self.vol_box = tk.Frame(self.top, bg="#26243d")
        self.vol_box.pack(side="right", padx=(0, 10))

        self.lbl_vol = tk.Label(
            self.vol_box,
            text=f"VOL:{self.sound.volume:3d}",
            bg="#26243d",
            fg="#ffd166",
            font=("Consolas", 9, "bold"),
            width=7,
            anchor="e",
        )
        self.lbl_vol.pack(side="left", padx=(0, 2))

        self.scale_vol = tk.Scale(
            self.vol_box,
            from_=0,
            to=100,
            orient="horizontal",
            showvalue=False,
            length=80,
            sliderlength=12,
            bg="#26243d",
            fg="#f4f1de",
            troughcolor="#161426",
            activebackground="#ffd166",
            highlightthickness=0,
            bd=0,
            command=self._on_volume_slider,
        )
        self.scale_vol.set(self.sound.volume)
        self.scale_vol.pack(side="left")

        self.lbl_streak = tk.Label(
            self.top,
            text="",
            bg="#26243d",
            fg="#ff9f1c",
            font=("Consolas", 10, "bold"),
        )
        self.lbl_streak.pack(side="right", padx=(0, 10))

        self.lbl_round = tk.Label(
            self.top,
            text=f"RUNDA 0/{self.max_rounds}",
            bg="#26243d",
            fg="#8ecae6",
            font=("Consolas", 12, "bold"),
        )
        self.lbl_round.pack(side="right", padx=(0, 12))

        self.lbl_clock = tk.Label(
            self.top,
            text="08:00",
            bg="#26243d",
            fg="#ffd166",
            font=("Consolas", 12, "bold"),
        )
        self.lbl_clock.pack(side="right", padx=(0, 12))

        self.main = tk.Frame(self.wrapper, bg="#18152b")
        self.main.pack(fill="both", expand=True)

        self.left = tk.Frame(self.main, bg="#18152b")
        self.left.pack(side="left", fill="both", expand=True, padx=(0, 14))

        self.canvas_holder = tk.Frame(self.left, bg="#18152b")
        self.canvas_holder.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.canvas_holder,
            width=GRID_W * self.px,
            height=GRID_H * self.px,
            bg="#c8d5e8",
            highlightthickness=2,
            highlightbackground="#46426e",
        )
        self.canvas.place(relx=0.5, rely=0.5, anchor="center")

        self.panel = tk.Frame(
            self.left,
            bg="#26243d",
            padx=16,
            pady=12,
            highlightthickness=2,
            highlightbackground="#46426e",
        )
        self.panel.pack(fill="x", pady=(10, 0))

        self.lbl_status = tk.Label(
            self.panel,
            text=self.status_msg,
            bg="#26243d",
            fg="#ffd166",
            font=("Consolas", 11, "bold"),
        )
        self.lbl_status.pack(pady=(0, 8))

        self.menu_controls = tk.Frame(self.panel, bg="#26243d")
        self.menu_controls.pack()

        self.rounds_bar = tk.Frame(self.menu_controls, bg="#26243d")
        self.rounds_bar.pack(side="left", padx=(0, 10))

        tk.Label(
            self.rounds_bar,
            text="RUNDY:",
            bg="#26243d",
            fg="#8ecae6",
            font=("Consolas", 10, "bold"),
        ).pack(side="left", padx=(0, 4))

        self.round_choice_buttons = {}
        for r_opt in (10, 15, 20):
            rb = tk.Button(
                self.rounds_bar,
                text=str(r_opt),
                bg="#ffd166" if r_opt == self.max_rounds else "#353254",
                fg="#18152b" if r_opt == self.max_rounds else "#f4f1de",
                activebackground="#ffe099",
                font=("Consolas", 10, "bold"),
                relief="flat",
                padx=9,
                pady=6,
                command=lambda val=r_opt: self.set_round_count(val),
            )
            rb.pack(side="left", padx=2)
            self.round_choice_buttons[r_opt] = rb

        self.diff_bar = tk.Frame(self.menu_controls, bg="#26243d")
        self.diff_bar.pack(side="left", padx=(0, 12))

        tk.Label(
            self.diff_bar,
            text="POZIOM:",
            bg="#26243d",
            fg="#8ecae6",
            font=("Consolas", 10, "bold"),
        ).pack(side="left", padx=(0, 4))

        self.diff_choice_buttons = {}
        for d_key in ("LUZ", "WYKLAD", "EGZAMIN"):
            active = d_key == self.difficulty
            db = tk.Button(
                self.diff_bar,
                text=d_key,
                bg="#8ecae6" if active else "#353254",
                fg="#18152b" if active else "#f4f1de",
                activebackground="#a8dadc",
                font=("Consolas", 10, "bold"),
                relief="flat",
                padx=9,
                pady=6,
                command=lambda key=d_key: self.set_difficulty(key),
            )
            db.pack(side="left", padx=2)
            self.diff_choice_buttons[d_key] = db

        self.btn_start = tk.Button(
            self.menu_controls,
            text="> START WYKŁADU <",
            bg="#ffd166",
            fg="#18152b",
            activebackground="#ffe099",
            font=("Consolas", 12, "bold"),
            relief="flat",
            padx=20,
            pady=8,
            command=self.start_lecture,
        )
        self.btn_start.pack(side="left")

        self.btn_hand = tk.Button(
            self.panel,
            text="[SPACJA] PODNIEŚ RĘKĘ",
            bg="#ffd166",
            fg="#18152b",
            activebackground="#ffe099",
            disabledforeground="#7d789e",
            font=("Consolas", 12, "bold"),
            relief="flat",
            padx=28,
            pady=10,
            command=self.handle_space_key,
        )

        self.time_canvas = tk.Canvas(self.panel, width=800, height=18, bg="#18152b", highlightthickness=0)
        self.ans_frame = tk.Frame(self.panel, bg="#26243d")
        self.ans_buttons = []
        for idx in range(3):
            btn = tk.Button(
                self.ans_frame,
                text="",
                bg="#353254",
                fg="#f4f1de",
                activebackground="#484473",
                activeforeground="#ffffff",
                disabledforeground="#ffffff",
                font=("Consolas", 11, "bold"),
                relief="flat",
                anchor="w",
                padx=14,
                pady=7,
                command=lambda i=idx: self.submit_player_answer(i),
            )
            btn.pack(fill="x", pady=2)
            self.ans_buttons.append(btn)

        self.side = tk.Frame(
            self.main,
            bg="#26243d",
            width=310,
            padx=12,
            pady=12,
            highlightthickness=2,
            highlightbackground="#46426e",
        )
        self.side.pack(side="left", fill="y")
        self.side.pack_propagate(False)

        self.lbl_board_title = tk.Label(
            self.side,
            text="TABLICA PLUSÓW",
            bg="#26243d",
            fg="#f4f1de",
            font=("Consolas", 12, "bold"),
        )
        self.lbl_board_title.pack(pady=(0, 8))

        self.board_frame = tk.Frame(self.side, bg="#26243d")
        self.board_frame.pack(fill="both", expand=True)

    def _build_shuffled_deck(self, num_rounds):
        sampled = random.sample(QUESTIONS_DB, k=min(num_rounds, len(QUESTIONS_DB)))
        deck = []
        recent_correct_indices = []

        for raw_q in sampled:
            opts = list(raw_q["opts"])
            correct_text = opts[raw_q["correct"]]

            best_order = None
            for _ in range(12):
                candidate = list(opts)
                random.shuffle(candidate)
                c_idx = candidate.index(correct_text)
                best_order = (candidate, c_idx)
                if len(recent_correct_indices) >= 2 and (
                    recent_correct_indices[-1] == recent_correct_indices[-2] == c_idx
                ):
                    continue
                break

            shuffled_opts, new_correct = best_order
            recent_correct_indices.append(new_correct)
            deck.append(
                {
                    "cat": raw_q["cat"],
                    "q": raw_q["q"],
                    "opts": shuffled_opts,
                    "correct": new_correct,
                }
            )

        return deck

    def _pick_attendance_rounds(self, num_rounds):
        candidates = [r for r in range(3, num_rounds) if r % 5 != 0]
        if not candidates:
            candidates = [r for r in range(2, num_rounds + 1)]
        if not candidates:
            return set()

        first = random.choice(candidates)
        picked = [first]

        if num_rounds >= 15 and random.random() < 0.25:
            far_candidates = [r for r in candidates if abs(r - first) >= 3]
            if far_candidates:
                picked.append(random.choice(far_candidates))

        return set(picked)

    def _diff_cfg(self):
        return DIFFICULTY_PRESETS.get(self.difficulty, DIFFICULTY_PRESETS["WYKLAD"])

    def set_round_count(self, count):
        self.max_rounds = count
        for r_opt, btn in self.round_choice_buttons.items():
            if r_opt == count:
                btn.config(bg="#ffd166", fg="#18152b")
            else:
                btn.config(bg="#353254", fg="#f4f1de")
        self.lbl_round.config(text=f"RUNDA 0/{self.max_rounds}")
        self.status_msg = f"{self.max_rounds} rund • Poziom {self.difficulty} • created by BAGI"
        self.lbl_status.config(text=self.status_msg)
        self.sound.play("hand_player")

    def set_difficulty(self, diff_key):
        if diff_key not in DIFFICULTY_PRESETS:
            return
        self.difficulty = diff_key
        for d_key, btn in self.diff_choice_buttons.items():
            if d_key == diff_key:
                btn.config(bg="#8ecae6", fg="#18152b")
            else:
                btn.config(bg="#353254", fg="#f4f1de")
        self.status_msg = f"{self.max_rounds} rund • Poziom {self.difficulty} • created by BAGI"
        self.lbl_status.config(text=self.status_msg)
        self.sound.play("hand_player")

    def _nudge_volume(self, delta):
        new_v = max(0, min(100, self.sound.volume + delta))
        self.scale_vol.set(new_v)

    def _on_volume_slider(self, val):
        vol_int = int(float(val))
        self.lbl_vol.config(text=f"VOL:{vol_int:3d}")
        if self._vol_after_id is not None:
            self.root.after_cancel(self._vol_after_id)
        self._vol_after_id = self.root.after(45, lambda v=vol_int: self._apply_volume(v))

    def _apply_volume(self, vol_int):
        self._vol_after_id = None
        self.sound.set_volume(vol_int)

    def toggle_sfx(self):
        self.sound.sfx_enabled = not self.sound.sfx_enabled
        if self.sound.sfx_enabled:
            self.btn_snd.config(text="[M] SFX", bg="#2d5a4c", fg="#d8f3dc")
            self.sound.play("hand_player")
        else:
            self.btn_snd.config(text="[M] OFF", bg="#4a2c38", fg="#f4d3d8")

    def toggle_bgm(self):
        new_state = not self.sound.bgm_enabled
        self.sound.set_bgm_enabled(new_state)
        if new_state:
            self.btn_bgm.config(text="[B] BGM", bg="#3d3566", fg="#e0d9ff")
        else:
            self.btn_bgm.config(text="[B] OFF", bg="#4a2c38", fg="#f4d3d8")

    def _on_window_configure(self, event):
        if event.widget is not self.root:
            return
        if self._resize_after_id is not None:
            self.root.after_cancel(self._resize_after_id)
        self._resize_after_id = self.root.after(40, self._apply_scale_from_window)

    def _apply_scale_from_window(self):
        self._resize_after_id = None
        win_w = max(800, self.root.winfo_width())
        win_h = max(550, self.root.winfo_height())

        side_w = max(270, min(420, int(win_w * 0.22)))
        self.side.config(width=side_w)

        avail_w = max(420, win_w - side_w - 68)
        avail_h = max(260, win_h - 290)

        scale_w = avail_w / GRID_W
        scale_h = avail_h / GRID_H
        new_px = max(3, min(10, int(min(scale_w, scale_h))))

        cw = GRID_W * new_px
        ch = GRID_H * new_px
        self.canvas.config(width=cw, height=ch)

        bar_w = max(360, cw - 20)
        self.time_canvas.config(width=bar_w, height=18)

        font_scale = max(0.95, new_px / 4.5)
        h1 = max(10, int(11 * font_scale))
        h2 = max(10, int(11 * font_scale))
        h3 = max(9, int(10 * font_scale))

        self.lbl_title.config(font=("Consolas", h1, "bold"))
        self.lbl_credit.config(font=("Consolas", max(9, int(10 * font_scale)), "italic"))
        self.lbl_round.config(font=("Consolas", h1, "bold"))
        self.lbl_clock.config(font=("Consolas", h1, "bold"))
        self.lbl_status.config(font=("Consolas", h2, "bold"))
        self.lbl_board_title.config(font=("Consolas", h2, "bold"))
        self.btn_start.config(font=("Consolas", h2, "bold"))
        self.btn_hand.config(font=("Consolas", h2, "bold"))
        for b in self.ans_buttons:
            b.config(font=("Consolas", h3, "bold"))

        if new_px != self.px:
            self.px = new_px
            self.render_leaderboard()
            self.draw_scene()

    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)
        self.btn_fs.config(text="[ESC] OKNO" if self.is_fullscreen else "[F11] FULL")
        self.root.after(80, self._apply_scale_from_window)

    def exit_fullscreen(self):
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.root.attributes("-fullscreen", False)
            self.btn_fs.config(text="[F11] FULL")
            self.root.after(80, self._apply_scale_from_window)

    def _px(self, gx, gy, gw, gh, fill, outline=""):
        p = self.px
        self.canvas.create_rectangle(
            gx * p,
            gy * p,
            (gx + gw) * p,
            (gy + gh) * p,
            fill=fill,
            outline=outline,
            width=1 if outline else 0,
        )

    def _draw_wall_clock(self, cx, cy):
        self._px(cx - 4, cy - 3, 8, 6, OUTLINE)
        self._px(cx - 3, cy - 4, 6, 8, OUTLINE)
        self._px(cx - 3, cy - 3, 6, 6, "#f8f9fa")
        self._px(cx - 2, cy - 2, 4, 4, "#fffdf7")
        self._px(cx, cy - 3, 1, 1, OUTLINE)
        self._px(cx, cy + 2, 1, 1, OUTLINE)
        self._px(cx - 3, cy, 1, 1, OUTLINE)
        self._px(cx + 2, cy, 1, 1, OUTLINE)
        hand_offsets = [(0, -2), (2, -2), (2, 0), (2, 2), (0, 2), (-2, 2), (-2, 0), (-2, -2)]
        hx, hy = hand_offsets[self.round % len(hand_offsets)]
        self._px(cx, cy - 1, 1, 2, OUTLINE)
        self._px(cx + hx // 2, cy + hy // 2, 1, 1, "#d63c2f")

    def _draw_bookshelf(self, bx, by):
        books_row_1 = [
            (0, 5, "#d63c2f", "#962218"),
            (2, 6, "#4ea8de", "#2b74a3"),
            (4, 4, "#74c69d", "#4b9672"),
            (6, 6, "#f2cc8f", "#c49d62"),
            (8, 5, "#9b7ede", "#5f4599"),
            (10, 4, "#e07a5f", "#b0563e"),
        ]
        books_row_2 = [
            (1, 5, "#499e8d", "#2d6e61"),
            (3, 6, "#d9534f", "#a83835"),
            (5, 4, "#7b9acc", "#536f9c"),
            (7, 5, "#efe054", "#bfb02c"),
            (9, 6, "#c77dff", "#934fd1"),
        ]

        for dx, bh, col_main, col_dark in books_row_1:
            self._px(bx + dx, by - bh, 2, bh, col_main, outline=OUTLINE)
            self._px(bx + dx + 1, by - bh + 1, 1, bh - 2, col_dark)
        self._px(bx - 1, by, 14, 2, "#8d5b32", outline=OUTLINE)
        self._px(bx, by, 12, 1, "#b07d4f")

        by2 = by + 9
        for dx, bh, col_main, col_dark in books_row_2:
            self._px(bx + dx, by2 - bh, 2, bh, col_main, outline=OUTLINE)
            self._px(bx + dx + 1, by2 - bh + 1, 1, bh - 2, col_dark)
        self._px(bx - 1, by2, 14, 2, "#8d5b32", outline=OUTLINE)
        self._px(bx, by2, 12, 1, "#b07d4f")

    def _draw_window_plant(self, px, py):
        sway = 1 if (self.anim_frame // 16) % 2 == 0 else 0
        self._px(px - 2 + sway, py - 5, 3, 2, "#52b788", outline=OUTLINE)
        self._px(px + 2 + sway, py - 5, 3, 2, "#40916c", outline=OUTLINE)
        self._px(px + sway, py - 7, 3, 3, "#74c69d", outline=OUTLINE)
        self._px(px + 1 + sway, py - 4, 1, 2, "#2d6a4f")
        self._px(px, py - 2, 3, 1, "#4a321f")
        self._px(px - 1, py - 1, 5, 1, "#e07a5f", outline=OUTLINE)
        self._px(px, py, 3, 3, "#c85a3d", outline=OUTLINE)
        self._px(px + 2, py, 1, 3, "#9c422a")

    def _draw_desk_props(self, s, desk_y):
        gx = s["gx"]
        prop = s.get("prop", 0)
        self._px(gx - 8, desk_y - 1, 6, 2, "#f8f9fa", outline=OUTLINE)
        self._px(gx - 7, desk_y - 1, 1, 1, "#4ea8de")
        if prop == 0:
            self._px(gx + 2, desk_y - 1, 4, 1, "#ffd166")
            self._px(gx + 6, desk_y - 1, 1, 1, "#f7caa8")
        elif prop == 1:
            self._px(gx + 4, desk_y - 3, 3, 3, "#8ecae6", outline=OUTLINE)
            self._px(gx + 4, desk_y - 3, 3, 1, "#caf0f8")
        else:
            self._px(gx + 2, desk_y - 1, 5, 2, "#cdb4db", outline=OUTLINE)

    def _draw_professor(self, kx, ky):
        phase = self.anim_frame
        bob = -1 if (self.state in ("reading", "attendance") and (phase // 6) % 2 == 0) else 0
        if self.prof_mood == "happy":
            bob = -1 if (phase // 5) % 2 == 0 else 0

        self._px(kx - 2, ky + 7, 15, 7, "#6c757d", outline=OUTLINE)
        self._px(kx - 1, ky + 8, 13, 1, "#adb5bd")

        self._px(kx + 2, ky - 6 + bob, 9, 13, OUTLINE)
        self._px(kx + 3, ky + 1 + bob, 7, 6, "#14161f")
        self._px(kx + 5, ky + 1 + bob, 3, 5, "#07080c")
        self._px(kx + 6, ky + 2 + bob, 1, 3, "#e63946")

        if self.state in ("reading", "attendance"):
            arm_dy = -2 if (phase // 5) % 2 == 0 else 0
            self._px(kx, ky + arm_dy + bob, 2, 3, "#14161f", outline=OUTLINE)
            self._px(kx, ky - 1 + arm_dy + bob, 2, 1, "#f4a261")
        elif self.prof_mood == "happy":
            self._px(kx, ky - 3 + bob, 2, 4, "#14161f", outline=OUTLINE)
            self._px(kx, ky - 4 + bob, 2, 1, "#ffd166")

        self._px(kx + 3, ky - 5 + bob, 7, 6, "#f4a261")
        self._px(kx + 8, ky - 5 + bob, 2, 6, "#d4844a")
        self._px(kx + 3, ky - 7 + bob, 7, 2, "#090a0f")
        self._px(kx + 4, ky - 5 + bob, 1, 2, "#090a0f")
        self._px(kx + 7, ky - 5 + bob, 1, 2, "#090a0f")
        self._px(kx + 9, ky - 5 + bob, 1, 1, "#090a0f")

        self._px(kx + 5, ky - 2 + bob, 1, 2, OUTLINE)
        self._px(kx + 8, ky - 2 + bob, 1, 2, OUTLINE)
        if self.state in ("reading", "attendance") and (phase // 4) % 2 == 0:
            self._px(kx + 6, ky - 1 + bob, 2, 1, "#8d0801")

    def _draw_detailed_chibi(self, s, x, y, raised=False, phase_offset=0):
        arch = s["archetype"]
        skin = s["skin"]
        skin_hi = s["skin_hi"]
        cheek = s["cheek"]
        hair = s["hair"]
        hair_dark = s["hair_dark"]
        shirt = s["shirt"]
        shirt_dark = s["shirt_dark"]
        pants = s["pants"]
        pants_dark = s["pants_dark"]
        mood = s.get("mood", "neutral")

        local_frame = (self.anim_frame + phase_offset) % 64
        blinking = (local_frame in (29, 30)) and mood == "neutral" and not raised
        look_shift = 1 if (44 <= local_frame <= 54 and not raised and mood == "neutral") else 0

        idle_bob = -1 if (local_frame // 16) % 2 == 1 and not raised else 0
        hy = y + idle_bob

        self._px(x - 6, hy - 14, 12, 18 - idle_bob, OUTLINE)
        self._px(x - 7, hy - 11, 14, 13, OUTLINE)
        if raised:
            self._px(x + 6, hy - 16, 4, 11, OUTLINE)

        self._px(x - 5, hy - 11, 3, 7, skin_hi)
        self._px(x - 2, hy - 11, 4, 7, skin)
        self._px(x + 2, hy - 11, 3, 7, cheek)

        if mood == "happy":
            self._px(x - 2, hy - 8, 1, 1, OUTLINE)
            self._px(x + 2, hy - 8, 1, 1, OUTLINE)
            self._px(x - 1, hy - 5, 3, 1, OUTLINE)
        elif mood == "oops":
            self._px(x - 3, hy - 9, 2, 1, OUTLINE)
            self._px(x + 2, hy - 9, 2, 1, OUTLINE)
            self._px(x - 2, hy - 8, 1, 2, OUTLINE)
            self._px(x + 2, hy - 8, 1, 2, OUTLINE)
            self._px(x - 1, hy - 5, 2, 1, OUTLINE)
        elif blinking:
            self._px(x - 2, hy - 7, 1, 1, OUTLINE)
            self._px(x + 2, hy - 7, 1, 1, OUTLINE)
            self._px(x, hy - 6, 1, 1, cheek)
        else:
            self._px(x - 2 + look_shift, hy - 8, 1, 2, OUTLINE)
            self._px(x + 2 + look_shift, hy - 8, 1, 2, OUTLINE)
            self._px(x, hy - 6, 1, 1, cheek)

        if arch == "red_boy":
            self._px(x - 6, hy - 14, 7, 3, hair)
            self._px(x + 1, hy - 14, 5, 3, hair_dark)
            self._px(x - 5, hy - 15, 3, 1, hair)
            self._px(x - 2, hy - 15, 2, 1, hair_dark)
            self._px(x - 5, hy - 11, 1, 2, hair)
        elif arch == "beanie_dark":
            for dx in range(-6, 6, 2):
                stripe_c = hair if ((dx + 6) // 2) % 2 == 0 else hair_dark
                self._px(x + dx, hy - 14, 2, 3, stripe_c)
            self._px(x - 6, hy - 11, 12, 1, OUTLINE)
        elif arch == "blue_sweep":
            self._px(x - 6, hy - 14, 7, 3, hair)
            self._px(x + 1, hy - 14, 5, 3, hair_dark)
            self._px(x - 6, hy - 11, 2, 5, hair)
            self._px(x + 4, hy - 11, 2, 5, hair_dark)
            self._px(x + 3, hy - 11, 2, 2, hair)
        else:
            self._px(x - 5, hy - 15, 10, 2, hair)
            self._px(x - 7, hy - 13, 14, 2, hair_dark)
            self._px(x - 6, hy - 13, 12, 1, hair)
            self._px(x - 5, hy - 11, 10, 1, shirt_dark)

        self._px(x - 5, hy - 4, 4, 4 - idle_bob, shirt)
        self._px(x - 1, hy - 4, 3, 4 - idle_bob, shirt)
        self._px(x + 2, hy - 4, 3, 4 - idle_bob, shirt_dark)
        if arch == "blue_sweep":
            self._px(x - 1, hy - 4, 2, 1, pants_dark)
        elif arch == "hat_ranger":
            self._px(x - 4, hy - 3, 1, 3, pants_dark)
            self._px(x + 3, hy - 3, 1, 3, pants_dark)

        left_arm_dy = -1 if (self.state == "reading" and (local_frame // 6) % 2 == 0) else 0
        self._px(x - 7, hy - 4 + left_arm_dy, 2, 2, shirt)
        self._px(x - 7, hy - 2 + left_arm_dy, 2, 2, skin_hi)

        if not raised:
            ready_dy = -1 if (self.state == "racing" and not s["is_filler"] and (local_frame // 4) % 2 == 0) else 0
            self._px(x + 5, hy - 4 + ready_dy, 2, 2, shirt_dark)
            self._px(x + 5, hy - 2 + ready_dy, 2, 2, skin)
        else:
            wave_dx = 1 if (self.anim_frame // 5) % 2 == 0 else 0
            self._px(x + 5, hy - 4, 2, 2, shirt_dark)
            self._px(x + 7 + wave_dx, hy - 13, 2, 9, skin)
            self._px(x + 7 + wave_dx, hy - 13, 1, 9, skin_hi)
            self._px(x + 6 + wave_dx, hy - 15, 3, 2, "#ffd166")

        self._px(x - 5, y, 4, 2, pants)
        self._px(x - 1, y, 6, 2, pants_dark)
        self._px(x - 5, y + 2, 3, 1, pants_dark)
        self._px(x + 2, y + 2, 3, 1, OUTLINE)

    def set_emote(self, student, text, ttl=26):
        student["emote"] = text
        student["emote_ttl"] = ttl

    def spawn_plus_popup(self, student, amount=1):
        self.plus_popups.append(
            {
                "gx": float(student["gx"]),
                "gy": float(student["gy"] - 19),
                "text": f"+{amount}",
                "life": 28,
            }
        )

    def _update_popups_and_emotes(self):
        alive = []
        for p in self.plus_popups:
            p["gy"] -= 0.45
            p["life"] -= 1
            if p["life"] > 0:
                alive.append(p)
        self.plus_popups = alive

        for s in self.seats:
            if s.get("emote_ttl", 0) > 0:
                s["emote_ttl"] -= 1
                if s["emote_ttl"] <= 0:
                    s["emote"] = ""

    def draw_scene(self):
        c = self.canvas
        p = self.px
        c.delete("all")

        f_sm = max(8, int(p * 2.2))
        f_md = max(11, int(p * 3.0))
        f_pop = max(13, int(p * 3.6))

        self._px(0, 0, GRID_W, 35, "#c5d3e8")
        self._px(0, 35, GRID_W, 18, "#b6c7df")
        self._px(0, 53, GRID_W, 18, "#aebfd9")
        self._px(0, 71, GRID_W, 18, "#a3b5d1")
        self._px(0, 89, GRID_W, GRID_H - 89, "#98abc9")
        self._px(0, 34, GRID_W, 2, "#7c8ea8")

        self._px(14, 19, 28, 26, "#dbe7f5")
        self._px(28, 45, 36, 30, "#cfdceb")

        for wx in (3, 17):
            self._px(wx, 4, 11, 15, OUTLINE)
            self._px(wx + 1, 5, 9, 13, "#8ecae6")
            self._px(wx + 2, 7, 3, 2, "#f4f1de")
            self._px(wx + 6, 9, 3, 2, "#f4f1de")
            self._px(wx, 19, 12, 2, "#8d99ae")
        self._draw_window_plant(21, 16)

        self._draw_wall_clock(34, 9)
        board_border = "#ff9f1c" if self.state == "attendance" else ("#ffd166" if self.is_bonus_round else "#6b442a")
        self._px(40, 3, 95, 22, board_border, outline=OUTLINE)
        self._px(42, 5, 91, 18, "#1e4637")
        self._px(42, 22, 91, 1, "#d8f3dc")
        self._draw_bookshelf(139, 14)

        if self.state == "attendance" and self.attendance_key:
            secs_att = max(0.0, self.attendance_left_ms / 1000.0)
            c.create_text(
                89.5 * p,
                7.5 * p,
                text=f"LISTA OBECNOŚCI • {secs_att:.1f}s",
                fill="#ffb703",
                font=("Consolas", f_sm, "bold"),
            )
            c.create_text(
                89.5 * p,
                14.5 * p,
                text=f"WCIŚNIJ [ {self.attendance_key} ]  (+1)",
                fill="#ffffff",
                width=85 * p,
                justify="center",
                font=("Consolas", f_md, "bold"),
            )
            self._px(44, 25, 87, 6, "#ffd166", outline=OUTLINE)
            c.create_text(
                89.5 * p,
                28 * p,
                text=self.bubble_msg,
                fill=OUTLINE,
                font=("Consolas", f_sm, "bold"),
            )
        elif self.current_q and self.state not in ("menu", "game_over"):
            secs_read = max(0.0, self.reading_left_ms / 1000.0)
            bonus_tag = " • BONUS +2" if self.is_bonus_round else ""
            badge_txt = (
                f"{self.current_q['cat']}{bonus_tag} • CZYTA ({secs_read:.1f}s)"
                if self.state == "reading"
                else f"{self.current_q['cat']}{bonus_tag}"
            )
            c.create_text(
                89.5 * p,
                7.5 * p,
                text=badge_txt,
                fill="#ffd166" if (self.state == "reading" or self.is_bonus_round) else "#b7e4c7",
                font=("Consolas", f_sm, "bold"),
            )
            c.create_text(
                89.5 * p,
                14.5 * p,
                text=self.current_q["q"],
                fill="#ffffff",
                width=85 * p,
                justify="center",
                font=("Consolas", f_md, "bold"),
            )
            self._px(44, 25, 87, 6, "#fff3b0", outline=OUTLINE)
            c.create_text(
                89.5 * p,
                28 * p,
                text=self.bubble_msg,
                fill=OUTLINE,
                font=("Consolas", f_sm, "bold"),
            )
        else:
            c.create_text(
                89.5 * p,
                14 * p,
                text=self.bubble_msg,
                fill="#ffffff",
                width=85 * p,
                justify="center",
                font=("Consolas", f_md, "bold"),
            )

        self._draw_professor(158, 17)

        bob_active = (self.anim_frame // 6) % 2 == 0
        for s in self.seats:
            raised = self.raised_id == s["id"]
            is_pl = bool(s.get("is_player"))
            dy = -2 if (raised and bob_active) else 0
            x, y = s["gx"], s["gy"] + dy

            if raised:
                self._px(x - 10, y - 18, 20, 24, "", outline="#ffd166")
            elif is_pl:
                self._px(x - 10, y - 17, 20, 23, "", outline="#4ea8de")

            self._draw_detailed_chibi(s, x, y, raised=raised, phase_offset=s["anim_seed"])

            desk_y = s["gy"] + 3
            self._px(x - 11, desk_y, 22, 3, "#8d5b32", outline=OUTLINE)
            self._px(x - 10, desk_y + 1, 20, 1, "#b07d4f")
            self._px(x - 9, desk_y + 3, 2, 4, "#4a321f")
            self._px(x + 7, desk_y + 3, 2, 4, "#4a321f")
            self._draw_desk_props(s, desk_y)

            if not s["is_filler"]:
                label_bg = "#1d3557" if is_pl else "#f8f9fa"
                label_fg = "#ffffff" if is_pl else OUTLINE
                lbl_txt = f"{s['short']} +{s['pluses']}"
                self._px(x - 10, s["gy"] + 7, 20, 4, label_bg, outline=OUTLINE if not is_pl else "#8ecae6")
                c.create_text(
                    s["gx"] * p,
                    (s["gy"] + 9.2) * p,
                    text=lbl_txt,
                    fill=label_fg,
                    font=("Consolas", f_sm, "bold"),
                )

            if s.get("emote"):
                ex = s["gx"] * p
                ey = (s["gy"] - 17.5) * p
                c.create_text(ex + 1, ey + 1, text=s["emote"], fill=OUTLINE, font=("Consolas", f_sm, "bold"))
                c.create_text(ex, ey, text=s["emote"], fill="#ffd166", font=("Consolas", f_sm, "bold"))

        for pop in self.plus_popups:
            px_x = pop["gx"] * p
            px_y = pop["gy"] * p
            color = "#2a9d8f" if pop["life"] > 8 else "#e76f51"
            c.create_text(px_x + 2, px_y + 2, text=pop["text"], fill=OUTLINE, font=("Consolas", f_pop, "bold"))
            c.create_text(px_x, px_y, text=pop["text"], fill=color, font=("Consolas", f_pop, "bold"))

    def _reset_moods(self):
        self.prof_mood = "neutral"
        for s in self.seats:
            s["mood"] = "neutral"

    def _clear_timers(self):
        for tid in self.scheduled_ids:
            self.root.after_cancel(tid)
        self.scheduled_ids.clear()
        if self.answer_timer_id is not None:
            self.root.after_cancel(self.answer_timer_id)
            self.answer_timer_id = None
        if self.reading_timer_id is not None:
            self.root.after_cancel(self.reading_timer_id)
            self.reading_timer_id = None
        if self.attendance_timer_id is not None:
            self.root.after_cancel(self.attendance_timer_id)
            self.attendance_timer_id = None

    def _schedule(self, delay_ms, fn):
        tid = self.root.after(delay_ms, fn)
        self.scheduled_ids.append(tid)
        return tid

    def _loop_anim(self):
        self.anim_frame = (self.anim_frame + 1) % 64
        self._update_popups_and_emotes()
        self.draw_scene()
        self.root.after(55, self._loop_anim)

    def update_hud(self):
        mins = 8 * 60 + self.round * 6
        self.lbl_clock.config(text=f"{mins // 60:02d}:{mins % 60:02d}")
        self.lbl_round.config(text=f"RUNDA {self.round}/{self.max_rounds}")
        if self.state not in ("menu", "game_over") and self.player_streak >= 2:
            self.lbl_streak.config(text=f"SERIA x{self.player_streak}")
        else:
            self.lbl_streak.config(text="")

    def _effective_bot_accuracy(self, bot):
        cfg = self._diff_cfg()
        return max(0.40, min(0.98, bot.get("accuracy", 0.85) + cfg["acc_delta"]))

    def render_leaderboard(self):
        for w in self.board_frame.winfo_children():
            w.destroy()
        font_scale = max(0.95, self.px / 4.5)
        f_row = max(9, int(10 * font_scale))
        ranked = sorted(self.competitors, key=lambda s: s["pluses"], reverse=True)
        for rank, s in enumerate(ranked, start=1):
            speaking = self.raised_id == s["id"]
            is_pl = bool(s.get("is_player"))
            bg = "#ffd166" if speaking else ("#374a6e" if is_pl else "#322f4f")
            fg = "#18152b" if speaking else ("#ffffff" if is_pl else "#f4f1de")
            plus_fg = "#18152b" if speaking else ("#ffd166" if is_pl else "#8ecae6")

            acc_val = 100 if is_pl else int(self._effective_bot_accuracy(s) * 100)
            row = tk.Frame(self.board_frame, bg=bg, padx=8, pady=5)
            row.pack(fill="x", pady=2)
            tk.Label(
                row,
                text=f"{rank}. {s['short']} ({acc_val}%)",
                bg=bg,
                fg=fg,
                font=("Consolas", f_row, "bold" if (speaking or is_pl) else "normal"),
            ).pack(side="left")
            tk.Label(row, text=f"+{s['pluses']}", bg=bg, fg=plus_fg, font=("Consolas", f_row + 1, "bold")).pack(
                side="right"
            )

    def start_lecture(self):
        self._clear_timers()
        self._reset_moods()
        for s in self.competitors:
            s["pluses"] = 0
            s["streak"] = 0
            s["emote"] = ""
            s["emote_ttl"] = 0
        self.player_hits = 0
        self.player_attempts = 0
        self.player_streak = 0
        self.best_streak = 0
        self.stolen_streak = 0
        self.attendance_key = None
        self.attendance_player_checked = False
        self.plus_popups.clear()
        self.deck = self._build_shuffled_deck(self.max_rounds)
        self.attendance_rounds = self._pick_attendance_rounds(self.max_rounds)
        self.round = 0
        self.menu_controls.pack_forget()
        self.sound.play("race_start")
        self.render_leaderboard()
        self.next_question()

    def next_question(self):
        self._clear_timers()
        self._reset_moods()
        self.raised_id = None
        self.active_bot = None
        self.active_bot_stolen = False
        self.reopen_after_miss = False
        self.false_start_locked = False
        self.attendance_key = None
        self.attendance_player_checked = False

        if self.round >= len(self.deck):
            self.finish_lecture()
            return

        self.round += 1
        self.update_hud()
        self.render_leaderboard()

        if self.round in self.attendance_rounds:
            self._start_attendance_check()
            return

        self.is_bonus_round = (self.round % 5 == 0)
        self.current_q = self.deck[self.round - 1]
        self.state = "reading"

        q_len = len(self.current_q["q"])
        self.reading_total_ms = min(3000, max(1800, 1400 + q_len * 18))
        self.reading_left_ms = self.reading_total_ms

        if self.is_bonus_round:
            self.bubble_msg = "RUNDA BONUSOWA • +2 PLUSY"
            self.status_msg = "Złote pytanie za +2 — poczekaj na sygnał"
        else:
            self.bubble_msg = "DOKTOR CZYTA PYTANIE..."
            self.status_msg = "Poczekaj aż skończy czytać, potem wciśnij SPACJĘ"
        self.lbl_status.config(text=self.status_msg)

        self.ans_frame.pack_forget()
        self.btn_hand.config(state="normal")
        self.btn_hand.pack()
        self.time_canvas.pack(pady=(6, 0))
        self._step_reading_timer()

    def _start_attendance_check(self):
        self.is_bonus_round = False
        self.current_q = None
        self.state = "attendance"
        self.attendance_key = random.choice(ATTENDANCE_KEYS)
        self.attendance_left_ms = self.attendance_total_ms
        self.attendance_player_checked = False

        self.ans_frame.pack_forget()
        self.btn_hand.pack_forget()
        self.bubble_msg = f"LISTA OBECNOŚCI • KLAWISZ [ {self.attendance_key} ]"
        self.status_msg = f"Szybko wciśnij klawisz [{self.attendance_key}]"
        self.lbl_status.config(text=self.status_msg)
        self.time_canvas.pack(pady=(6, 0))
        self.sound.play("race_start")
        self._step_attendance_timer()

    def _step_attendance_timer(self):
        if self.state != "attendance":
            return
        w = max(100, self.time_canvas.winfo_width())
        ratio = max(0.0, self.attendance_left_ms / self.attendance_total_ms)
        secs_left = max(0.0, self.attendance_left_ms / 1000.0)
        self.time_canvas.delete("all")
        self.time_canvas.create_rectangle(0, 2, w, 16, fill="#12101f", outline="")
        self.time_canvas.create_rectangle(0, 2, int(w * ratio), 16, fill="#ff9f1c", outline="")
        self.time_canvas.create_text(
            w // 2,
            9,
            text=f"OBECNOŚĆ [{self.attendance_key}]: {secs_left:.1f}s",
            fill="#18152b" if ratio > 0.35 else "#ffffff",
            font=("Consolas", 9, "bold"),
        )

        if self.attendance_left_ms <= 0:
            self._resolve_attendance()
            return

        self.attendance_left_ms -= 100
        self.attendance_timer_id = self.root.after(100, self._step_attendance_timer)

    def _handle_attendance_hit(self):
        if self.state != "attendance" or self.attendance_player_checked:
            return
        self.attendance_player_checked = True
        player = next(s for s in self.competitors if s.get("is_player"))
        self.set_emote(player, "OBECNY!", 24)
        self.sound.play("hand_player")
        self.bubble_msg = f"ZALICZONE [{self.attendance_key}] • KONIEC ZA CHWILĘ"
        self.status_msg = "Obecność odhaczona"
        self.lbl_status.config(text=self.status_msg)

    def _resolve_attendance(self):
        if self.state != "attendance":
            return
        self._clear_timers()
        self.state = "round_pause"
        self.time_canvas.pack_forget()

        player = next(s for s in self.competitors if s.get("is_player"))
        bots = [s for s in self.competitors if not s.get("is_player")]

        if self.attendance_player_checked:
            player["pluses"] += 1
            player["mood"] = "happy"
            self.set_emote(player, "+1", 26)
            self.spawn_plus_popup(player, amount=1)
        else:
            player["mood"] = "oops"
            self.set_emote(player, "Zzz", 24)

        bots_present = 0
        for bot in bots:
            if random.random() < 0.80:
                bot["pluses"] += 1
                bot["mood"] = "happy"
                bots_present += 1
                self.set_emote(bot, "OBECNY", 22)
                self.spawn_plus_popup(bot, amount=1)
            else:
                bot["mood"] = "oops"
                self.set_emote(bot, "Zzz", 22)

        self.prof_mood = "happy"
        if self.attendance_player_checked:
            self.sound.play("correct")
            self.bubble_msg = f"TY +1 • OBECNYCH BOTÓW: {bots_present}/{len(bots)}"
            self.status_msg = f"Obecność zaliczona (+1) • Botów z plusem: {bots_present}/{len(bots)}"
        else:
            self.sound.play("timeout")
            self.bubble_msg = f"BRAK +1 • OBECNYCH BOTÓW: {bots_present}/{len(bots)}"
            self.status_msg = f"Nie zdążyłeś z [{self.attendance_key}] • Botów z plusem: {bots_present}/{len(bots)}"

        self.lbl_status.config(text=self.status_msg)
        self.render_leaderboard()
        self._schedule(1150, self.next_question)

    def _step_reading_timer(self):
        if self.state != "reading":
            return
        w = max(100, self.time_canvas.winfo_width())
        ratio = max(0.0, self.reading_left_ms / self.reading_total_ms)
        secs_left = max(0.0, self.reading_left_ms / 1000.0)
        self.time_canvas.delete("all")
        self.time_canvas.create_rectangle(0, 2, w, 16, fill="#12101f", outline="")
        self.time_canvas.create_rectangle(0, 2, int(w * ratio), 16, fill="#ffd166", outline="")
        self.time_canvas.create_text(
            w // 2,
            9,
            text=f"CZYTANIE: {secs_left:.1f}s",
            fill="#18152b" if ratio > 0.35 else "#ffffff",
            font=("Consolas", 9, "bold"),
        )

        if self.reading_left_ms <= 0:
            self.time_canvas.pack_forget()
            self._open_racing()
            return

        self.reading_left_ms -= 100
        self.reading_timer_id = self.root.after(100, self._step_reading_timer)

    def _open_racing(self):
        if self.state != "reading":
            return
        cfg = self._diff_cfg()
        self.state = "racing"
        self.sound.play("race_start")
        self.bubble_msg = "KTO PIERWSZY? WCIŚNIJ SPACJĘ"
        self.status_msg = "Wyścig trwa — wciśnij SPACJĘ lub kliknij przycisk"
        self.lbl_status.config(text=self.status_msg)

        player = next(s for s in self.competitors if s.get("is_player"))
        p_pluses = player["pluses"]

        for s in self.competitors:
            if not s.get("is_player"):
                lo, hi = s["speed_range"]
                mult = cfg["speed_mult"] * (0.78 if self.is_bonus_round else 0.94)
                if p_pluses - s["pluses"] >= 3:
                    mult *= 0.80
                lo = max(100, int(lo * mult))
                hi = max(lo + 105, int(hi * mult))

                if random.random() < cfg["burst_chance"]:
                    delay = random.randint(max(100, lo - 45), lo + 85)
                else:
                    delay = random.randint(lo, hi)
                self._schedule(delay, lambda bot=s: self._on_bot_timer(bot))

    def handle_space_key(self):
        if self.state == "reading":
            if not self.false_start_locked:
                self.false_start_locked = True
                self.sound.play("foul")
                player = next(s for s in self.competitors if s.get("is_player"))
                self.set_emote(player, "!", 18)
                self.status_msg = "Falstart — zaczekaj na koniec czytania"
                self.lbl_status.config(text=self.status_msg)
                self._schedule(550, lambda: setattr(self, "false_start_locked", False))
            return
        if self.state == "racing" and not self.false_start_locked:
            cfg = self._diff_cfg()
            steal_chance = cfg["steal_bonus"] if self.is_bonus_round else cfg["steal_normal"]
            if self.stolen_streak < 2 and random.random() < steal_chance:
                bots = [s for s in self.competitors if not s.get("is_player")]
                if bots:
                    self.stolen_streak += 1
                    weights = [
                        (bot["accuracy"] + 0.25 * min(5, bot.get("pluses", 0)))
                        for bot in bots
                    ]
                    chosen_bot = random.choices(bots, weights=weights, k=1)[0]
                    player = next(s for s in self.competitors if s.get("is_player"))
                    self.set_emote(player, "?", 18)
                    self._on_bot_timer(chosen_bot, stolen_from_player=True)
                    return

            self.stolen_streak = 0
            self.raise_hand_player()

    def _on_bot_timer(self, bot, stolen_from_player=False):
        if self.state != "racing":
            return
        self._clear_timers()
        self.state = "bot_thinking"
        self.raised_id = bot["id"]
        self.active_bot = bot
        self.active_bot_stolen = stolen_from_player
        self.btn_hand.config(state="disabled")
        self.set_emote(bot, "!", 24)
        self.sound.play("hand_bot")
        self.render_leaderboard()

        if stolen_from_player:
            self.bubble_msg = f"DOKTOR WYBRAŁ: {bot['short']}"
            self.status_msg = f"Doktor wywołał osobę: {bot['name']}"
        else:
            self.bubble_msg = f"ZGŁASZA SIĘ: {bot['short']}"
            self.status_msg = f"Pierwszy zgłasza się: {bot['name']}"
        self.lbl_status.config(text=self.status_msg)
        self._schedule(680, self._resolve_bot)

    def _resolve_bot(self):
        if self.state != "bot_thinking" or not self.active_bot:
            return
        bot = self.active_bot
        correct_ans = self.current_q["opts"][self.current_q["correct"]]
        wrong_opts = [o for i, o in enumerate(self.current_q["opts"]) if i != self.current_q["correct"]]
        base_reward = 2 if self.is_bonus_round else 1

        base_acc = self._effective_bot_accuracy(bot)
        eff_accuracy = max(0.35, base_acc - (0.14 if self.active_bot_stolen else 0.0))

        if random.random() < eff_accuracy:
            bot["streak"] = bot.get("streak", 0) + 1
            streak_bonus = 1 if bot["streak"] >= 3 else 0
            total_gain = base_reward + streak_bonus

            bot["pluses"] += total_gain
            bot["mood"] = "happy"
            self.prof_mood = "happy"
            self.set_emote(bot, f"x{bot['streak']}" if bot["streak"] >= 2 else "GG", 26)
            self.spawn_plus_popup(bot, amount=total_gain)
            self.sound.play("combo" if streak_bonus > 0 else "correct")
            self.bubble_msg = f"{bot['short']}: {correct_ans} (+{total_gain})"
            self.status_msg = f"{bot['name']} odpowiada dobrze (+{total_gain})"
            self.reopen_after_miss = False
            self.state = "round_pause"
            self.render_leaderboard()
            self._schedule(1100, self.next_question)
        else:
            bot["streak"] = 0
            guess = random.choice(wrong_opts)
            bot["mood"] = "oops"
            self.set_emote(bot, "?", 24)
            self.sound.play("wrong")
            self.bubble_msg = f"{bot['short']}: {guess} • PUDŁO"
            self.status_msg = f"{bot['name']} pomylił się — pytanie wraca"
            self.raised_id = None
            self.active_bot = None
            self.active_bot_stolen = False
            self.reopen_after_miss = True
            self.state = "round_pause"
            self.render_leaderboard()
            self._schedule(650, self._reopen_question)

        self.lbl_status.config(text=self.status_msg)

    def _reopen_question(self):
        if not self.reopen_after_miss:
            return
        self.reopen_after_miss = False
        self.state = "racing"
        self.sound.play("reopen")
        self.bubble_msg = "PYTANIE WRACA • KTO ZNA ODPOWIEDŹ?"
        self.status_msg = "Wciśnij SPACJĘ, żeby przejąć pytanie"
        self.lbl_status.config(text=self.status_msg)
        self.btn_hand.config(state="normal")

        for s in self.competitors:
            if not s.get("is_player"):
                self._schedule(random.randint(380, 1050), lambda bot=s: self._on_bot_timer(bot))

        self._schedule(2100, self._timeout_unanswered)

    def _timeout_unanswered(self):
        if self.state == "racing":
            self._clear_timers()
            self.state = "round_pause"
            self.sound.play("timeout")
            self.bubble_msg = "BRAK ZGŁOSZEŃ"
            self.status_msg = "Nikt nie odpowiedział — przechodzimy dalej"
            self.lbl_status.config(text=self.status_msg)
            self.btn_hand.config(state="disabled")
            self._schedule(900, self.next_question)

    def raise_hand_player(self):
        if self.state != "racing":
            return
        self._clear_timers()
        self.state = "player_answering"
        self.raised_id = "player"
        self.btn_hand.pack_forget()
        player = next(s for s in self.competitors if s.get("is_player"))
        self.set_emote(player, "!", 24)
        self.sound.play("hand_player")
        self.render_leaderboard()

        self.bubble_msg = "TWÓJ RUCH • WYBIERZ ODPOWIEDŹ (10s)"
        self.status_msg = "Wciśnij 1, 2 lub 3 albo kliknij odpowiedź"
        self.lbl_status.config(text=self.status_msg)

        letters = ["A", "B", "C"]
        for i, btn in enumerate(self.ans_buttons):
            btn.config(
                text=f"[{i + 1} / {letters[i]}]  {self.current_q['opts'][i]}",
                bg="#353254",
                state="normal",
            )

        self.time_canvas.pack(pady=(0, 6))
        self.ans_frame.pack(fill="x")

        self.answer_left_ms = self.answer_total_ms
        self._step_answer_timer()

    def _step_answer_timer(self):
        if self.state != "player_answering":
            return
        w = max(100, self.time_canvas.winfo_width())
        ratio = max(0.0, self.answer_left_ms / self.answer_total_ms)
        secs_left = max(0.0, self.answer_left_ms / 1000.0)
        self.time_canvas.delete("all")
        self.time_canvas.create_rectangle(0, 2, w, 16, fill="#12101f", outline="")
        self.time_canvas.create_rectangle(0, 2, int(w * ratio), 16, fill="#e56b6f", outline="")
        self.time_canvas.create_text(
            w // 2,
            9,
            text=f"CZAS NA ODPOWIEDŹ: {secs_left:.1f}s",
            fill="#ffffff",
            font=("Consolas", 9, "bold"),
        )

        if self.answer_left_ms <= 0:
            self.submit_player_answer(-1)
            return

        self.answer_left_ms -= 100
        self.answer_timer_id = self.root.after(100, self._step_answer_timer)

    def submit_player_answer(self, idx):
        if self.state != "player_answering":
            return
        self._clear_timers()
        self.state = "round_pause"

        player = next(s for s in self.competitors if s.get("is_player"))
        correct = self.current_q["correct"]
        self.player_attempts += 1

        for b in self.ans_buttons:
            b.config(state="disabled")

        if 0 <= idx < len(self.ans_buttons):
            if idx == correct:
                self.ans_buttons[idx].config(bg="#2a9d8f")
            else:
                self.ans_buttons[idx].config(bg="#c83e4d")
                self.ans_buttons[correct].config(bg="#2a9d8f")

        if idx == correct:
            self.player_streak += 1
            self.best_streak = max(self.best_streak, self.player_streak)
            base_reward = 2 if self.is_bonus_round else 1
            streak_bonus = 1 if self.player_streak >= 3 else 0
            total_gain = base_reward + streak_bonus

            player["pluses"] += total_gain
            player["mood"] = "happy"
            self.prof_mood = "happy"
            self.player_hits += 1
            self.set_emote(player, f"x{self.player_streak}" if self.player_streak >= 2 else "GG", 28)
            self.spawn_plus_popup(player, amount=total_gain)

            if self.player_streak >= 3:
                self.sound.play("combo")
                self.bubble_msg = f"SERIA x{self.player_streak} • +{total_gain}"
                self.status_msg = f"Świetna seria (+{total_gain})"
            else:
                self.sound.play("correct")
                self.bubble_msg = f"DOBRZE • +{total_gain}"
                self.status_msg = f"Poprawna odpowiedź (+{total_gain})"
        elif idx == -1:
            self.player_streak = 0
            player["mood"] = "oops"
            self.set_emote(player, "Zzz", 24)
            self.sound.play("timeout")
            self.bubble_msg = "CZAS MINĄŁ"
            self.status_msg = "Nie zdążyłeś wybrać odpowiedzi w 10 s"
        else:
            self.player_streak = 0
            player["mood"] = "oops"
            self.set_emote(player, "?", 24)
            self.sound.play("wrong")
            self.bubble_msg = f"BŁĄD • POPRAWNA: {self.current_q['opts'][correct]}"
            self.status_msg = "Błędna odpowiedź — seria wyzerowana"

        self.update_hud()
        self.lbl_status.config(text=self.status_msg)
        self.render_leaderboard()
        self._schedule(950, self._hide_answer_controls_and_next)

    def _hide_answer_controls_and_next(self):
        self.ans_frame.pack_forget()
        self.time_canvas.pack_forget()
        self.next_question()

    def finish_lecture(self):
        self.state = "game_over"
        self.current_q = None
        self.is_bonus_round = False
        self.raised_id = None
        self.btn_hand.pack_forget()
        self.ans_frame.pack_forget()
        self.time_canvas.pack_forget()
        self.update_hud()
        self.sound.play("fanfare")

        player = next(s for s in self.competitors if s.get("is_player"))
        ranked = sorted(self.competitors, key=lambda s: s["pluses"], reverse=True)
        place = ranked.index(player) + 1
        acc_pct = int((self.player_hits / self.player_attempts) * 100) if self.player_attempts else 0
        top3_txt = " | ".join(f"{s['short']} +{s['pluses']}" for s in ranked[:3])

        self.bubble_msg = f"KONIEC • {player['pluses']} PLUSÓW ({place}/11)"
        self.status_msg = f"Miejsce #{place}/11 • Celność {acc_pct}% • {top3_txt} • created by BAGI"
        self.lbl_status.config(text=self.status_msg)
        self.btn_start.config(text="> ZAGRAJ JESZCZE RAZ <")
        self.menu_controls.pack()
        self.render_leaderboard()


def main():
    root = tk.Tk()
    DetailedChibiLectureGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
