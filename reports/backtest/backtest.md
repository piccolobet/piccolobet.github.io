# Backtest Sonuçları — 21.12.2026

Dönem: 2023-07-28 → 2026-12-16 (walk-forward, geleceği görmeden) | Maç: 21.661

Model aylık yeniden eğitildi; Dixon-Coles haftalık, sadece o tarihten önceki maçlarla.

## Olasılık aralığına göre isabet (her maç × bahis türünde en olası seçenek)

| Model dedi | Tahmin sayısı | Ortalama tahmin | Gerçekleşen |
|---|---|---|---|
| <%50 | 11.733 | %42.5 | %41.8 |
| %50–60 | 42.325 | %54.5 | %54.4 |
| %60–70 | 22.039 | %65.1 | %65.1 |
| %70–80 | 36.043 | %74.5 | %74.2 |
| %80–90 | 15.237 | %83.4 | %83.2 |
| %90+ | 2.589 | %93.3 | %92.6 |

## Bahis türü bazında

| Bahis | Tahmin | Ortalama tahmin | Gerçekleşen | Brier (model) | Brier (yalnız oran) |
|---|---|---|---|---|---|
| Çifte Şans | 21.661 | %78.5 | %78.2 | 0.1984 | 0.1984 |
| Karşılıklı Gol | 21.661 | %55.3 | %55.3 | 0.2456 | 0.2458 |
| Maç Sonucu | 21.661 | %51.8 | %51.0 | 0.1984 | 0.1984 |
| 1.5 Gol | 21.661 | %75.6 | %76.1 | 0.1777 | 0.1776 |
| 2.5 Gol | 21.661 | %57.8 | %57.2 | 0.2416 | 0.2415 |
| 3.5 Gol | 21.661 | %70.5 | %70.4 | 0.2026 | 0.2025 |

## Bahis türü × olasılık aralığı

| Bahis | Aralık | n | Ort. tahmin | Gerçekleşen |
|---|---|---|---|---|
| Çifte Şans | %60–70 | 1113 | %69.1 | %71.0 |
| Çifte Şans | %70–80 | 12596 | %74.3 | %73.9 |
| Çifte Şans | %80–90 | 5911 | %84.0 | %83.3 |
| Çifte Şans | %90+ | 2041 | %93.5 | %93.8 |
| Karşılıklı Gol | %50–60 | 18967 | %54.1 | %54.2 |
| Karşılıklı Gol | %60–70 | 2622 | %63.3 | %62.9 |
| Karşılıklı Gol | %70–80 | 57 | %72.6 | %64.9 |
| Maç Sonucu | <%50 | 11733 | %42.5 | %41.8 |
| Maç Sonucu | %50–60 | 4968 | %55.1 | %54.0 |
| Maç Sonucu | %60–70 | 2741 | %63.9 | %62.8 |
| Maç Sonucu | %70–80 | 1379 | %74.6 | %73.8 |
| Maç Sonucu | %80–90 | 727 | %83.8 | %83.2 |
| Maç Sonucu | %90+ | 113 | %91.6 | %89.4 |
| 1.5 Gol | %50–60 | 396 | %57.8 | %62.1 |
| 1.5 Gol | %60–70 | 4285 | %66.9 | %68.0 |
| 1.5 Gol | %70–80 | 10421 | %74.9 | %74.9 |
| 1.5 Gol | %80–90 | 6166 | %83.1 | %83.7 |
| 1.5 Gol | %90+ | 393 | %92.2 | %88.8 |
| 2.5 Gol | %50–60 | 15280 | %54.5 | %54.2 |
| 2.5 Gol | %60–70 | 5303 | %64.0 | %62.9 |
| 2.5 Gol | %70–80 | 1027 | %72.9 | %71.8 |
| 2.5 Gol | %80–90 | 35 | %83.7 | %85.7 |
| 3.5 Gol | %50–60 | 2714 | %55.6 | %55.7 |
| 3.5 Gol | %60–70 | 5975 | %65.4 | %65.8 |
| 3.5 Gol | %70–80 | 10563 | %74.4 | %74.2 |
| 3.5 Gol | %80–90 | 2390 | %82.8 | %81.8 |

## Olasılık kalitesi (tüm seçenekler, düşük = iyi)

| Model | Brier | Log-loss |
|---|---|---|
| Ensemble (nihai) | 0.2089 | 0.6054 |
| Yalnız açılış oranı | 0.2089 | 0.6056 |
| Yalnız Dixon-Coles | 0.2137 | 0.6166 |
| Yalnız benzer oran | 0.2092 | 0.6061 |

## Teorik ROI (sabit 1 birim, açılış oranıyla)

KG, 1.5 ve 3.5 Gol için geçmiş oran verisi olmadığından ROI yalnızca MS, 2.5 Gol ve Çifte Şans (1X2 oranlarından türetilmiş yaklaşık oran) için hesaplandı.

| Grup | Bahis | n | ROI |
|---|---|---|---|
| tümü | toplam | 64.983 | −%4.7 |
| tümü | Çifte Şans | 21.661 | −%4.9 |
| tümü | Maç Sonucu | 21.661 | −%4.7 |
| tümü | 2.5 Gol | 21.661 | −%4.5 |
| pozitif_değer | toplam | 4.328 | −%1.7 |
| pozitif_değer | Çifte Şans | 117 | %5.5 |
| pozitif_değer | Maç Sonucu | 3.230 | −%1.9 |
| pozitif_değer | 2.5 Gol | 981 | −%2.1 |

![Kalibrasyon](kalibrasyon.png)

## Ensemble ağırlıkları (lojistik regresyon katsayıları, logit ölçeği)

| Seçenek | Dixon-Coles | Açılış oranı | Benzer oran | Sabit |
|---|---|---|---|---|
| MS 1 | -0.131 | 1.178 | -0.01 | -0.007 |
| MS X | -0.124 | 1.007 | 0.091 | 0.016 |
| MS 2 | -0.104 | 1.296 | -0.134 | 0.008 |
| KG Var | 0.072 | 0.437 | 0.363 | 0.051 |
| O15 Üst | -0.099 | 1.119 | 0.022 | -0.063 |
| O25 Üst | -0.09 | 1.2 | -0.094 | 0.01 |
| O35 Üst | 0.054 | 0.283 | 0.61 | -0.046 |
