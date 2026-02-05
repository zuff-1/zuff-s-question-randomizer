
from typing import List

class Question():

    def __init__(
            self,
            question: str,
            answer: str,
            options: List[str],
    ) -> None:
        self.question = question
        self.answer = answer
        self.options = options
        self.data = {}
        
        
ALL_QUESTIONS_LIST = [
        Question(
        question="Apa arti kata 'techne' sebagai akar kata teknologi?",
        answer="Serangkaian prinsip atau metode rasional yang berkaitan dengan pembuatan suatu objek",
        options=[
                "Ilmu tentang mesin listrik",
                "Serangkaian prinsip atau metode rasional yang berkaitan dengan pembuatan suatu objek",
                "Pengetahuan tentang komputer modern",
                "Keterampilan menggunakan alat elektronik",
                "Metode pemrograman komputer"
        ]
        ),

        Question(
        question="Siapa tokoh yang pertama kali menggunakan istilah teknologi dalam buku pada tahun 1706?",
        answer="Philips",
        options=[
                "Aristoteles",
                "Philips",
                "Isaac Newton",
                "Seymour Papert",
                "Mark Moore"
        ]
        ),

        Question(
        question="Teknologi pertama yang dimanfaatkan manusia pada zaman pra-sejarah menurut arkeolog adalah?",
        answer="Alat-alat batu",
        options=[
                "Api",
                "Alat-alat batu",
                "Tombak logam",
                "Tulisan",
                "Roda"
        ]
        ),

        Question(
        question="Pada zaman kuno, peradaban mana yang dikenal dengan pembangunan piramida?",
        answer="Mesir Kuno",
        options=[
                "Romawi",
                "Yunani",
                "Mesir Kuno",
                "Cina",
                "India"
        ]
        ),

        Question(
        question="Salah satu ciri utama perkembangan teknologi pada zaman pertengahan adalah?",
        answer="Berkembangnya seni dan penemuan kompas",
        options=[
                "Produksi mesin masal",
                "Penemuan internet",
                "Berkembangnya seni dan penemuan kompas",
                "Penggunaan listrik",
                "Pengembangan kecerdasan buatan"
        ]
        ),

        Question(
        question="Revolusi industri pertama kali terjadi pada abad ke berapa?",
        answer="Abad 17–18",
        options=[
                "Abad 5–10",
                "Abad 10–15",
                "Abad 17–18",
                "Abad 19–20",
                "Abad 20–21"
        ]
        ),

        Question(
        question="Contoh teknologi yang berfungsi untuk memanjakan manusia di era modern adalah?",
        answer="Sistem belanja online",
        options=[
                "Kapak batu",
                "Kompas",
                "Mesin uap",
                "Sistem belanja online",
                "Mesin ketik"
        ]
        ),

        Question(
        question="Apa kepanjangan dari Artificial Intelligence (AI)?",
        answer="Kecerdasan buatan",
        options=[
                "Kecerdasan alami",
                "Kecerdasan buatan",
                "Analisis informasi",
                "Automasi industri",
                "Ilmu komputer terapan"
        ]
        ),

        Question(
        question="Menurut H.A. Simon, Artificial Intelligence berkaitan dengan?",
        answer="Pemrograman komputer untuk melakukan hal yang dianggap cerdas oleh manusia",
        options=[
                "Pembuatan robot industri",
                "Pemrograman komputer untuk melakukan hal yang dianggap cerdas oleh manusia",
                "Pengolahan data statistik",
                "Penggunaan internet",
                "Sistem basis data"
        ]
        ),

        Question(
        question="Menurut Rich dan Knight, Artificial Intelligence adalah studi tentang?",
        answer="Membuat komputer melakukan hal yang lebih baik dilakukan manusia",
        options=[
                "Membuat komputer bekerja lebih cepat",
                "Membuat komputer melakukan hal yang lebih baik dilakukan manusia",
                "Membuat jaringan internet",
                "Membuat perangkat keras",
                "Membuat aplikasi mobile"
        ]
        ),

        Question(
        question="Neural Network terinspirasi dari sistem apa?",
        answer="Otak manusia",
        options=[
                "Jaringan komputer",
                "Sistem operasi",
                "Otak manusia",
                "Mesin uap",
                "Sistem basis data"
        ]
        ),

        Question(
        question="Salah satu contoh penerapan Neural Network adalah?",
        answer="Pengenalan tulisan tangan",
        options=[
                "Pengolahan spreadsheet",
                "Pengenalan tulisan tangan",
                "Manajemen file",
                "Pengiriman email",
                "Pengeditan gambar"
        ]
        ),

        Question(
        question="Salah satu kelebihan AI adalah dapat bekerja tanpa lelah dan emosi, hal ini disebut?",
        answer="Kinerja yang konsisten",
        options=[
                "Pembelajaran adaptif",
                "Kinerja yang konsisten",
                "Pemahaman bahasa alami",
                "Deteksi pola",
                "Kecepatan internet"
        ]
        ),

        Question(
        question="Kemampuan AI untuk memahami dan menghasilkan bahasa manusia disebut?",
        answer="Pemahaman bahasa alami",
        options=[
                "Machine learning",
                "Deep learning",
                "Pemahaman bahasa alami",
                "Data mining",
                "Computer vision"
        ]
        ),

        Question(
        question="Kemampuan AI menemukan pola tersembunyi dalam data disebut?",
        answer="Deteksi pola dan tren",
        options=[
                "Pemrograman logika",
                "Pemrosesan paralel",
                "Deteksi pola dan tren",
                "Enkripsi data",
                "Manajemen memori"
        ]
        ),
        Question(
        question="Sistem komputer terdiri dari tiga komponen utama, yaitu?",
        answer="Hardware, software, dan brainware",
        options=[
                "CPU, RAM, dan harddisk",
                "Hardware, software, dan brainware",
                "Input, proses, dan output",
                "Data, informasi, dan pengguna",
                "Jaringan, server, dan client"
        ]
        ),

        Question(
        question="Perangkat keras komputer disebut juga dengan istilah?",
        answer="Hardware",
        options=[
                "Software",
                "Brainware",
                "Hardware",
                "Firmware",
                "Middleware"
        ]
        ),

        Question(
        question="Contoh perangkat input pada komputer adalah?",
        answer="Keyboard",
        options=[
                "Monitor",
                "Speaker",
                "Keyboard",
                "Printer",
                "Proyektor"
        ]
        ),

        Question(
        question="Perangkat komputer yang berfungsi menampilkan hasil proses disebut?",
        answer="Perangkat output",
        options=[
                "Perangkat input",
                "Perangkat proses",
                "Perangkat output",
                "Perangkat penyimpanan",
                "Perangkat jaringan"
        ]
        ),

        Question(
        question="CPU dalam komputer berfungsi sebagai?",
        answer="Pusat pengolahan data",
        options=[
                "Media penyimpanan data",
                "Alat input data",
                "Pusat pengolahan data",
                "Penghubung jaringan",
                "Penghasil tampilan"
        ]
        ),

        Question(
        question="Bagian CPU yang bertugas melakukan operasi aritmatika dan logika adalah?",
        answer="ALU",
        options=[
                "CU",
                "RAM",
                "ALU",
                "Cache",
                "Register"
        ]
        ),

        Question(
        question="CU dalam CPU berfungsi untuk?",
        answer="Mengatur jalannya instruksi",
        options=[
                "Melakukan perhitungan",
                "Menyimpan data sementara",
                "Mengatur jalannya instruksi",
                "Menampilkan output",
                "Menghubungkan jaringan"
        ]
        ),

        Question(
        question="Perangkat yang digunakan untuk menyimpan data sementara saat komputer menyala adalah?",
        answer="RAM",
        options=[
                "ROM",
                "Harddisk",
                "RAM",
                "Flashdisk",
                "CD-ROM"
        ]
        ),

        Question(
        question="Memori yang bersifat permanen dan tidak hilang saat listrik mati adalah?",
        answer="ROM",
        options=[
                "RAM",
                "Cache",
                "Register",
                "ROM",
                "Virtual memory"
        ]
        ),

        Question(
        question="Contoh perangkat penyimpanan sekunder adalah?",
        answer="Harddisk",
        options=[
                "RAM",
                "Register",
                "Cache",
                "Harddisk",
                "ALU"
        ]
        ),

        Question(
        question="Perangkat lunak komputer disebut juga dengan istilah?",
        answer="Software",
        options=[
                "Hardware",
                "Brainware",
                "Software",
                "Firmware",
                "Liveware"
        ]
        ),

        Question(
        question="Contoh sistem operasi adalah?",
        answer="Windows",
        options=[
                "Microsoft Word",
                "Google Chrome",
                "Windows",
                "Adobe Photoshop",
                "WinRAR"
        ]
        ),

        Question(
        question="Perangkat lunak yang digunakan untuk membantu pekerjaan pengguna disebut?",
        answer="Aplikasi",
        options=[
                "Sistem operasi",
                "Firmware",
                "Aplikasi",
                "Driver",
                "Utility"
        ]
        ),

        Question(
        question="Orang yang menggunakan dan mengoperasikan komputer disebut?",
        answer="Brainware",
        options=[
                "Hardware",
                "Software",
                "Brainware",
                "Operator sistem",
                "Teknisi jaringan"
        ]
        ),

        Question(
        question="Contoh brainware dalam sistem komputer adalah?",
        answer="Pengguna komputer",
        options=[
                "Keyboard",
                "CPU",
                "Sistem operasi",
                "Pengguna komputer",
                "Harddisk"
        ]
        ),
        Question(
        question="Perangkat komputer yang digunakan untuk memasukkan data ke dalam komputer disebut?",
        answer="Perangkat input",
        options=[
                "Perangkat output",
                "Perangkat proses",
                "Perangkat input",
                "Perangkat penyimpanan",
                "Perangkat jaringan"
        ]
        ),

        Question(
        question="Contoh perangkat input yang berfungsi untuk memasukkan teks adalah?",
        answer="Keyboard",
        options=[
                "Mouse",
                "Scanner",
                "Keyboard",
                "Monitor",
                "Printer"
        ]
        ),

        Question(
        question="Mouse termasuk perangkat input karena berfungsi untuk?",
        answer="Menggerakkan pointer dan memilih objek",
        options=[
                "Menampilkan gambar",
                "Mencetak dokumen",
                "Menyimpan data",
                "Menggerakkan pointer dan memilih objek",
                "Memproses data"
        ]
        ),

        Question(
        question="Perangkat input yang digunakan untuk memasukkan gambar dari dokumen fisik adalah?",
        answer="Scanner",
        options=[
                "Printer",
                "Monitor",
                "Scanner",
                "Speaker",
                "Webcam"
        ]
        ),

        Question(
        question="Webcam berfungsi sebagai perangkat input karena digunakan untuk?",
        answer="Mengambil gambar atau video",
        options=[
                "Menampilkan video",
                "Menyimpan video",
                "Mengambil gambar atau video",
                "Mengedit gambar",
                "Mencetak foto"
        ]
        ),

        Question(
        question="Perangkat komputer yang berfungsi menampilkan hasil proses dalam bentuk visual adalah?",
        answer="Monitor",
        options=[
                "Keyboard",
                "Printer",
                "Monitor",
                "Scanner",
                "Mouse"
        ]
        ),

        Question(
        question="Contoh perangkat output selain monitor adalah?",
        answer="Printer",
        options=[
                "Keyboard",
                "Mouse",
                "Scanner",
                "Printer",
                "Webcam"
        ]
        ),

        Question(
        question="Speaker termasuk perangkat output karena berfungsi untuk?",
        answer="Menghasilkan suara",
        options=[
                "Merekam suara",
                "Menghasilkan suara",
                "Menyimpan suara",
                "Mengedit suara",
                "Mengirim suara"
        ]
        ),

        Question(
        question="Perangkat output yang digunakan untuk mencetak hasil kerja ke media kertas adalah?",
        answer="Printer",
        options=[
                "Monitor",
                "Speaker",
                "Scanner",
                "Printer",
                "Proyektor"
        ]
        ),

        Question(
        question="Perangkat penyimpanan yang digunakan di dalam komputer disebut?",
        answer="Media penyimpanan internal",
        options=[
                "Media penyimpanan eksternal",
                "Media penyimpanan jaringan",
                "Media penyimpanan internal",
                "Perangkat input",
                "Perangkat output"
        ]
        ),

        Question(
        question="Contoh media penyimpanan internal adalah?",
        answer="Harddisk",
        options=[
                "Flashdisk",
                "CD",
                "DVD",
                "Harddisk",
                "Memory card"
        ]
        ),

        Question(
        question="Flashdisk termasuk jenis media penyimpanan?",
        answer="Eksternal",
        options=[
                "Internal",
                "Primer",
                "Virtual",
                "Eksternal",
                "Cache"
        ]
        ),

        Question(
        question="Media penyimpanan yang menggunakan piringan optik adalah?",
        answer="CD dan DVD",
        options=[
                "Harddisk dan SSD",
                "Flashdisk dan memory card",
                "RAM dan ROM",
                "CD dan DVD",
                "Cache dan register"
        ]
        ),

        Question(
        question="SSD memiliki keunggulan dibanding harddisk karena?",
        answer="Kecepatan akses lebih tinggi",
        options=[
                "Harga lebih murah",
                "Kapasitas lebih kecil",
                "Menggunakan piringan",
                "Kecepatan akses lebih tinggi",
                "Mudah rusak"
        ]
        ),

        Question(
        question="Media penyimpanan berfungsi untuk?",
        answer="Menyimpan data dan informasi",
        options=[
                "Memproses data",
                "Menampilkan data",
                "Menyimpan data dan informasi",
                "Mengirim data",
                "Menginput data"
        ]
        ),
        Question(
        question="Perangkat lunak komputer disebut juga dengan istilah?",
        answer="Software",
        options=[
                "Hardware",
                "Brainware",
                "Software",
                "Liveware",
                "Firmware"
        ]
        ),

        Question(
        question="Perangkat lunak yang berfungsi mengatur seluruh kerja komputer disebut?",
        answer="Sistem operasi",
        options=[
                "Aplikasi",
                "Utility",
                "Driver",
                "Sistem operasi",
                "Firmware"
        ]
        ),

        Question(
        question="Contoh sistem operasi pada komputer adalah?",
        answer="Windows",
        options=[
                "Microsoft Word",
                "Google Chrome",
                "Windows",
                "Adobe Photoshop",
                "CorelDRAW"
        ]
        ),

        Question(
        question="Selain Windows, contoh sistem operasi lainnya adalah?",
        answer="Linux",
        options=[
                "Microsoft Excel",
                "Linux",
                "Mozilla Firefox",
                "Adobe Illustrator",
                "WinRAR"
        ]
        ),

        Question(
        question="Sistem operasi berfungsi untuk?",
        answer="Mengatur penggunaan perangkat keras dan perangkat lunak",
        options=[
                "Mengolah data menjadi grafik",
                "Mengatur penggunaan perangkat keras dan perangkat lunak",
                "Mencetak dokumen",
                "Mengedit gambar",
                "Mengakses internet"
        ]
        ),

        Question(
        question="Perangkat lunak yang digunakan untuk membantu pekerjaan pengguna disebut?",
        answer="Aplikasi",
        options=[
                "Sistem operasi",
                "Driver",
                "Utility",
                "Aplikasi",
                "Firmware"
        ]
        ),

        Question(
        question="Contoh perangkat lunak aplikasi pengolah kata adalah?",
        answer="Microsoft Word",
        options=[
                "Microsoft Excel",
                "Microsoft Word",
                "Microsoft PowerPoint",
                "Adobe Photoshop",
                "Google Chrome"
        ]
        ),

        Question(
        question="Perangkat lunak yang digunakan untuk mengolah angka adalah?",
        answer="Microsoft Excel",
        options=[
                "Microsoft Word",
                "Microsoft Excel",
                "Adobe Photoshop",
                "Notepad",
                "Paint"
        ]
        ),

        Question(
        question="Adobe Photoshop termasuk perangkat lunak aplikasi yang digunakan untuk?",
        answer="Mengolah gambar",
        options=[
                "Mengolah angka",
                "Mengolah teks",
                "Mengolah suara",
                "Mengolah gambar",
                "Mengolah video"
        ]
        ),

        Question(
        question="Perangkat lunak yang berfungsi membantu pemeliharaan sistem komputer disebut?",
        answer="Utility",
        options=[
                "Aplikasi",
                "Sistem operasi",
                "Utility",
                "Driver",
                "Browser"
        ]
        ),

        Question(
        question="Contoh perangkat lunak utility adalah?",
        answer="Antivirus",
        options=[
                "Microsoft Word",
                "Google Chrome",
                "Antivirus",
                "Adobe Illustrator",
                "PowerPoint"
        ]
        ),

        Question(
        question="Perangkat lunak yang berfungsi menghubungkan sistem operasi dengan perangkat keras disebut?",
        answer="Driver",
        options=[
                "Utility",
                "Aplikasi",
                "Firmware",
                "Driver",
                "Browser"
        ]
        ),

        Question(
        question="Browser digunakan untuk?",
        answer="Mengakses dan menjelajah internet",
        options=[
                "Mengedit dokumen",
                "Mengolah data",
                "Mengakses dan menjelajah internet",
                "Menyimpan data",
                "Menginstal sistem operasi"
        ]
        ),

        Question(
        question="Contoh browser yang sering digunakan adalah?",
        answer="Google Chrome",
        options=[
                "Microsoft Word",
                "Google Chrome",
                "Windows",
                "Adobe Photoshop",
                "WinRAR"
        ]
        ),

        Question(
        question="Perangkat lunak tanpa lisensi resmi disebut?",
        answer="Software ilegal",
        options=[
                "Freeware",
                "Shareware",
                "Open source",
                "Software ilegal",
                "Public domain"
        ]
        ),
        Question(
        question="Jaringan komputer adalah?",
        answer="Sekumpulan komputer yang saling terhubung untuk berbagi data",
        options=[
                "Kumpulan perangkat keras komputer",
                "Sekumpulan komputer yang saling terhubung untuk berbagi data",
                "Program untuk mengolah data",
                "Sistem operasi komputer",
                "Media penyimpanan data"
        ]
        ),

        Question(
        question="Tujuan utama jaringan komputer adalah?",
        answer="Berbagi data dan sumber daya",
        options=[
                "Mempercepat kinerja CPU",
                "Menambah kapasitas RAM",
                "Berbagi data dan sumber daya",
                "Mengolah data",
                "Mencetak dokumen"
        ]
        ),

        Question(
        question="Jaringan komputer yang mencakup area kecil seperti rumah atau sekolah disebut?",
        answer="LAN",
        options=[
                "LAN",
                "MAN",
                "WAN",
                "Internet",
                "Intranet"
        ]
        ),

        Question(
        question="Jaringan komputer yang mencakup satu kota disebut?",
        answer="MAN",
        options=[
                "LAN",
                "MAN",
                "WAN",
                "PAN",
                "Internet"
        ]
        ),

        Question(
        question="Jaringan komputer dengan cakupan wilayah sangat luas disebut?",
        answer="WAN",
        options=[
                "LAN",
                "MAN",
                "WAN",
                "PAN",
                "Intranet"
        ]
        ),

        Question(
        question="Internet merupakan contoh dari jaringan?",
        answer="WAN",
        options=[
                "LAN",
                "MAN",
                "PAN",
                "WAN",
                "Intranet"
        ]
        ),

        Question(
        question="Perangkat jaringan yang berfungsi menghubungkan beberapa komputer dalam satu jaringan adalah?",
        answer="Switch",
        options=[
                "Modem",
                "Router",
                "Switch",
                "Server",
                "Repeater"
        ]
        ),

        Question(
        question="Router berfungsi untuk?",
        answer="Menghubungkan jaringan yang berbeda",
        options=[
                "Menghubungkan komputer ke printer",
                "Menghubungkan jaringan yang berbeda",
                "Menyimpan data",
                "Memperkuat sinyal",
                "Mengolah data"
        ]
        ),

        Question(
        question="Perangkat yang digunakan untuk menghubungkan komputer ke internet disebut?",
        answer="Modem",
        options=[
                "Switch",
                "Router",
                "Modem",
                "Hub",
                "Access point"
        ]
        ),

        Question(
        question="Access point digunakan untuk?",
        answer="Menghubungkan perangkat ke jaringan nirkabel",
        options=[
                "Menghubungkan jaringan kabel",
                "Menyimpan data",
                "Menghubungkan perangkat ke jaringan nirkabel",
                "Mengolah data",
                "Mengatur sistem operasi"
        ]
        ),

        Question(
        question="Kabel jaringan yang umum digunakan pada LAN adalah?",
        answer="UTP",
        options=[
                "USB",
                "UTP",
                "HDMI",
                "VGA",
                "Fiber disk"
        ]
        ),

        Question(
        question="Internet adalah?",
        answer="Jaringan komputer global",
        options=[
                "Jaringan lokal",
                "Jaringan tertutup",
                "Jaringan komputer global",
                "Perangkat lunak",
                "Sistem operasi"
        ]
        ),

        Question(
        question="Layanan internet yang digunakan untuk mengirim surat elektronik disebut?",
        answer="Email",
        options=[
                "Browser",
                "Website",
                "Email",
                "Chat",
                "FTP"
        ]
        ),

        Question(
        question="Website dapat diakses menggunakan?",
        answer="Browser",
        options=[
                "Sistem operasi",
                "Aplikasi pengolah kata",
                "Browser",
                "Utility",
                "Antivirus"
        ]
        ),

        Question(
        question="Contoh layanan internet untuk berkomunikasi secara langsung adalah?",
        answer="Chat",
        options=[
                "Email",
                "Website",
                "FTP",
                "Chat",
                "Cloud storage"
        ]
        ),
        Question(
        question="Keamanan komputer bertujuan untuk?",
        answer="Melindungi data dan sistem dari ancaman",
        options=[
                "Mempercepat kinerja komputer",
                "Melindungi data dan sistem dari ancaman",
                "Menambah kapasitas penyimpanan",
                "Menghubungkan jaringan",
                "Mengolah data lebih cepat"
        ]
        ),

        Question(
        question="Program yang dapat merusak sistem komputer disebut?",
        answer="Virus",
        options=[
                "Aplikasi",
                "Utility",
                "Driver",
                "Virus",
                "Browser"
        ]
        ),

        Question(
        question="Perangkat lunak yang digunakan untuk melindungi komputer dari virus adalah?",
        answer="Antivirus",
        options=[
                "Firewall",
                "Browser",
                "Antivirus",
                "Utility",
                "Driver"
        ]
        ),

        Question(
        question="Virus komputer dapat menyebar melalui?",
        answer="File yang terinfeksi",
        options=[
                "Monitor",
                "Keyboard",
                "File yang terinfeksi",
                "Printer",
                "Speaker"
        ]
        ),

        Question(
        question="Tindakan pencegahan agar komputer terhindar dari virus adalah?",
        answer="Menginstal dan memperbarui antivirus",
        options=[
                "Mematikan komputer",
                "Menghapus sistem operasi",
                "Menginstal dan memperbarui antivirus",
                "Mengganti monitor",
                "Menambah RAM"
        ]
        ),

        Question(
        question="Firewall berfungsi untuk?",
        answer="Melindungi jaringan dari akses tidak sah",
        options=[
                "Menghapus virus",
                "Menyimpan data",
                "Melindungi jaringan dari akses tidak sah",
                "Mengedit data",
                "Menampilkan informasi"
        ]
        ),

        Question(
        question="Data pribadi sebaiknya?",
        answer="Dijaga kerahasiaannya",
        options=[
                "Dibagikan ke semua orang",
                "Disimpan tanpa pengaman",
                "Dijaga kerahasiaannya",
                "Dipublikasikan di internet",
                "Dikirim ke sembarang pihak"
        ]
        ),

        Question(
        question="Contoh data pribadi adalah?",
        answer="Password akun",
        options=[
                "Nama aplikasi",
                "Judul website",
                "Password akun",
                "Nama file",
                "Jenis sistem operasi"
        ]
        ),

        Question(
        question="Etika dalam menggunakan internet disebut juga?",
        answer="Netiket",
        options=[
                "Protokol",
                "Browser",
                "Netiket",
                "Firewall",
                "Enkripsi"
        ]
        ),

        Question(
        question="Sikap yang benar saat menggunakan internet adalah?",
        answer="Menggunakan internet secara bertanggung jawab",
        options=[
                "Menyebarkan informasi palsu",
                "Mengakses konten ilegal",
                "Menggunakan internet secara bertanggung jawab",
                "Melanggar privasi orang lain",
                "Menyalahgunakan data"
        ]
        ),

        Question(
        question="Mengunduh software bajakan termasuk tindakan?",
        answer="Melanggar hukum",
        options=[
                "Etis",
                "Legal",
                "Melanggar hukum",
                "Aman",
                "Disarankan"
        ]
        ),

        Question(
        question="Hoaks di internet sebaiknya?",
        answer="Tidak disebarkan",
        options=[
                "Langsung dibagikan",
                "Dipercaya begitu saja",
                "Tidak disebarkan",
                "Disimpan",
                "Dihapus dari komputer"
        ]
        ),

        Question(
        question="Menggunakan kata sandi yang kuat bertujuan untuk?",
        answer="Meningkatkan keamanan akun",
        options=[
                "Memudahkan diingat orang lain",
                "Meningkatkan keamanan akun",
                "Memperlambat komputer",
                "Menghemat data",
                "Mempercepat internet"
        ]
        ),

        Question(
        question="Contoh kata sandi yang kuat adalah?",
        answer="Kombinasi huruf, angka, dan simbol",
        options=[
                "Tanggal lahir",
                "Nama sendiri",
                "123456",
                "Password",
                "Kombinasi huruf, angka, dan simbol"
        ]
        ),
]