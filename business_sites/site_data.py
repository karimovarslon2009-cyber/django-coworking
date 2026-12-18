"""Kovorking markazi: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'coworking',
 'title': 'Kovorking markazi',
 'category': 'Ish joyi, ofis va majlis xonalari',
 'color': '#2bb673',
 'hero': 'Ertaga qayerda ishlashingizni hozir tanlang',
 'description': 'Tez internet, sokin zona, kofe va printer. Soatbay stol, oylik shaxsiy ofis yoki jamoa uchun majlis xonasi.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Dushanba–shanba, 08:00–22:00',
 'fonts': 'family=Sora:wght@400;600;700',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Tariflar',
            'cta': 'Joy band qilish',
            'item': 'Band qilish',
            'contact': 'Joy band qilish',
            'contact_text': 'Joy turi, sana va necha kishi ekanini yozing. Administrator mavjudligini tasdiqlaydi.',
            'catalog_text': 'Barcha tariflarga internet, kofe, choy va printer kiradi.',
            'details': 'Band qilish',
            'submit': 'Band qilish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Kelib ko‘ring',
            'visit_text': 'Birinchi soat bepul. Qabulxonada ismingizni ayting kifoya.',
            'search': 'Tarif nomi...',
            'note': ''},
 'items': [('Soatbay stol', 'Umumiy zonada istalgan bo‘sh stol.', '20 000 so‘m / soat', 'Umumiy zona', '1 kishi'),
           ('Kunlik', '08:00 dan 22:00 gacha.', '90 000 so‘m / kun', 'Umumiy zona', '1 kishi'),
           ('Oylik doimiy stol', 'Sizga biriktirilgan stol va shkaf.', '1 500 000 so‘m / oy', 'Umumiy zona', '1 kishi'),
           ('Shaxsiy ofis', 'Eshigi qulflanadigan xona, 4 kishigacha.', '6 000 000 so‘m / oy', 'Ofislar', '4 kishigacha'),
           ('Majlis xonasi', 'Ekran, doska, 10 kishigacha.', '120 000 so‘m / soat', 'Majlis xonalari', '10 kishigacha')],
 'faq': [('Oldindan band qilish shartmi?', 'Umumiy zonada shart emas. Majlis xonasi va ofislar uchun oldindan band qiling.'),
         ('Kompaniyani shu manzilga ro‘yxatdan o‘tkazsa bo‘ladimi?', 'Ha, oylik ofis ijarasi bilan yuridik manzil beriladi.'),
         ('Mehmon olib kelsam bo‘ladimi?', 'Ha, mehmonlar qabulxonada ro‘yxatdan o‘tadi. Uchrashuv uchun majlis xonasi qulay.')]}
