import time
import random
import sys

# ======================================================================================
# ASCII ART
# ======================================================================================

CATBOY_ART = """
 /\\_/\\
( o.o )
 > ^ <
 /  |  \\
/   |   \\
"""

DRAGON_ART = """
     ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⡶⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⡶⣻⡿⠋⠀⠀⠀⠀⠀⣀⣤⠶⠶⣗⣛⣛⣛⣿⠿⠶⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⢫⢾⡟⠀⠀⠀⠀⢀⣴⡾⣻⠖⠊⢉⣴⠞⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⢠⣾⣃⠏⣾⠀⠀⢀⣠⠴⣻⣯⠟⢁⣤⣶⣭⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⣏⡟⡞⡏⠀⡿⡟⠛⠋⣡⢞⣽⣁⣤⠤⠬⣶⠾⠿⠶⣶⠶⢿⣿⣟⣲⣤⣄⣀⣀⡤⢶⡿⠁⠀⠀⠀⠀⢀⣀⣤⠶⣻⠏
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⣹⡾⠀⣳⣷⡴⠿⠛⠙⠋⠉⠉⠉⠓⠶⢤⣀⠀⠙⠢⣄⠈⠳⡄⠈⢧⡈⢻⡉⠻⡟⢻⡟⢷⠶⢶⠚⢿⠋⡏⢁⣠⡾⠃⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡾⣷⣯⡷⠞⠉⠁⣠⣄⣤⣀⡀⠀⠀⠀⠀⠀⠀⠈⠑⢆⠀⠘⡆⠀⢹⠀⠀⡇⠀⠿⠀⠁⠀⡇⠈⠃⢘⠀⣸⣀⣶⠾⠋⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣧⡟⠉⠀⠀⣠⣾⣯⣅⣀⠤⠟⠀⠀⠀⠀⠀⠀⠀⠀⠘⡆⠀⡇⠀⡜⠀⣰⠁⣠⠀⢠⠃⢠⣃⣠⣠⡼⠶⠟⠋⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠆⠀⠀⠀⠀⢀⣼⢿⠀⠀⢀⡼⠋⣠⠏⣼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣧⣴⡷⠶⠷⣶⡷⠶⠓⠾⠿⢏⣉⡉⠙⠶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⡾⡟⢀⣴⢀⣤⢠⣾⠉⠀⣀⣤⣿⣭⣭⣤⡾⠋⠀⠀⠀⠀⢀⡤⠖⠒⠂⠀⢖⣋⣁⡉⣭⣗⡦⣤⡙⢯⡄⠀⠈⠉⠙⠚⠯⣝⡚⠻⢶⣄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⡟⣠⣧⣿⣿⠾⠚⣉⣡⠔⠊⠀⠀⠀⠀⠀⠐⡴⠂⠀⠀⠀⣠⠏⠀⠀⢠⠔⠋⠉⠀⠀⠀⠀⠀⣍⠓⢯⡳⢽⣦⣄⠀⠠⣿⣃⡤⠽⠓⠶⢭⣳⣄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢠⣿⣵⢟⡿⠏⠉⠠⠚⠁⠀⠀⠀⢀⣀⠀⠀⠀⠀⣀⡤⢤⣄⡼⠃⠀⠀⢰⠮⡛⣦⢄⡀⠀⠘⠢⢄⣈⣿⡶⠼⠷⣽⣻⣦⡀⢘⡻⡆⠀⠀⠀⠀⠈⠛⢧⡀⠀⠀
⠀⠀⠀⠀⠀⠀⣸⠟⣹⡎⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣯⣿⢦⣤⠾⣯⢀⣴⠟⠀⢀⡀⠙⣿⠀⠈⠢⡙⢮⡀⠀⢰⠏⠁⠀⠹⣆⠀⠀⠈⠙⠻⣦⣀⢹⡄⠀⠀⠀⠀⠀⠀⠁⠀⠀
⠀⠀⠀⠀⠀⠀⣿⠀⠉⠀⠀⠀⠀⠀⠀⣀⣴⢿⡹⣼⣿⣿⣳⣿⣆⡽⠋⠀⠀⠀⠀⢳⣸⢹⠀⢀⠀⠘⢦⠙⣟⢾⡄⢆⠀⠀⠘⣦⠀⠀⠀⠀⠈⢿⣽⣻⠷⣄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠹⢷⣄⡴⡖⣖⢶⡦⣞⢻⣜⣦⣿⣿⡏⢾⣻⡿⠋⠀⠀⠀⠀⠀⠀⣸⠃⣼⣦⣸⡀⠀⠀⣳⡈⢯⢳⡘⡆⠀⠀⠘⣧⡀⠀⠀⠀⠀⠙⣯⡙⣺⣿⣆⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠙⢟⣿⣾⣿⣿⣾⣿⣿⡋⣽⣿⣿⡿⠏⠀⠀⠀⠀⠀⠀⠀⠼⣿⣿⣷⢻⣻⣧⠀⡀⣇⠹⡜⡆⣷⢿⠄⠀⠀⠘⢧⠀⠀⠀⠸⣦⠈⢿⡜⣟⠻⣧⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣀⣀⣀⡀⠙⠻⠾⣷⡿⠿⣿⡿⣏⣷⡟⠁⠀⠀⠀⠀⠀⣀⡤⠞⠉⠀⠀⠘⢦⠁⢙⣷⣧⣿⡀⢹⣹⢻⠈⠀⠀⠀⠀⠘⣇⠀⠀⠀⠛⠀⠈⢿⡹⡄⠈⠇⠀⠀⠀
⠀⠀⠀⣠⡶⢋⡽⠖⠛⠿⣯⢿⡒⠒⡲⣞⡟⣸⡽⠋⠀⠀⠀⠀⢀⡠⠞⠁⠀⢀⣀⣀⣠⡤⠬⢣⣾⠁⠀⠈⠷⣄⣿⣾⠀⠀⠀⠀⠀⠀⠹⡄⠀⠀⠀⠀⠀⠘⣷⡇⠀⠀⠀⠀⠀
⠀⠀⣰⠋⣴⠋⠀⠀⠀⠀⠘⠳⠤⢤⣿⣻⣿⠏⠀⠀⠀⠀⡄⣤⣏⡤⠴⠚⠛⠉⠻⡿⣯⣛⠢⢌⣃⡀⠀⠀⠀⠙⢿⡿⠀⠀⠀⠀⠀⠀⠀⢷⠀⠀⠀⠀⠀⠀⢹⣧⠀⠀⠀⠀⠀
⠀⣼⢣⡼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⠉⠀⠀⣴⡶⠹⣶⣿⡛⠁⠀⠀⠀⠀⠀⠀⢹⣼⣿⣷⡄⠀⠙⠷⣄⡀⠀⢸⡇⢀⡄⠀⠀⠀⠀⠀⠘⡇⠀⠀⠀⠀⠀⠈⣿⠀⠀⠀⠀⠀
⢰⠃⣇⣇⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠲⢤⣌⣿⣶⠿⠯⠍⠀⠀⠀⠀⠀⠀⠀⠀⣿⠉⠀⠻⣆⠀⠀⠀⠽⣆⠘⠀⠸⡄⠀⠀⠀⠀⠀⠀⢻⡀⠀⠀⠀⠀⠀⢻⡄⠀⠀⠀⠀
⡞⠀⡟⠺⠽⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠙⣷⡀⠀⠀⠈⠂⠀⠀⡇⠀⠀⠀⠀⠀⠀⠘⡇⠀⠀⠀⠀⠀⠸⡇⠀⠀⠀⠀
⢻⡀⠹⢦⣀⣀⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⡳⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠙⠒⠒⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⢶⣯⢼⣇⠙⣦⠀⠀⠀⠀⡆⠀⠀⠀⠀⠀⠀⠀⠸⡄⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠰⠟⠛⠛⠧⣤⠍⣿⠀⠈⢳⡀⠀⠀⠸⡀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣏⣼⢻⠀⠀⠀⠳⡀⠀⠀⢣⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣾⡭⠗⣲⡿⠁⢸⡆⠀⠀⠀⢹⡄⠀⠀⢣⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⢀⡏⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣸⣧⠞⠋⠀⠀⢸⠀⠀⠀⠀⠀⢿⡀⠀⠘⡇⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⣸⠇⠀⠀⠀⠀

"""

MAP_ART = """
================================= PETA PULAU NAGA ==================================

                                     ^
                                    / \\
                                   /   \\                /\\
                      PUNCAK -->  /     \\              /  \\
                         NAGA    /_______\\            /____\\  <-- Pegunungan
                                    |
                                    |
                              .--.  |   .--.
                 KAKI -->    /    `-'  /    `-.
                GUNUNG      '--.     .-'--.    '
                                `-..-'     `-..-'
                                    |
                                    |
         +--------------------------+---------------------------+
         |                          |                           |
    HUTAN KABUT                 LEMBAH                     GUA KRISTAL
         |                          |                           |
         +--------------------------+---------------------------+
                                    |
                                    |
                          +-------DESA NELAYAN--------+
                          |         (Shop)            |
                          +---------------------------+
                                    |
                                  PANTAI
                               (Titik Awal)

======================================================================================
"""

# ======================================================================================
# GAME DATA
# ======================================================================================

player = {
    "health": 100,
    "max_health": 100,
    "attack": 10,
    "gold": 25,
    "inventory": [],
    "dragon_affinity": 0,  # +1 for good, -1 for bad
    "has_compass": False
}

shop_items = {
    "Ramuan Penyembuh": {"price": 50, "description": "Memulihkan 50 HP."},
    "Pedang Besi": {"price": 100, "description": "Meningkatkan ATK sebanyak 5."},
    "Perisai Kayu": {"price": 80, "description": "Meningkatkan MAX HP sebanyak 20."},
}


# ======================================================================================
# HELPER FUNCTIONS
# ======================================================================================

def print_slow(text):
    """Mencetak teks secara perlahan untuk efek dramatis."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.03)
    print("\n")

def clear_screen():
    """Membersihkan layar konsol."""
    print("\n" * 100)

def show_stats():
    """Menampilkan status pemain."""
    print("========================================")
    print(f"| HP: {player['health']}/{player['max_health']}  |  ATK: {player['attack']}  |  Gold: {player['gold']}G")
    inventory_str = ", ".join(player["inventory"]) if player["inventory"] else "Kosong"
    print(f"| Inventory: {inventory_str.ljust(35)}|")
    print("========================================")

def show_map():
    """Menampilkan peta ASCII."""
    clear_screen()
    print(MAP_ART)
    input("Tekan Enter untuk kembali...")
    clear_screen()

def game_over(message):
    """Fungsi untuk mengakhiri game (kalah)."""
    print_slow("\n" + "="*20)
    print_slow("GAME OVER".center(20))
    print_slow("="*20)
    print_slow(message)
    print_slow("Anda telah kalah. Takdir sang Catboy berakhir di sini.")
    sys.exit()

def victory(message):
    """Fungsi untuk mengakhiri game (menang)."""
    print_slow("\n" + "="*20)
    print_slow("VICTORY!".center(20))
    print_slow("="*20)
    print_slow(message)
    sys.exit()

def wedding_ending(message):
    """Fungsi untuk akhir pernikahan."""
    print_slow("\n" + "="*30)
    print_slow("TRUE ENDING: UNEXPECTED UNION".center(30))
    print_slow("="*30)
    print_slow(message)
    sys.exit()

# ======================================================================================
# COMBAT SYSTEM
# ======================================================================================

def roll_dice(sides=20):
    """Melempar dadu dan menampilkan hasilnya."""
    print_slow("Melempar dadu...")
    roll = random.randint(1, sides)
    time.sleep(1)
    print_slow(f"Anda mendapatkan angka: {roll}!")
    return roll

def combat(enemy_name, enemy_health, enemy_attack):
    """Sistem pertarungan yang lebih kompleks."""
    print_slow(f"Pertarungan dimulai! Anda melawan {enemy_name}!")
    is_defending = False
    
    while player["health"] > 0 and enemy_health > 0:
        show_stats()
        print(f"{enemy_name} HP: {enemy_health}")
        print("\nPilihan Aksi:")
        print("1. Serang")
        print("2. Bertahan (Mengurangi damage musuh berikutnya)")
        print("3. Gunakan Item")
        print("4. Lari (50% kemungkinan gagal)")

        choice = input("Pilihanmu: ").strip()

        if choice == "1": # Serang
            is_defending = False
            roll = roll_dice()
            if roll >= 15: # Critical Hit
                player_damage = player['attack'] * 2
                print_slow("Serangan Kritis!")
            elif roll >= 5: # Normal Hit
                player_damage = player['attack'] + random.randint(-2, 5)
            else: # Miss
                player_damage = 0
                print_slow("Seranganmu meleset!")

            player_damage = max(0, player_damage) # Damage tidak boleh negatif
            enemy_health -= player_damage
            print_slow(f"Anda menyerang {enemy_name} dan memberikan {player_damage} damage!")
            
            if enemy_health <= 0:
                print_slow(f"Anda telah mengalahkan {enemy_name}!")
                return True

        elif choice == "2": # Bertahan
            is_defending = True
            print_slow("Anda bersiap untuk menahan serangan berikutnya.")

        elif choice == "3": # Gunakan Item
            is_defending = False
            if "Ramuan Penyembuh" in player["inventory"]:
                player["inventory"].remove("Ramuan Penyembuh")
                heal_amount = 50
                player["health"] = min(player["max_health"], player["health"] + heal_amount)
                print_slow(f"Anda menggunakan Ramuan Penyembuh dan memulihkan {heal_amount} HP.")
            else:
                print("Anda tidak punya 'Ramuan Penyembuh' untuk digunakan saat ini!")
                continue # Kembali ke pilihan aksi tanpa musuh menyerang

        elif choice == "4": # Lari
            if random.random() < 0.5:
                print_slow("Anda berhasil lari dari pertarungan!")
                return False
            else:
                print_slow("Gagal lari! Anda harus bertarung!")
                # Musuh tetap menyerang jika gagal lari
        else:
            print("Pilihan tidak valid.")
            continue

        # Giliran Musuh
        if enemy_health > 0:
            enemy_damage = random.randint(enemy_attack - 2, enemy_attack + 2)
            if is_defending:
                enemy_damage = max(0, enemy_damage // 2) # Mengurangi setengah damage
                print_slow("Anda menahan sebagian besar serangan!")
            
            player["health"] -= enemy_damage
            print_slow(f"{enemy_name} menyerang dan memberikan {enemy_damage} damage!")
            
            if player["health"] <= 0:
                game_over(f"Anda dikalahkan oleh {enemy_name}.")
                return False
        
        # Reset status bertahan setelah giliran musuh
        is_defending = False

# ======================================================================================
# LOCATIONS
# ======================================================================================

def intro():
    """Pengenalan cerita."""
    clear_screen()
    print_slow("Kamu terbangun dengan kaget...")
    print(CATBOY_ART)
    print_slow("Leo, seorang Catboy pemberani, membuka matanya.")
    print_slow("Anda berada di sebuah pantai di pulau asing yang dipenuhi pegunungan dan lembah.")
    print_slow("Sebuah tujuan membara di hatimu: 'KALAHKAN NAGA DI PUNCAK GUNUNG'.")
    print_slow("Di samping Anda, tergeletak sebuah peti tua.")
    
    choice = input("Apakah Anda akan membuka peti itu? (ya/tidak): ").lower().strip()
    
    if choice == 'ya':
        print_slow("Anda membuka peti. Di dalamnya ada 'Ramuan Penyembuh' dan sebuah 'Kompas Kuno'.")
        player["inventory"].extend(["Ramuan Penyembuh", "Kompas Kuno"])
        player["has_compass"] = True
    else:
        print_slow("Anda mengabaikan peti itu dan memutuskan untuk langsung memulai perjalanan.")

    lembah_permulaan()

def lembah_permulaan():
    """Lokasi pertama, lembah."""
    clear_screen()
    show_stats()
    print_slow("Anda sekarang berada di Lembah Permulaan.")
    print_slow("Jalan di depan Anda bercabang. Sebuah jalan setapak menuju hutan lebat, yang lain menuju gua berkilauan, dan satu lagi menuju desa kecil di tepi pantai.")
    if player["has_compass"]:
        print_slow("Kompas Kuno Anda bergetar, menunjuk ke arah Hutan.")
    
    while True:
        print("\nPilihan:")
        print("1. Masuk ke Hutan Kabut.")
        print("2. Masuk ke Gua Kristal.")
        print("3. Pergi ke Desa Nelayan.")
        print("4. Lihat Peta.")
        choice = input("Ke mana Anda akan pergi? (1/2/3/4): ").strip()
        
        if choice == '1':
            hutan_kabut()
            break
        elif choice == '2':
            gua_kristal()
            break
        elif choice == '3':
            desa_nelayan()
            break
        elif choice == '4':
            show_map()
            show_stats() # Tampilkan stats lagi setelah peta ditutup
        else:
            print("Pilihan tidak valid.")

def desa_nelayan():
    """Lokasi desa, tempat untuk berbelanja dan mendapatkan quest."""
    clear_screen()
    show_stats()
    print_slow("Anda tiba di sebuah desa nelayan kecil yang damai.")
    print_slow("Anak-anak berlarian, dan para nelayan sedang memperbaiki jala mereka.")
    print_slow("Di tengah desa, ada sebuah toko kecil dengan papan nama 'Toko Serba Ada'.")
    print_slow("Di sudut desa, seorang lelaki tua misterius duduk sendirian, menatap laut.")

    while True:
        print("\nPilihan:")
        print("1. Kunjungi Toko Serba Ada.")
        print("2. Bicara dengan penduduk desa.")
        print("3. Bicara dengan Orang Tua Misterius.")
        print("4. Kembali ke Lembah Permulaan.")

        choice = input("Apa yang ingin Anda lakukan? (1/2/3/4): ").strip()

        if choice == '1':
            shop()
            show_stats()
        elif choice == '2':
            print_slow("Anda berbicara dengan seorang nelayan tua.")
            print_slow("'Selamat datang, petualang,' katanya. 'Pulau ini berbahaya. Naga di puncak gunung telah lama menjadi penjaga kami, tapi belakangan ini dia menjadi gelisah.'")
            print_slow("'Jika kau ingin menghadapinya, pastikan kau siap. Mungkin kau bisa menemukan sesuatu yang berguna di gua atau hutan.'")
        elif choice == '3':
            if "Kristal Langka" in player["inventory"]:
                print_slow("Orang tua itu melihat Kristal Langka di tanganmu. Matanya berbinar.")
                print_slow("'Kamu berhasil! Ini adalah kristal yang hilang dari tongkatku.'")
                print_slow("Dia mengambil kristal itu dan memberimu 'Cincin Penguat'.")
                player["inventory"].remove("Kristal Langka")
                player["inventory"].append("Cincin Penguat")
                player["attack"] += 5
                player["max_health"] += 10
                print_slow("Anda mendapatkan Cincin Penguat! ATK +5, Max HP +10.")
            else:
                print_slow("Anda mendekati orang tua itu.")
                print_slow("'Anak muda,' katanya tanpa menoleh. 'Aku merasakan energi yang kuat darimu.'")
                print_slow("'Aku kehilangan sesuatu yang berharga, sebuah kristal langka yang jatuh di Gua Kristal. Jika kamu bisa menemukannya untukku, aku akan memberimu imbalan yang pantas.'")
        elif choice == '4':
            lembah_permulaan()
            break
        else:
            print("Pilihan tidak valid.")

def shop():
    """Fungsi untuk toko."""
    clear_screen()
    print_slow("Selamat datang di Toko Serba Ada!")
    
    while True:
        show_stats()
        print("\nBarang yang dijual:")
        i = 1
        for item, details in shop_items.items():
            print(f"{i}. {item} - {details['price']}G ({details['description']})")
            i += 1
        
        print(f"{i}. Keluar dari toko.")
        
        choice = input("Apa yang ingin Anda beli? (masukkan nomor): ").strip()
        
        if choice.isdigit() and 1 <= int(choice) <= len(shop_items):
            item_name = list(shop_items.keys())[int(choice) - 1]
            item_info = shop_items[item_name]
            
            if player["gold"] >= item_info["price"]:
                player["gold"] -= item_info["price"]
                print_slow(f"Anda membeli {item_name}.")
                
                # Logika penambahan item
                if item_name == "Ramuan Penyembuh":
                    player["inventory"].append(item_name)
                elif item_name == "Pedang Besi":
                    player["attack"] += 5
                    # Hapus item dari toko setelah dibeli
                    del shop_items[item_name]
                elif item_name == "Perisai Kayu":
                    player["max_health"] += 20
                    player["health"] += 20
                    # Hapus item dari toko setelah dibeli
                    del shop_items[item_name]
            else:
                print_slow("Maaf, gold Anda tidak cukup.")
        elif choice.isdigit() and int(choice) == len(shop_items) + 1:
            print_slow("Terima kasih sudah berkunjung!")
            break
        else:
            print("Pilihan tidak valid.")


def hutan_kabut():
    """Lokasi Hutan, bertemu mini-boss pertama."""
    clear_screen()
    show_stats()
    print_slow("Anda memasuki Hutan Kabut. Suasananya lembab dan penuh dengan suara aneh.")
    print_slow("Di tengah jalan, Anda dihadang oleh 'Golem Lumut', sebuah monster tanaman raksasa.")
    print_slow("Golem itu menghalangi jalan. Ia terlihat lambat tapi kuat.")

    while True:
        print("\nPilihan:")
        print("1. Lawan Golem Lumut secara langsung.")
        print("2. Coba cari jalan memutar (membutuhkan kecerdasan).")
        if "Minyak Pelumas" in player["inventory"]:
            print("3. Gunakan Minyak Pelumas pada sendi-sendinya yang berkarat.")
        
        choice = input("Apa yang akan Anda lakukan?: ").strip()
        
        if choice == '1':
            player["dragon_affinity"] -= 1
            print_slow("Anda memilih jalur kekerasan. Pertarungan tak terhindarkan!")
            if combat("Golem Lumut", 40, 8):
                print_slow("Setelah pertarungan sengit, Golem Lumut hancur berkeping-keping.")
                print_slow("Anda mendapatkan 'Serpihan Logam Ajaib' dari intinya dan 30G.")
                player["inventory"].append("Serpihan Logam Ajaib")
                player["gold"] += 30
                kaki_gunung()
            else:
                lembah_permulaan() # Kembali jika lari
            break
        elif choice == '2':
            print_slow("Anda mencoba mencari jalan lain. Setelah berputar-putar, Anda menemukan jalan sempit di antara bebatuan.")
            print_slow("Anda berhasil melewati Golem tanpa terdeteksi.")
            player["dragon_affinity"] += 1
            kaki_gunung()
            break
        elif choice == '3' and "Minyak Pelumas" in player["inventory"]:
            player["dragon_affinity"] += 2
            player["inventory"].remove("Minyak Pelumas")
            print_slow("Anda mendekat dengan hati-hati dan mengoleskan minyak pada sendi Golem yang berkarat.")
            print_slow("Dengan gerakan yang lebih lancar, Golem itu tersenyum (jika bisa) dan menyingkir, memberikan Anda jalan.")
            print_slow("Sebagai ucapan terima kasih, ia memberikan 'Batu Kehidupan'.")
            player["inventory"].append("Batu Kehidupan")
            player["max_health"] += 20
            player["health"] += 20
            kaki_gunung()
            break
        else:
            print("Pilihan tidak valid.")

def gua_kristal():
    """Lokasi Gua, mendapatkan item."""
    clear_screen()
    show_stats()
    print_slow("Gua ini dipenuhi kristal yang berpendar dengan cahaya lembut.")
    print_slow("Di tengah gua, ada sebuah altar kuno.")
    print_slow("Di atas altar, ada dua benda: sebuah pedang tajam ('Pedang Pembunuh Naga') dan sebuah permata indah ('Permata Naga').")
    print_slow("Anda merasa hanya bisa mengambil satu.")
    
    # Quest Item
    found_rare_crystal = False
    
    while True:
        print("\nPilihan:")
        print("1. Ambil Pedang Pembunuh Naga.")
        print("2. Ambil Permata Naga.")
        print("3. Periksa sekitar gua lebih teliti.")
        choice = input("Apa yang akan Anda ambil? (1/2/3): ").strip()
        
        if choice == '1':
            print_slow("Anda mengambil pedang itu. Aura kekuatan dan kebencian terpancar darinya.")
            player["inventory"].append("Pedang Pembunuh Naga")
            player["attack"] += 15
            player["dragon_affinity"] -= 5
            break
        elif choice == '2':
            print_slow("Anda mengambil permata itu. Rasanya hangat dan penuh dengan energi kehidupan.")
            player["inventory"].append("Permata Naga")
            player["dragon_affinity"] += 5
            break
        elif choice == '3':
            if not found_rare_crystal:
                print_slow("Anda melihat kilatan aneh di balik tumpukan kristal. Anda mendekat dan menemukan 'Kristal Langka'.")
                player["inventory"].append("Kristal Langka")
                found_rare_crystal = True
            else:
                print_slow("Anda sudah mengambil semua yang ada di sini.")
        else:
            print("Pilihan tidak valid.")
            
    print_slow("Setelah mengambil item, jalan keluar terbuka di belakang altar.")
    kaki_gunung()

def kaki_gunung():
    """Lokasi sebelum puncak, bertemu mini-boss kedua."""
    clear_screen()
    show_stats()
    print_slow("Anda tiba di kaki gunung. Jalan menuju puncak dijaga oleh 'Gryphon Penjaga'.")
    print_slow("Gryphon itu terlihat agung dan waspada. 'Hanya yang layak yang boleh lewat!' katanya dengan suara menggelegar.")
    
    while True:
        print("\nPilihan:")
        print("1. 'Aku datang untuk menantang naga. Minggir!' (Lawan Gryphon).")
        if "Serpihan Logam Ajaib" in player["inventory"]:
            print("2. Tunjukkan Serpihan Logam Ajaib.")
        if "Batu Kehidupan" in player["inventory"]:
            print("3. Tunjukkan Batu Kehidupan.")
        print("4. Lihat Peta.")
            
        choice = input("Apa tindakanmu?: ").strip()

        if choice == '1':
            player["dragon_affinity"] -= 2
            print_slow("Anda memilih bertarung. Gryphon meraung dan menyerang!")
            if combat("Gryphon Penjaga", 60, 15):
                print_slow("Gryphon terkulai lemas. 'Kamu... kuat,' katanya. 'Lanjutkan... jika berani.'")
                print_slow("Anda mendapatkan 50G.")
                player["gold"] += 50
                puncak_naga()
            else:
                lembah_permulaan()
            break
        elif choice == '2' and "Serpihan Logam Ajaib" in player["inventory"]:
            player["dragon_affinity"] += 1
            print_slow("Anda menunjukkan serpihan itu. Mata Gryphon terbelalak.")
            print_slow("'Benda itu... dari penjaga hutan. Kamu pasti punya niat baik. Lewatlah.'")
            print_slow("Gryphon menyingkir dan memberikan Anda 'Bulu Emas' sebagai tanda hormat.")
            player["inventory"].append("Bulu Emas")
            puncak_naga()
            break
        elif choice == '3' and "Batu Kehidupan" in player["inventory"]:
            player["dragon_affinity"] += 2
            print_slow("Anda menunjukkan Batu Kehidupan. Cahayanya menenangkan Gryphon.")
            print_slow("'Energi kehidupan! Kamu adalah teman alam. Lewatlah, pejuang yang bijak.'")
            puncak_naga()
            break
        elif choice == '4':
            show_map()
            show_stats()
        else:
            print("Pilihan tidak valid.")

def dragon_combat():
    """Sistem pertarungan multi-fase khusus untuk Naga."""
    
    # --- FASE 1 ---
    enemy_name = "Naga Safir (Fase 1)"
    enemy_health = 150
    enemy_max_health = 150
    enemy_attack = 20
    phase = 1
    
    print_slow(f"Pertarungan terakhir dimulai! Anda melawan {enemy_name}!")

    while player["health"] > 0 and enemy_health > 0:
        # Transisi Fase
        if enemy_health <= enemy_max_health * 0.5 and phase == 1:
            phase = 2
            enemy_name = "Naga Safir (Fase 2 - Murka)"
            enemy_attack = 25
            print_slow("Naga Safir mengaum marah! Sisiknya memerah karena panas!")
            print_slow("Dia memasuki fase kedua!")

        if enemy_health <= enemy_max_health * 0.2 and phase == 2:
            phase = 3
            enemy_name = "Naga Safir (Fase 3 - Putus Asa)"
            enemy_attack = 30
            print_slow("Naga Safir terlihat putus asa! Matanya menyala dengan kekuatan mentah!")
            print_slow("Dia memasuki fase terakhir!")

        show_stats()
        print(f"{enemy_name} HP: {enemy_health}/{enemy_max_health}")
        print("\nPilihan Aksi:")
        print("1. Serang")
        print("2. Bertahan")
        print("3. Gunakan Item")

        choice = input("Pilihanmu: ").strip()
        is_defending = False

        # Giliran Pemain
        if choice == "1":
            roll = roll_dice()
            if roll >= 18:
                player_damage = player['attack'] * 2
                print_slow("Serangan Kritis!")
            elif roll >= 7:
                player_damage = player['attack'] + random.randint(0, 6)
            else:
                player_damage = 0
                print_slow("Seranganmu meleset!")
            
            enemy_health -= max(0, player_damage)
            print_slow(f"Anda menyerang {enemy_name} dan memberikan {player_damage} damage!")

        elif choice == "2":
            is_defending = True
            print_slow("Anda bersiap menahan serangan.")

        elif choice == "3":
            if "Ramuan Penyembuh" in player["inventory"]:
                player["inventory"].remove("Ramuan Penyembuh")
                heal_amount = 50
                player["health"] = min(player["max_health"], player["health"] + heal_amount)
                print_slow(f"Anda memulihkan {heal_amount} HP.")
            else:
                print("Tidak ada 'Ramuan Penyembuh'.")
                continue
        else:
            print("Pilihan tidak valid.")
            continue
            
        if enemy_health <= 0:
            return True

        # Giliran Naga
        print_slow("Naga mengambil giliran...")
        
        # Pola Serangan Fase 3
        if phase == 3 and random.random() < 0.4: # 40% kemungkinan serangan ganda
            print_slow("Naga menyerang dengan membabi buta!")
            for i in range(2):
                if player["health"] > 0:
                    enemy_damage = random.randint(enemy_attack - 5, enemy_attack + 5)
                    if is_defending:
                        enemy_damage //= 2
                    player["health"] -= enemy_damage
                    print_slow(f"Serangan ke-{i+1}: Anda menerima {enemy_damage} damage!")
        
        # Pola Serangan Fase 2
        elif phase >= 2 and random.random() < 0.3: # 30% kemungkinan semburan api
            print_slow("Naga menyemburkan api!")
            enemy_damage = enemy_attack + 10 # Damage lebih tinggi
            if is_defending:
                enemy_damage //= 2
            player["health"] -= enemy_damage
            print_slow(f"Semburan api memberikan {enemy_damage} damage!")
        
        # Serangan Normal
        else:
            enemy_damage = random.randint(enemy_attack - 3, enemy_attack + 3)
            if is_defending:
                enemy_damage //= 2
            player["health"] -= enemy_damage
            print_slow(f"Naga menyerang dan memberikan {enemy_damage} damage!")

        if player["health"] <= 0:
            return False
            
    return enemy_health <= 0


def puncak_naga():
    """Lokasi final, bertemu dengan naga."""
    clear_screen()
    show_stats()
    print_slow("Anda akhirnya tiba di puncak. Sebuah gua besar menganga di depan Anda, sarang sang naga.")
    print_slow("Anda masuk. Di tengah tumpukan emas, seekor naga raksasa berwarna biru safir sedang tidur.")
    print_slow("Naga itu membuka matanya. Matanya bijaksana, tidak jahat seperti yang Anda bayangkan.")
    print(DRAGON_ART)
    print_slow("'Jadi,' kata naga itu dengan suara yang dalam. 'Makhluk kecil pembawa takdir telah tiba.'")

    # Ending ditentukan di sini
    if player["dragon_affinity"] <= -5 and "Pedang Pembunuh Naga" in player["inventory"]:
        print_slow("'Aku melihat pedang itu di tanganmu. Kamu datang untuk darah,' kata naga, bersiap untuk bertarung.")
        print_slow("Tidak ada jalan lain. Pertarungan terakhir untuk menentukan takdir pulau ini!")
        if dragon_combat():
            victory("Dengan sabetan terakhir, Naga Safir yang agung tumbang. Anda telah memenuhi misi Anda. Pulau ini sunyi tanpa penjaganya, tetapi Anda menang. (ENDING 1/3)")
        else:
            game_over("Kekuatan Naga terlalu besar. Tubuhmu hancur lebur. (ENDING 2/3)")
    
    elif player["dragon_affinity"] >= 5 and "Permata Naga" in player["inventory"]:
        print_slow("Naga melihat Permata di tanganmu. Matanya melembut.")
        print_slow("'Permata itu... kembaran dari permata di jantungku. Kamu tidak datang untuk bertarung, bukan?'")
        print_slow("Anda punya pilihan terakhir.")
        
        while True:
            print("\nPilihan:")
            print("1. 'Aku datang untuk mengakhiri tiranimu!' (Tetap bertarung).")
            print("2. 'Aku datang untuk mengerti. Siapa kamu?'")
            
            choice = input("Pilihan finalmu: ").strip()
            
            if choice == '1':
                print_slow("'Sayang sekali,' desah naga. Pertarungan pun dimulai.")
                if dragon_combat():
                    victory("Naga itu kalah, hatinya patah karena pengkhianatanmu. Anda menang, tetapi dengan rasa hampa. (ENDING 1/3)")
                else:
                    game_over("Anda mencoba melawan, tetapi hatimu ragu. Naga dengan mudah mengalahkanmu. (ENDING 2/3)")
                break
            elif choice == '2':
                print_slow("Naga tersenyum. 'Aku bukan tiran. Aku adalah penjaga keseimbangan pulau ini.'")
                print_slow("Naga menceritakan sejarah kuno pulau dan bagaimana misimu adalah kesalahpahaman dari penciptamu.")
                print_slow("Anda menunjukkan Permata Naga, dan permata itu terbang dan menyatu dengan dada sang naga, membuatnya bersinar terang.")
                print_slow("'Kamu... telah memulihkan kekuatanku yang hilang. Aku berhutang padamu,' kata naga dengan lembut.")
                print_slow("'Tinggallah di sini. Jadilah rekanku, penjaga pulau ini. Bersama-sama, kita bisa menciptakan surga.'")
                print_slow("Sebagai seorang petualang, tujuanmu adalah mencari makna. Mungkin... ini adalah tujuan yang baru.")
                wedding_ending("Anda menerima tawaran itu. Catboy dan Naga, dua entitas yang berbeda, bersatu untuk menjaga pulau selamanya. Dan ya, mereka 'menikah' dalam artian spiritual yang mendalam. (ENDING 3/3)")
                break
            else:
                print("Pilihan tidak valid.")

    else:
        print_slow("'Niatmu tidak jelas, wahai makhluk fana,' kata naga. 'Kamu tidak membawa kebencian murni, juga tidak membawa kedamaian sejati.'")
        print_slow("'Ketidakpastian adalah racun. Aku tidak bisa membiarkanmu hidup.'")
        print_slow("Naga menyerang tanpa ampun!")
        if dragon_combat():
             victory("Dengan sabetan terakhir, Naga Safir yang agung tumbang. Anda telah memenuhi misi Anda. Pulau ini sunyi tanpa penjaganya, tetapi Anda menang. (ENDING 1/3)")
        else:
            game_over("Keraguan Anda menjadi akhir Anda. Anda dikalahkan oleh Naga. (ENDING 2/3)")

# ======================================================================================
# MAIN GAME LOOP
# ======================================================================================

if __name__ == "__main__":
    try:
        # Menambahkan beberapa item di awal untuk variasi
        player["inventory"].append("Minyak Pelumas")
        intro()
    except SystemExit:
        print("\nTerima kasih telah bermain!")
    except (KeyboardInterrupt, EOFError):
        print("\nGame dihentikan secara paksa.")
