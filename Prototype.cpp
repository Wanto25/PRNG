#include <iostream>
#include <iomanip>
#include <limits>
#include <string>

using namespace std;

// Fungsi untuk membersihkan buffer input dari sisa karakter 
// termasuk jika pengguna memasukkan huruf yang bisa menyebabkan infinite loop
void clearInput() {
    cin.clear();
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
}

int main() {
    // Menggunakan long long untuk mencegah integer overflow pada operasi matematis
    long long a = 0, c = 0, m = 0, x = 0, n_max = 0;

    cout << "===================================================\n";
    cout << "      L I N E A R   C O N G R U E N T I A L        \n";
    cout << "             G E N E R A T O R (LCG)               \n";
    cout << "===================================================\n";
    cout << " Rumus Utama: X_n = (a * X_n-1 + c) mod m          \n";
    cout << "---------------------------------------------------\n\n";

    // Input Modulus (m)
    while (true) {
        cout << "[+] Masukkan Modulus (m)    [Syarat: m > 0]       : ";
        if (cin >> m && m > 0) break;
        cout << "    [!] Error: Modulus (m) harus angka positif lebih besar dari 0.\n";
        clearInput();
    }

    // Input Multiplier (a)
    while (true) {
        cout << "[+] Masukkan Multiplier (a) [Syarat: 0 <= a < m]  : ";
        if (cin >> a && a >= 0 && a < m) break;
        cout << "    [!] Error: Multiplier (a) harus dalam rentang [0, " << (m - 1) << "].\n";
        clearInput();
    }

    // Input Increment (c)
    while (true) {
        cout << "[+] Masukkan Increment (c)  [Syarat: 0 <= c < m]  : ";
        if (cin >> c && c >= 0 && c < m) break;
        cout << "    [!] Error: Increment (c) harus dalam rentang [0, " << (m - 1) << "].\n";
        clearInput();
    }

    // Input Seed (X_0)
    while (true) {
        cout << "[+] Masukkan Seed Awal (X0) [Syarat: 0 <= X0 < m] : ";
        if (cin >> x && x >= 0 && x < m) break;
        cout << "    [!] Error: Seed Awal (X0) harus dalam rentang [0, " << (m - 1) << "].\n";
        clearInput();
    }

    // Input Iterations (n)
    while (true) {
        cout << "[+] Masukkan Batas (n)      [Syarat: n >= 0]      : ";
        if (cin >> n_max && n_max >= 0) break;
        cout << "    [!] Error: Batas iterasi harus bernilai 0 atau lebih.\n";
        clearInput();
    }

    // Menyimpan nilai x awal
    long long initial_x = x;

    cout << "\n===================================================\n";
    cout << " Persamaan: X_n = (" << a << " * X_n-1 + " << c << ") mod " << m << "\n";
    cout << " Nilai Awal: X_0 = " << initial_x << "\n";
    cout << "===================================================\n\n";

    // Header tabel hasil algoritma
    cout << setw(8) << "n" << " |" << setw(15) << "X_n" << "\n";
    cout << "---------+----------------\n";

    // Menampilkan nilai X_0
    cout << setw(8) << 0 << " |" << setw(15) << initial_x << "\n";

    // Perulangan LCG
    for (long long n = 1; n <= n_max; ++n) {
        // Karena menggunakan long long, (a * x + c) akan sangat kecil probabilitasnya
        // untuk terkena overflow sebelum dimodulo, kecuali variabelnya super besar.
        x = (a * x + c) % m;
        cout << setw(8) << n << " |" << setw(15) << x << "\n";
    }

    cout << "\n---------------------------------------------------\n";
    cout << " Program selesai!\n";
    
    // Membersihkan buffer input sisa (seperti newline dari input 'n_max' di atas)
    clearInput();
    
    // Program akan pause dan menunggu respon user (klik Enter) 
    // agar layar tidak tertutup secara tiba-tiba di CMD/Executable Windows.
    cin.get(); 

    return 0;
}
