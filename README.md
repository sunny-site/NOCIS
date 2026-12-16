
<div align="center">

# N O C I S

### Nociceptive Computational Intelligence System

*Beyond biological perception.*

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Classification-A78BFA?style=for-the-badge)

**CIPA Araştırmalarına Yönelik Veritabanı ve Makine Öğrenmesi Tabanlı Duyusal Risk Analiz ve Simülasyon Sistemi**

Pelin Sunaz Surun  
Biruni Üniversitesi | Yazılım Mühendisliği  
Veritabanı Yönetim Sistemleri — 2026

</div>

---

## 01 | Proje Hakkında

NOCIS, doğuştan ağrı duyarsızlığı ve anhidroz (CIPA), duyusal iyon kanalları ve optogenetik araştırmalarından ilham alan hesaplamalı bir araştırma prototipidir.

Projenin temel amacı, eksik, gürültülü ve gecikmeli sensör ölçümleri karşısında makine öğrenmesi tabanlı uyarı sistemlerinin geleneksel eşik tabanlı yöntemlere kıyasla performansını incelemektir.

PostgreSQL ve makine öğrenmesi arasında iki yönlü veri akışı kurulmuştur. Deneysel veriler doğrudan veritabanından alınmakta, işlenmekte ve model çıktıları tekrar veritabanına kaydedilmektedir.

> NOCIS klinik teşhis veya tedavi sistemi değildir. Sentetik veriler ve basitleştirilmiş matematiksel modeller kullanan eğitim amaçlı bir mühendislik prototipidir.

## 02 | Araştırma Altyapısı

- CIPA ve koruyucu duyusal işlev kaybı
- TRPV1 esinli termal duyusal model
- Channelrhodopsin-2 esinli optogenetik model
- Sentetik sensör verileri
- Makine öğrenmesi tabanlı ikili sınıflandırma
- Varsayımsal dijital-optik uyaran simülasyonu

## 03 | Sistem İstatistikleri

| Bileşen | Miktar |
|---|---:|
| Deney senaryosu | 5 |
| Nöron profili | 3 |
| Sentetik deney | 300 |
| Sensör ölçümü | 36.000 |
| Nöronal tepki | 36.000 |
| Makine öğrenmesi algoritması | 3 |
| Kural tabanlı referans yöntem | 1 |
| Kayıtlı model tahmini | 28.800 |
| İlişkisel tablo | 7 |

## 04 | Sistem Mimarisi

![NOCIS System Architecture](05_diagrams/NOCIS_System_Architecture.png)

Sistem; Python tabanlı veri üretimi, PostgreSQL veritabanı, makine öğrenmesi motoru ve Streamlit araştırma arayüzünden oluşmaktadır.

Docker Compose aracılığıyla uygulama ve veritabanı ayrı container'larda çalıştırılabilmektedir.

## 05 | Veritabanı Tasarımı

![NOCIS ERD](05_diagrams/NOCIS_ERD.png)

### Veritabanı tabloları

| Tablo | Açıklama |
|---|---|
| research_sources | Bilimsel kaynaklar |
| neuron_profiles | Nöron profilleri ve model parametreleri |
| experiments | Deney yapılandırmaları |
| sensor_readings | Sentetik sensör ölçümleri |
| neural_responses | Simüle edilen nöronal tepkiler |
| model_runs | Model performansı ve eğitim bilgileri |
| risk_predictions | Sınıflandırma tahminleri |

İlişkisel veri modeli; primary key, foreign key, unique constraint, check constraint ve indekslerle desteklenmektedir.

JSONB veri tipi, esnek model parametrelerinin ve değerlendirme bilgilerinin saklanmasında kullanılmaktadır.

## 06 | Makine Öğrenmesi Sonuçları

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Random Forest | 96.96% | 93.67% | 95.50% | 94.57% |
| Logistic Regression | 96.92% | 94.31% | 94.59% | 94.45% |
| Gradient Boosting | 96.67% | 93.86% | 94.14% | 94.00% |
| Rule-Based System | 92.54% | 98.80% | 74.02% | 84.64% |

Random Forest algoritması, incelenen yöntemler arasında en yüksek F1 skoru ve Recall değerini elde etmiştir.

### Temel araştırma bulgusu

| Hata türü | Rule-Based | Random Forest |
|---|---:|---:|
| False Negative | 519 | 90 |
| False Positive | 18 | 129 |
| Toplam hata | 537 | 219 |

Sentetik test koşullarında kaçırılan uyarı sayısında %82,66 azalma gözlemlenmiştir. Ancak yanlış alarm sayısında artış meydana gelmiştir.

Sonuçlar tek bir grup tabanlı eğitim-test ayrımına dayanmaktadır ve klinik geçerlilik göstermez.

## 07 | Veritabanı Performansı

### İndeks performansı

| Ölçüm | Index Scan | Sequential Scan |
|---|---:|---:|
| Execution Time | 0.026 ms | 3.879 ms |
| Shared Buffer Hit | 6 | 441 |

### İlişkisel ve JSONB karşılaştırması

| Ölçüm | Relational | JSONB |
|---|---:|---:|
| Kayıt sayısı | 36.000 | 36.000 |
| Execution Time | 4.345 ms | 144.880 ms |
| Tablo boyutu | 3528 kB | Yaklaşık 12 MiB |

Performans değerleri yerel geliştirme ortamında gerçekleştirilen tekil ölçümlerdir. Önbellek koşulları ve geçici tablo kullanımı sonuçları etkileyebilir.

## 08 | Araştırma Arayüzü

![NOCIS Dashboard](07_media/14_nocis_overview.png)

NOCIS beş interaktif araştırma modülü içermektedir:

- **Overview:** Sistem istatistikleri ve temel araştırma bulguları.
- **Neural Laboratory:** İnteraktif iyon kanalı ve nöron simülasyonu.
- **Experiment Explorer:** Deney verileri, termal analiz ve dijital-optik simülasyon.
- **ML Analytics:** Model karşılaştırması, hata analizi ve confusion matrix.
- **Scientific Foundation:** Bilimsel altyapı, kaynaklar ve araştırma sınırlılıkları.

## 09 | Docker ile Kurulum

### Gereksinimler

- Docker Desktop veya Docker Engine
- Docker Compose

Projeyi GitHub üzerinden indirin veya klonlayın.

Terminal üzerinden proje klasörüne girin.

```bash
cd NOCIS
```

Örnek ortam yapılandırmasını kopyalayın.

```bash
cp .env.example .env
```

`.env` dosyasındaki DB_PASSWORD değerini kendi belirlediğiniz bir şifre ile değiştirin.

Sistemi başlatın.

```bash
docker compose up --build -d
```

Container durumunu kontrol edin.

```bash
docker compose ps
```

Tarayıcı üzerinden uygulamayı açın:

http://localhost:8502

### Docker servisleri

| Servis | Container | Yerel port |
|---|---|---:|
| PostgreSQL | nocis-db | 5433 |
| Streamlit | nocis-app | 8502 |

Veritabanı ilk kurulum sırasında SQL yedeği üzerinden otomatik olarak hazırlanır.

Veriler Docker Volume içerisinde kalıcı olarak saklanır.

Sistemi durdurmak için:

```bash
docker compose stop
```

Tekrar başlatmak için:

```bash
docker compose up -d
```

Docker Volume verilerinin silinmemesi için `docker compose down -v` komutunu kullanmayın.

## 10 | Lokal Kurulum

### Gereksinimler

- Python 3.14
- PostgreSQL 18
- pip

Sanal ortam oluşturun.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Gerekli kütüphaneleri yükleyin.

```bash
pip install -r requirements.txt
```

PostgreSQL üzerinde boş bir `nocis_db` veritabanı oluşturun.

`.env.example` dosyasını `.env` olarak kopyalayın ve yerel PostgreSQL bağlantı bilgilerinizi girin.

Hazır veritabanı yedeğini boş veritabanına aktarın.

```bash
psql -h localhost -p 5432 -U postgres \
-d nocis_db -v ON_ERROR_STOP=1 \
-f 03_database/nocis_backup.sql
```

Uygulamayı çalıştırın.

```bash
python -m streamlit run 04_source/app.py
```

Tarayıcı adresi:

http://localhost:8501

## 11 | Proje Dosya Yapısı

```text
NOCIS/
├── .streamlit/
│   └── config.toml
├── 01_research/
├── 02_data/
├── 03_database/
│   ├── schema.sql
│   └── nocis_backup.sql
├── 04_source/
│   ├── database.py
│   ├── seed_sources.py
│   ├── seed_profiles.py
│   ├── simulation.py
│   ├── generate_data.py
│   ├── run_experiments.py
│   ├── train_models.py
│   └── app.py
├── 05_diagrams/
├── 06_report/
├── 07_media/
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## 12 | Bilimsel Sınırlılıklar

- Veriler tamamen sentetik deneylerden üretilmiştir.
- Nöron modelleri basitleştirilmiş matematiksel benzetimlerdir.
- Termal eşikler klinik güvenlik sınırları değildir.
- Optogenetik aktivasyon varsayımsal bir simülasyondur.
- Gerçek hasta verileri kullanılmamıştır.
- Model sonuçları klinik çalışmalarla doğrulanmamıştır.

## 13 | Bilimsel Kaynaklar

- [GeneReviews — NTRK1 Congenital Insensitivity to Pain with Anhidrosis](https://www.ncbi.nlm.nih.gov/books/NBK1769/)
- [Nobel Prize in Physiology or Medicine 2021 — Advanced Information](https://www.nobelprize.org/prizes/medicine/2021/advanced-information/)
- [Boyden et al. — Millisecond-timescale, genetically targeted optical control of neural activity](https://doi.org/10.1038/nn1525)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Docker Documentation](https://docs.docker.com/)

---

<div align="center">

### N O C I S

*Science × Engineering*

Designed & Developed by **Pelin Sunaz Surun**

Biruni University — Software Engineering

2026

</div>
