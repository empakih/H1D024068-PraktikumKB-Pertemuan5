# Sistem Pakar Diagnosa Penyakit THT

# Data gejala
gejala = {
    "G1": "Nafas abnormal",
    "G2": "Suara serak",
    "G3": "Perubahan kulit",
    "G4": "Telinga penuh",
    "G5": "Nyeri bicara menelan",
    "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher",
    "G8": "Pendarahan hidung",
    "G9": "Telinga berdenging",
    "G10": "Air liur menetes",
    "G11": "Perubahan suara",
    "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung",
    "G14": "Serangan vertigo",
    "G15": "Getah bening",
    "G16": "Leher bengkak",
    "G17": "Hidung tersumbat",
    "G18": "Infeksi sinus",
    "G19": "Berat badan turun",
    "G20": "Nyeri telinga",
    "G21": "Selaput lendir merah",
    "G22": "Benjolan leher",
    "G23": "Tubuh tak seimbang",
    "G24": "Bola mata bergerak",
    "G25": "Nyeri wajah",
    "G26": "Dahi sakit",
    "G27": "Batuk",
    "G28": "Tumbuh di mulut",
    "G29": "Benjolan di leher",
    "G30": "Nyeri antara mata",
    "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal",
    "G33": "Hidung meler",
    "G34": "Tuli",
    "G35": "Mual muntah",
    "G36": "Letih lesu",
    "G37": "Demam"
}

# Data penyakit
penyakit = {
    "Tonsilitis": ["G37","G12","G5","G27","G6","G21"],
    "Sinusitis Maksilaris": ["G37","G12","G27","G17","G33","G36","G29"],
    "Sinusitis Frontalis": ["G37","G12","G27","G17","G33","G36","G21","G26"],
    "Faringitis": ["G37","G5","G6","G7","G15"],
    "Kanker Laring": ["G5","G27","G6","G15","G2","G19","G1"],
    "Otitis Media Akut": ["G37","G20","G35","G31"],
    "Meniere": ["G20","G35","G14","G4"],
    "Osteosklerosis": ["G34","G9"],
    "Vertigo Postural": ["G24"]
}

def diagnosa(input_gejala):
    hasil = {}
    
    for p, g_list in penyakit.items():
        cocok = len(set(input_gejala) & set(g_list))
        hasil[p] = cocok
    
    # cari nilai tertinggi
    max_val = max(hasil.values())
    diagnosa = [p for p, v in hasil.items() if v == max_val and v > 0]
    
    return diagnosa, max_val

# =========================

print("=== SISTEM PAKAR THT ===\n")
print("Daftar Gejala:")
for kode, nama in gejala.items():
    print(f"{kode}: {nama}")

print("\nMasukkan kode gejala dipisah koma (contoh: G1,G5,G6):")
user_input = input(">> ").upper().split(",")

hasil, skor = diagnosa(user_input)

print("\n=== HASIL DIAGNOSA ===")
if hasil:
    for h in hasil:
        print(f"Kemungkinan penyakit: {h} (skor kecocokan: {skor})")
else:
    print("Tidak ditemukan penyakit yang cocok.")