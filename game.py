import random
import time

class GameABC:
    def __init__(self):
        self.alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.score = 0
        self.level = 0
        
    def display_header(self):
        print("\n" + "="*40)
        print("      🎮 GAME ABC 5 DASAR 🎮")
        print("="*40)
        
    def level_1_pengenalan(self):
        """Level 1: Pengenalan Huruf Dasar"""
        print("\n📚 LEVEL 1: Pengenalan Huruf Dasar")
        print("Pilih huruf yang benar dari pilihan yang diberikan!\n")
        
        score = 0
        for i in range(5):
            correct_letter = random.choice(self.alphabet)
            options = [correct_letter]
            
            # Tambah 3 pilihan salah
            for _ in range(3):
                wrong = random.choice(self.alphabet)
                while wrong in options:
                    wrong = random.choice(self.alphabet)
                options.append(wrong)
            
            random.shuffle(options)
            
            print(f"\nSoal {i+1}: Pilih huruf '{correct_letter}'")
            for idx, opt in enumerate(options, 1):
                print(f"  {idx}. {opt}")
            
            jawab = input("Masukkan nomor pilihan (1-4): ").strip()
            
            if jawab in ['1', '2', '3', '4']:
                if options[int(jawab)-1] == correct_letter:
                    print("✅ Benar!")
                    score += 20
                else:
                    print(f"❌ Salah! Jawaban benar adalah {correct_letter}")
            else:
                print("❌ Input tidak valid!")
        
        print(f"\n📊 Skor Level 1: {score}/100")
        self.score += score
        return score
    
    def level_2_urutan(self):
        """Level 2: Mengurutkan Huruf"""
        print("\n🔤 LEVEL 2: Mengurutkan Huruf Alfabet")
        print("Urutkan huruf-huruf berikut secara benar!\n")
        
        score = 0
        for i in range(3):
            start = random.randint(0, 20)
            letters = list(self.alphabet[start:start+5])
            shuffled = letters.copy()
            random.shuffle(shuffled)
            
            print(f"\nSoal {i+1}: Urutkan huruf ini: {' '.join(shuffled)}")
            print(f"Urutan yang benar: {' '.join(letters)}")
            
            jawab = input("Masukkan urutan huruf (contoh: A B C D E): ").strip().upper()
            jawab_list = jawab.split()
            
            if jawab_list == letters:
                print("✅ Benar!")
                score += 33
            else:
                print(f"❌ Salah! Urutan benar: {' '.join(letters)}")
        
        print(f"\n📊 Skor Level 2: {score}/100")
        self.score += score
        return score
    
    def level_3_kuis(self):
        """Level 3: Kuis Pencocokan Cepat"""
        print("\n⚡ LEVEL 3: Kuis Pencocokan Cepat")
        print("Jawab pertanyaan dengan cepat dan tepat!\n")
        
        kuis = [
            ("Huruf ke-1 dalam alfabet?", "A"),
            ("Huruf ke-5 dalam alfabet?", "E"),
            ("Huruf ke-8 dalam alfabet?", "H"),
            ("Huruf ke-13 dalam alfabet?", "M"),
            ("Huruf ke-26 dalam alfabet?", "Z"),
        ]
        
        score = 0
        for idx, (pertanyaan, jawaban) in enumerate(kuis, 1):
            print(f"Soal {idx}: {pertanyaan}")
            jawab = input("Jawaban: ").strip().upper()
            
            if jawab == jawaban:
                print("✅ Benar!")
                score += 20
            else:
                print(f"❌ Salah! Jawaban benar: {jawaban}")
        
        print(f"\n📊 Skor Level 3: {score}/100")
        self.score += score
        return score
    
    def level_4_urutan_dinamis(self):
        """Level 4: Urutan Dinamis dengan Waktu"""
        print("\n⏱️ LEVEL 4: Urutan Dinamis (dengan waktu)")
        print("Urutkan huruf dengan benar dalam waktu terbatas!\n")
        
        score = 0
        waktu_limit = 30
        
        for i in range(3):
            start = random.randint(0, 22)
            panjang = random.randint(4, 6)
            letters = list(self.alphabet[start:start+panjang])
            shuffled = letters.copy()
            random.shuffle(shuffled)
            
            print(f"\nSoal {i+1}: Urutkan dengan benar!")
            print(f"Huruf: {' '.join(shuffled)}")
            
            start_time = time.time()
            jawab = input(f"Urutan (waktu terbatas {waktu_limit}s): ").strip().upper()
            elapsed = time.time() - start_time
            
            jawab_list = jawab.split()
            
            if elapsed > waktu_limit:
                print("⏰ Waktu habis!")
            elif jawab_list == letters:
                print("✅ Benar!")
                if elapsed < 10:
                    score += 40
                elif elapsed < 20:
                    score += 30
                else:
                    score += 20
            else:
                print(f"❌ Salah! Urutan benar: {' '.join(letters)}")
        
        print(f"\n📊 Skor Level 4: {score}/100")
        self.score += score
        return score
    
    def level_5_challenge(self):
        """Level 5: Challenge Akhir - Kombinasi Semua"""
        print("\n🏆 LEVEL 5: CHALLENGE AKHIR - Kombinasi Semua!")
        print("Gabungan dari semua level! Tunjukkan kemampuanmu!\n")
        
        score = 0
        
        # Challenge 1: Cari posisi huruf
        print("Challenge 1: Cari posisi huruf dalam alfabet!")
        target = random.choice(self.alphabet)
        correct_pos = ord(target) - ord('A') + 1
        
        print(f"Huruf '{target}' ada di posisi ke berapa?")
        try:
            jawab = int(input("Masukkan angka posisi: "))
            if jawab == correct_pos:
                print("✅ Benar!")
                score += 25
            else:
                print(f"❌ Salah! Posisi benar: {correct_pos}")
        except:
            print("❌ Input tidak valid!")
        
        # Challenge 2: Urutkan acak huruf yang lebih banyak
        print("\nChallenge 2: Urutkan 7 huruf acak!")
        start = random.randint(0, 19)
        letters = list(self.alphabet[start:start+7])
        shuffled = letters.copy()
        random.shuffle(shuffled)
        
        print(f"Huruf: {' '.join(shuffled)}")
        jawab = input("Urutan benar: ").strip().upper()
        jawab_list = jawab.split()
        
        if jawab_list == letters:
            print("✅ Benar!")
            score += 25
        else:
            print(f"❌ Salah! Urutan benar: {' '.join(letters)}")
        
        # Challenge 3: Soal cerita
        print("\nChallenge 3: Soal Cerita!")
        print("Jika A=1, B=2, C=3, dst, maka huruf yang mewakili angka 9 adalah?")
        jawab = input("Jawaban: ").strip().upper()
        if jawab == "I":
            print("✅ Benar!")
            score += 25
        else:
            print(f"❌ Salah! Jawaban benar: I")
        
        # Challenge 4: Hitung huruf sama
        print("\nChallenge 4: Hitung berapa banyak huruf 'A' dalam alfabet?")
        jawab = input("Jawaban: ").strip()
        if jawab == "1":
            print("✅ Benar!")
            score += 25
        else:
            print(f"❌ Salah! Jawaban benar: 1")
        
        print(f"\n📊 Skor Level 5: {score}/100")
        self.score += score
        return score
    
    def tampilkan_hasil(self):
        """Tampilkan hasil akhir"""
        total_skor = self.score
        print("\n" + "="*40)
        print("         🎉 HASIL AKHIR 🎉")
        print("="*40)
        print(f"Total Skor: {total_skor}/500")
        
        persentase = (total_skor / 500) * 100
        print(f"Persentase: {persentase:.1f}%")
        
        if persentase >= 90:
            print("Grade: 🏆 A - Luar Biasa!")
        elif persentase >= 80:
            print("Grade: ⭐ B - Sangat Baik!")
        elif persentase >= 70:
            print("Grade: 👍 C - Baik!")
        elif persentase >= 60:
            print("Grade: 📚 D - Cukup!")
        else:
            print("Grade: 💪 E - Perlu Belajar Lebih Lagi!")
        
        print("="*40 + "\n")
    
    def mulai_game(self):
        """Main game flow"""
        self.display_header()
        print("Selamat datang di Game ABC 5 Dasar!")
        print("Ada 5 level yang akan kamu mainkan.\n")
        input("Tekan Enter untuk memulai...")
        
        self.level_1_pengenalan()
        input("\nTekan Enter untuk melanjutkan ke Level 2...")
        
        self.level_2_urutan()
        input("\nTekan Enter untuk melanjutkan ke Level 3...")
        
        self.level_3_kuis()
        input("\nTekan Enter untuk melanjutkan ke Level 4...")
        
        self.level_4_urutan_dinamis()
        input("\nTekan Enter untuk melanjutkan ke Level 5...")
        
        self.level_5_challenge()
        
        self.tampilkan_hasil()
        
        lagi = input("Ingin bermain lagi? (ya/tidak): ").strip().lower()
        if lagi == "ya":
            self.score = 0
            self.mulai_game()
        else:
            print("Terima kasih sudah bermain! Sampai jumpa! 👋")


if __name__ == "__main__":
    game = GameABC()
    game.mulai_game()
