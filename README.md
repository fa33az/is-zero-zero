# is-zero-zero

```
  _____               ______                     ______
  |_   _|             |___  /                    |___  /
    | |  ___ ______ ___  / / ___ _ __ ___ ______  / / ___ _ __ ___
    | | / __|______/ _ \/ / / _ \ '__/ _ \______/ / / _ \ '__/ _ \
   _| |_\__ \     |  __/ /_|  __/ | | (_) |    / /_|  __/ | | (_) |
  |_____|___/      \___\___/\___|_|  \___/    /_____\___|_|  \___/
```

> **"The definitive, multi-disciplinary, and highly overengineered proof suite verifying the mathematical, logical, and structural equivalence of $0 \equiv 0$."**

---

## 📌 Executive Summary

Dalam rekayasa perangkat lunak dan matematika murni, pernyataan `0 == 0` sering kali dianggap sebagai aksioma dasar yang tidak perlu dipertanyakan lagi. Namun, di bawah kondisi sistem nyata, memori tidak stabil, ataupun potensi gangguan bit kosmik (*bit-flip*), kebenaran ini tidak boleh diasumsikan begitu saja.

`is-zero-zero` adalah pustaka Python satirical yang dirancang dengan keseriusan teknis tingkat tinggi (*industrial-grade engineering*) untuk memverifikasi kebenaran fundamental $0 \equiv 0$ menggunakan **20 pembuktian lintas-disiplin**.

---

## 🛠️ Cara Kerja (How It Works)

Setiap pembuktian diisolasi ke dalam modul **Prover Agent** mandiri yang mewarisi kelas abstrak `BaseProver`. Sebuah `VerificationEngine` secara dinamis mencari dan menginisialisasi semua agen ini melalui refleksi runtime, mengeksekusi pengujian secara paralel/sekuensial, mengukur performa dalam mikrodetik, dan menyusun laporan konsistensi aritmatika.

Berikut adalah rincian 20 metode pembuktian yang didukung:

### 1. Aritmatika & Analisis Matematika (`arithmetic.py`)
* **Additive Inverse Subtraction**: Memverifikasi sifat dasar identitas aditif pada medan matematika, yakni $x - x = 0$. Dalam hal ini, mengevaluasi $0 - 0 = 0$.
* **Symbolic Limit Continuity**: Menggunakan pustaka komputasi simbolik `sympy` untuk menghitung limit kontinu dari fungsi identitas $f(x) = x$ saat $x \to 0$ dari sisi kiri dan kanan, memastikan kontinuitas mutlak pada titik nol.
* **Trivial Matrix Determinant**: Membuktikan secara aljabar linear bahwa determinan matriks nol ukuran $2 \times 2$ (menggunakan persamaan $ad - bc$) adalah identik dengan nol menggunakan pustaka `numpy`.
* **Peano Axiomatic Induction**: Memodelkan bilangan natural berdasarkan Aksioma Peano, di mana angka nol didefinisikan sebagai elemen awal tanpa suksesor, lalu memverifikasi refleksivitas relasi kesamaan pada elemen awal tersebut.

### 2. Logika Proposisional & Aljabar Boolean (`logical.py`)
* **Bitwise Operator Identity**: Menguji operasi gerbang logika tingkat rendah pada tingkat bit. Memastikan bahwa $0 \ \& \ 0 = 0$, $0 \ | \ 0 = 0$, $0 \oplus 0 = 0$, dan operasi negasi komplemen dua $\sim(-1)$ seluruhnya menghasilkan nilai nol.
* **Boolean Representation**: Mengevaluasi bahwa representasi logis `False` setara secara biner dengan `0` di Python, dan membuktikan refleksivitas `False == False`.
* **De Morgan Boolean Negation**: Membuktikan Hukum De Morgan $\neg(A \lor B) \equiv \neg A \land \neg B$ menggunakan input kebenaran yang menghasilkan nilai nol logis (`False`).

### 3. Arsitektur Memori & Runtime (`identity.py`)
* **CPython Small Integer Cache**: Membuktikan bahwa CPython menyimpan angka $-5$ hingga $256$ di memori konstan secara permanen. Dua variabel independen yang mengevaluasi ke `0` diverifikasi merujuk ke alamat heap fisik yang persis sama memakai operator `is`.
* **Memory Address Pointer Equality**: Membandingkan pointer memori mentah menggunakan fungsi `id()` untuk memastikan representasi memori literal `0` adalah identik.
* **Integer Hash Invariance**: Memverifikasi sifat hashing integer di Python di mana hash dari nilai `0` harus mengembalikan nilai hash `0` secara invarian.

### 4. Floating-Point & IEEE-754 (`floating_point.py`)
* **Negative Zero Equivalence**: Sesuai dengan spesifikasi IEEE-754, angka floating-point memiliki representasi bit yang berbeda untuk $+0.0$ (bit tanda `0`) dan $-0.0$ (bit tanda `1`). Prover ini membongkar representasi bit tersebut di level biner dan memverifikasi bahwa mesin memproses perbandingannya sebagai bernilai sama.
* **Machine Epsilon Underflow Bound**: Membuktikan batas presisi mesin (*machine epsilon* $\epsilon$). Menunjukkan bahwa penambahan nol ke konstanta mengembalikan nilai asli secara identik ($1.0 + 0.0 \equiv 1.0$).

### 5. Kompilator & Bytecode (`bytecode.py`)
* **CPython Compiler Behavior**: Membongkar instruksi bytecode Python menggunakan pustaka `dis` untuk menganalisis apakah kompilator melakukan optimasi *constant folding* secara statis pada kode biner `0 == 0`, atau mengevaluasinya secara dinamis di runtime menggunakan instruksi `COMPARE_OP`.
* **Abstract Syntax Tree (AST) Parsing**: Mengurai ekspresi `"0 == 0"` menjadi pohon sintaksis menggunakan pustaka `ast` untuk memastikan tata bahasa parser mengenali perbandingan tersebut sebagai perbandingan bernilai konstan yang sah.

### 6. Aljabar Abstrak (`algebraic.py`)
* **Additive Group Identity**: Membuktikan secara teori grup aljabar bahwa nol adalah satu-satunya elemen identitas unik di grup $(\mathbb{Z}, +)$ dengan mengujinya pada domain elemen $[-100, 100]$.
* **Trivial Ring Isomorphism**: Memodelkan ring trivial berisi satu elemen $\{0\}$ dan memverifikasi pemetaan isomorfisma homomorfik $f(x) = x$ yang menjaga struktur ring tetap valid.

### 7. Statistik Matematika (`statistical.py`)
* **Two-Sample Kolmogorov-Smirnov Test**: Melakukan pengujian hipotesis non-parametrik menggunakan pustaka `scipy.stats` pada dua sampel berisi data nol untuk membuktikan probabilitas ($p\text{-value} = 1.0$) bahwa kedua sampel ditarik dari distribusi kontinu yang identik.
* **Zero-Variance Analysis**: Memverifikasi momen statistik kedua (varians) dari populasi nol bernilai persis $0.0$, yang membuktikan semua titik data tidak menyimpang dari rata-ratanya.

### 8. Fisika Quantum & Machine Learning (`quantum.py`, `neural.py`)
* **Quantum Qubit Measurement**: Mensimulasikan satu qubit status quantum yang diinisialisasi dalam status dasar $|0\rangle$. Menggunakan formalisme bra-ket Dirac untuk menguji matriks proyeksi pengukuran, membuktikan status runtuh (*state collapse*) menghasilkan nilai nol dengan probabilitas mutlak $1.0$.
* **Neural Network Convergence**: Melatih jaringan saraf tiruan satu neuron menggunakan algoritma *Gradient Descent* untuk memetakan input acak ke output nol. Setelah bobot ($w$) dan bias ($b$) konvergen mendekati nilai nol, model diuji dengan input $0$ untuk memastikan prediksi output bernilai nol di bawah batas toleransi numerik.

---

## 🚀 Cara Menjalankan (How to Run)

### Prerequisites

Pastikan Anda memiliki Python 3.8 ke atas. Instal dependensi library terlebih dahulu:

```bash
pip install -r requirements.txt
pip install -e .
```

### 1. Menjalankan Dashboard Pembuktian (CLI)

Gunakan modul CLI untuk memicu verifikasi multi-paradigma dan menampilkan log tabel performa:

```bash
python -m is_zero_zero.cli
```

### 2. Menjalankan Uji Otomatis (Unit Tests)

Jalankan pengujian menggunakan `pytest` untuk memastikan seluruh logika matematika di pustaka ini bekerja secara konsisten:

```bash
python -m pytest tests/
```

---

## ✍️ Author

* **fa33az** - [GitHub Profile](https://github.com/fa33az)

---

## 📄 License

Proyek ini dirilis di bawah lisensi MIT. Silakan gunakan untuk keperluan pembelajaran atau sekadar mengisi waktu luang (*gabut*).
