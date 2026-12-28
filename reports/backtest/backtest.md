# Backtest Sonuçları — 28.12.2026

Dönem: 2023-07-28 → 2026-12-23 (walk-forward, geleceği görmeden) | Maç: 21.838

Model aylık yeniden eğitildi; Dixon-Coles haftalık, sadece o tarihten önceki maçlarla.

## Olasılık aralığına göre isabet (her maç × bahis türünde en olası seçenek)

| Model dedi | Tahmin sayısı | Ortalama tahmin | Gerçekleşen |
|---|---|---|---|
| <%50 | 11.823 | %42.5 | %41.8 |
| %50–60 | 42.641 | %54.5 | %54.3 |
| %60–70 | 22.244 | %65.1 | %65.1 |
| %70–80 | 36.322 | %74.5 | %74.2 |
| %80–90 | 15.387 | %83.5 | %83.3 |
| %90+ | 2.611 | %93.3 | %92.6 |

## Bahis türü bazında

| Bahis | Tahmin | Ortalama tahmin | Gerçekleşen | Brier (model) | Brier (yalnız oran) |
|---|---|---|---|---|---|
| Çifte Şans | 21.838 | %78.5 | %78.2 | 0.1983 | 0.1983 |
| Karşılıklı Gol | 21.838 | %55.3 | %55.3 | 0.2456 | 0.2457 |
| Maç Sonucu | 21.838 | %51.8 | %51.0 | 0.1983 | 0.1983 |
| 1.5 Gol | 21.838 | %75.7 | %76.1 | 0.1775 | 0.1775 |
| 2.5 Gol | 21.838 | %57.8 | %57.2 | 0.2415 | 0.2414 |
| 3.5 Gol | 21.838 | %70.5 | %70.3 | 0.2028 | 0.2027 |

## Bahis türü × olasılık aralığı

| Bahis | Aralık | n | Ort. tahmin | Gerçekleşen |
|---|---|---|---|---|
| Çifte Şans | %60–70 | 1116 | %69.1 | %70.9 |
| Çifte Şans | %70–80 | 12708 | %74.3 | %73.9 |
| Çifte Şans | %80–90 | 5957 | %84.0 | %83.3 |
| Çifte Şans | %90+ | 2057 | %93.5 | %93.9 |
| Karşılıklı Gol | %50–60 | 19093 | %54.2 | %54.2 |
| Karşılıklı Gol | %60–70 | 2673 | %63.3 | %63.0 |
| Karşılıklı Gol | %70–80 | 57 | %72.6 | %64.9 |
| Maç Sonucu | <%50 | 11823 | %42.5 | %41.8 |
| Maç Sonucu | %50–60 | 5010 | %55.1 | %54.1 |
| Maç Sonucu | %60–70 | 2764 | %63.9 | %62.9 |
| Maç Sonucu | %70–80 | 1391 | %74.5 | %73.9 |
| Maç Sonucu | %80–90 | 735 | %83.9 | %83.1 |
| Maç Sonucu | %90+ | 115 | %91.6 | %89.6 |
| 1.5 Gol | %50–60 | 396 | %57.8 | %62.1 |
| 1.5 Gol | %60–70 | 4295 | %66.9 | %68.0 |
| 1.5 Gol | %70–80 | 10496 | %74.9 | %74.9 |
| 1.5 Gol | %80–90 | 6254 | %83.1 | %83.8 |
| 1.5 Gol | %90+ | 397 | %92.2 | %88.7 |
| 2.5 Gol | %50–60 | 15390 | %54.5 | %54.2 |
| 2.5 Gol | %60–70 | 5356 | %64.0 | %63.0 |
| 2.5 Gol | %70–80 | 1038 | %72.9 | %71.6 |
| 2.5 Gol | %80–90 | 38 | %83.9 | %84.2 |
| 3.5 Gol | %50–60 | 2752 | %55.6 | %55.6 |
| 3.5 Gol | %60–70 | 6040 | %65.4 | %65.7 |
| 3.5 Gol | %70–80 | 10632 | %74.4 | %74.2 |
| 3.5 Gol | %80–90 | 2395 | %82.8 | %81.7 |

## Olasılık kalitesi (tüm seçenekler, düşük = iyi)

| Model | Brier | Log-loss |
|---|---|---|
| Ensemble (nihai) | 0.2089 | 0.6053 |
| Yalnız açılış oranı | 0.2089 | 0.6055 |
| Yalnız Dixon-Coles | 0.2137 | 0.6166 |
| Yalnız benzer oran | 0.2091 | 0.6060 |

## Teorik ROI (sabit 1 birim, açılış oranıyla)

KG, 1.5 ve 3.5 Gol için geçmiş oran verisi olmadığından ROI yalnızca MS, 2.5 Gol ve Çifte Şans (1X2 oranlarından türetilmiş yaklaşık oran) için hesaplandı.

| Grup | Bahis | n | ROI |
|---|---|---|---|
| tümü | toplam | 65.514 | −%4.7 |
| tümü | Çifte Şans | 21.838 | −%4.9 |
| tümü | Maç Sonucu | 21.838 | −%4.7 |
| tümü | 2.5 Gol | 21.838 | −%4.5 |
| pozitif_değer | toplam | 4.342 | −%1.8 |
| pozitif_değer | Çifte Şans | 117 | %5.5 |
| pozitif_değer | Maç Sonucu | 3.238 | −%1.9 |
| pozitif_değer | 2.5 Gol | 987 | −%2.2 |

![Kalibrasyon](kalibrasyon.png)

## Ensemble ağırlıkları (lojistik regresyon katsayıları, logit ölçeği)

| Seçenek | Dixon-Coles | Açılış oranı | Benzer oran | Sabit |
|---|---|---|---|---|
| MS 1 | -0.132 | 1.184 | -0.013 | -0.009 |
| MS X | -0.135 | 1.012 | 0.097 | 0.016 |
| MS 2 | -0.102 | 1.296 | -0.133 | 0.011 |
| KG Var | 0.069 | 0.439 | 0.369 | 0.051 |
| O15 Üst | -0.101 | 1.112 | 0.03 | -0.062 |
| O25 Üst | -0.095 | 1.196 | -0.083 | 0.008 |
| O35 Üst | 0.051 | 0.294 | 0.606 | -0.042 |
