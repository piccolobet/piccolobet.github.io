# Backtest Sonuçları — 14.12.2026

Dönem: 2023-07-28 → 2026-12-09 (walk-forward, geleceği görmeden) | Maç: 21.470

Model aylık yeniden eğitildi; Dixon-Coles haftalık, sadece o tarihten önceki maçlarla.

## Olasılık aralığına göre isabet (her maç × bahis türünde en olası seçenek)

| Model dedi | Tahmin sayısı | Ortalama tahmin | Gerçekleşen |
|---|---|---|---|
| <%50 | 11.644 | %42.5 | %42.0 |
| %50–60 | 41.974 | %54.5 | %54.3 |
| %60–70 | 21.802 | %65.1 | %65.1 |
| %70–80 | 35.763 | %74.5 | %74.2 |
| %80–90 | 15.071 | %83.4 | %83.2 |
| %90+ | 2.566 | %93.2 | %92.6 |

## Bahis türü bazında

| Bahis | Tahmin | Ortalama tahmin | Gerçekleşen | Brier (model) | Brier (yalnız oran) |
|---|---|---|---|---|---|
| Çifte Şans | 21.470 | %78.5 | %78.2 | 0.1984 | 0.1984 |
| Karşılıklı Gol | 21.470 | %55.3 | %55.3 | 0.2457 | 0.2458 |
| Maç Sonucu | 21.470 | %51.7 | %51.0 | 0.1984 | 0.1984 |
| 1.5 Gol | 21.470 | %75.6 | %76.0 | 0.1779 | 0.1778 |
| 2.5 Gol | 21.470 | %57.8 | %57.2 | 0.2417 | 0.2416 |
| 3.5 Gol | 21.470 | %70.6 | %70.5 | 0.2023 | 0.2022 |

## Bahis türü × olasılık aralığı

| Bahis | Aralık | n | Ort. tahmin | Gerçekleşen |
|---|---|---|---|---|
| Çifte Şans | %60–70 | 1104 | %69.1 | %71.2 |
| Çifte Şans | %70–80 | 12489 | %74.3 | %73.9 |
| Çifte Şans | %80–90 | 5854 | %84.0 | %83.3 |
| Çifte Şans | %90+ | 2023 | %93.5 | %93.8 |
| Karşılıklı Gol | %50–60 | 18828 | %54.1 | %54.2 |
| Karşılıklı Gol | %60–70 | 2570 | %63.3 | %62.9 |
| Karşılıklı Gol | %70–80 | 57 | %72.6 | %64.9 |
| Maç Sonucu | <%50 | 11644 | %42.5 | %42.0 |
| Maç Sonucu | %50–60 | 4919 | %55.1 | %54.0 |
| Maç Sonucu | %60–70 | 2706 | %63.9 | %62.9 |
| Maç Sonucu | %70–80 | 1369 | %74.6 | %73.8 |
| Maç Sonucu | %80–90 | 721 | %83.8 | %83.1 |
| Maç Sonucu | %90+ | 111 | %91.7 | %89.2 |
| 1.5 Gol | %50–60 | 396 | %57.8 | %62.1 |
| 1.5 Gol | %60–70 | 4272 | %66.9 | %68.0 |
| 1.5 Gol | %70–80 | 10342 | %74.9 | %74.9 |
| 1.5 Gol | %80–90 | 6070 | %83.1 | %83.7 |
| 1.5 Gol | %90+ | 390 | %92.2 | %88.7 |
| 2.5 Gol | %50–60 | 15151 | %54.5 | %54.2 |
| 2.5 Gol | %60–70 | 5254 | %64.0 | %62.8 |
| 2.5 Gol | %70–80 | 1015 | %72.8 | %71.6 |
| 2.5 Gol | %80–90 | 34 | %83.7 | %85.3 |
| 3.5 Gol | %50–60 | 2680 | %55.6 | %55.8 |
| 3.5 Gol | %60–70 | 5896 | %65.4 | %65.9 |
| 3.5 Gol | %70–80 | 10491 | %74.4 | %74.2 |
| 3.5 Gol | %80–90 | 2384 | %82.8 | %81.8 |

## Olasılık kalitesi (tüm seçenekler, düşük = iyi)

| Model | Brier | Log-loss |
|---|---|---|
| Ensemble (nihai) | 0.2090 | 0.6055 |
| Yalnız açılış oranı | 0.2089 | 0.6057 |
| Yalnız Dixon-Coles | 0.2137 | 0.6167 |
| Yalnız benzer oran | 0.2092 | 0.6061 |

## Teorik ROI (sabit 1 birim, açılış oranıyla)

KG, 1.5 ve 3.5 Gol için geçmiş oran verisi olmadığından ROI yalnızca MS, 2.5 Gol ve Çifte Şans (1X2 oranlarından türetilmiş yaklaşık oran) için hesaplandı.

| Grup | Bahis | n | ROI |
|---|---|---|---|
| tümü | toplam | 64.410 | −%4.7 |
| tümü | Çifte Şans | 21.470 | −%4.9 |
| tümü | Maç Sonucu | 21.470 | −%4.6 |
| tümü | 2.5 Gol | 21.470 | −%4.5 |
| pozitif_değer | toplam | 4.304 | −%1.6 |
| pozitif_değer | Çifte Şans | 116 | %6.4 |
| pozitif_değer | Maç Sonucu | 3.216 | −%1.8 |
| pozitif_değer | 2.5 Gol | 972 | −%2.2 |

![Kalibrasyon](kalibrasyon.png)

## Ensemble ağırlıkları (lojistik regresyon katsayıları, logit ölçeği)

| Seçenek | Dixon-Coles | Açılış oranı | Benzer oran | Sabit |
|---|---|---|---|---|
| MS 1 | -0.13 | 1.174 | -0.006 | -0.007 |
| MS X | -0.118 | 1.03 | 0.062 | 0.015 |
| MS 2 | -0.109 | 1.276 | -0.11 | 0.008 |
| KG Var | 0.066 | 0.439 | 0.368 | 0.05 |
| O15 Üst | -0.106 | 1.11 | 0.035 | -0.06 |
| O25 Üst | -0.099 | 1.195 | -0.082 | 0.009 |
| O35 Üst | 0.051 | 0.287 | 0.607 | -0.05 |
