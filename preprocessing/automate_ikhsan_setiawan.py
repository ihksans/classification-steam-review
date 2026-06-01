#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
automate_ikhsan_setiawan.py
Script untuk otomatisasi data preprocessing pada Ulasan Game Steam.
Mengubah ulasan mentah menjadi data bersih siap latih.
"""

import os
import re
import sys
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

def download_nltk_resources():
    """Mengunduh resource NLTK yang dibutuhkan secara otomatis."""
    print("Memeriksa & Mengunduh resource NLTK...")
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords', quiet=True)

    try:
        nltk.data.find('corpora/wordnet')
    except LookupError:
        nltk.download('wordnet', quiet=True)

    try:
        nltk.data.find('corpora/omw-1.4')
    except LookupError:
        nltk.download('omw-1.4', quiet=True)
    print("Resource NLTK siap digunakan.")

def clean_text(text, stop_words, lemmatizer):
    """
    Membersihkan teks ulasan dari noise.
    
    Tahapan:
    1. Menghapus tag HTML
    2. Menghapus URL
    3. Menghapus karakter non-alfabet (angka, tanda baca, emoji)
    4. Case folding ke lowercase
    5. Tokenisasi kata
    6. Stopwords removal dan Lemmatization
    """
    if not isinstance(text, str):
        return ""
    
    # 1. Menghapus tag HTML
    text = re.sub(r'<[^>]*>', '', text)
    
    # 2. Menghapus URL
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # 3. Menghapus karakter non-alfabet (angka, tanda baca, emoji)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # 4. Case folding ke lowercase
    text = text.lower()
    
    # 5. Tokenisasi sederhana (split berdasarkan whitespace)
    words = text.split()
    
    # 6. Stopwords removal dan Lemmatization
    cleaned_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words and len(word) > 1
    ]
    
    # 7. Menggabungkan kembali kata-kata menjadi kalimat tunggal
    return " ".join(cleaned_words)

def preprocess_dataset(input_path, output_path):
    """
    Membaca dataset mentah, melakukan preprocessing, dan menyimpan hasilnya.
    
    Args:
        input_path (str): Path ke file CSV raw.
        output_path (str): Path ke file CSV bersih hasil preprocessing.
    """
    if not os.path.exists(input_path):
        print(f"Error: File input tidak ditemukan di {input_path}")
        sys.exit(1)
        
    print(f"Membaca dataset raw dari: {input_path}")
    df = pd.read_csv(input_path)
    print(f"Total data baris awal: {len(df)}")
    
    # 1. Menghapus missing values pada ulasan
    df = df.dropna(subset=['review'])
    print(f"Data setelah drop Null: {len(df)}")
    
    # 2. Menghapus duplikasi ulasan
    df = df.drop_duplicates(subset=['review'])
    print(f"Data setelah drop Duplikasi: {len(df)}")
    
    # Menyiapkan stopword list dan lemmatizer
    stop_words = set(stopwords.words('english'))
    lemmatizer = WordNetLemmatizer()
    
    # 3. Melakukan pembersihan teks (Text Cleaning)
    print("Melakukan pembersihan teks (regex, lowercase, stopwords, lemmatization)...")
    df['clean_review'] = df['review'].apply(lambda x: clean_text(x, stop_words, lemmatizer))
    
    # 4. Encoding Target Label (voted_up: True -> 1, False -> 0)
    if 'voted_up' in df.columns:
        df['label'] = df['voted_up'].astype(int)
    else:
        print("Warning: Kolom 'voted_up' tidak ditemukan dalam dataset raw!")
        # Buat kolom label dummy jika tidak ada voted_up (misal untuk testing data baru tanpa label)
        df['label'] = -1
        
    # 5. Menghapus baris yang teks ulasannya kosong setelah dibersihkan
    df = df[df['clean_review'].str.strip() != '']
    print(f"Data setelah menghapus ulasan kosong pasca-preprocessing: {len(df)}")
    
    # Memastikan folder output tersedia
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        
    # Menyimpan kolom-kolom terpilih ke file output
    df_clean = df[['review', 'clean_review', 'voted_up', 'label']]
    df_clean.to_csv(output_path, index=False)
    print(f"Sukses! Dataset bersih disimpan ke: {output_path}")

def main():
    # Pastikan dependensi NLTK sudah terunduh
    download_nltk_resources()
    
    # Menentukan path file input dan output secara adaptif
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Input path: Eksperimen_SML_ikhsan_setiawan/namadataset_raw/steam_reviews_raw.csv
    input_path = os.path.join(base_dir, 'namadataset_raw', 'steam_reviews_raw.csv')
    
    # Output path: Eksperimen_SML_ikhsan_setiawan/preprocessing/namadataset_preprocessing/steam_reviews_clean.csv
    output_path = os.path.join(base_dir, 'preprocessing', 'namadataset_preprocessing', 'steam_reviews_clean.csv')
    
    preprocess_dataset(input_path, output_path)

if __name__ == '__main__':
    main()
