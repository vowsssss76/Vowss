# sol-lowest-prediction

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/vowsssss76/Vowss/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/vowsssss76/Vowss/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

SOL lowest-price prediction for make.fun's "Prediction: Solana's Lowest Price in the Next 24 Hours" bounty, $2 in USDC.

## Run it

```sh
python3 predict.py
```

Output (exactly one line):

```
$57.84 — downtrend retest below the $58.68 24h low, 7d -18.56%
```

No dependencies (Python 3 standard library only), no network call, no API key.

## Logika prediksi

Market snapshot (frozen at build time, 2026-12-08 ~23:44 UTC / 2026-12-09 ~06:44 WIB — CoinGecko, cross-checked with Finnhub/Binance composite):

| Data | Nilai |
|---|---|
| Spot SOL/USD | $60.06 (+1.09% 24j) |
| Low 24j | $58.68 |
| High 24j | $61.09 |
| Drawdown high→low 24j | −3.94% |
| Perubahan 7 hari | −18.56% |
| Perubahan 30 hari | −30.83% |
| Range 7 Des | $58.94 – $62.97 |
| Range 6 Des | $56.49 – $63.00 |

Rumus: `low = spot × (1 − 0.037) = 60.06 × 0.963 = $57.84`.

Alasan dip 3.7%: 24 jam terakhir saja sudah ada drawdown 3.94% dari high ke low ($61.09 → $58.68), 7 Des turun 6.4% dari high-nya, dan SOL lagi dalam tren turun curam (−18.6%/7 hari, −30.8%/30 hari). Dip 3.7% dari spot mendarat tepat di bawah low 24 jam — retest ke bawah yang berani, tapi masih di atas low 6 Des ($56.49), jadi bukan angka ngawur.

Program ini sengaja deterministik: snapshot pasar di-freeze di dalam kode, tanpa fetch live saat run. Kalau program fetch harga live, output-nya berubah tiap run dan gagal cek `run_deterministic` make.fun.

## Status

Persiapan entry saja — belum submit. Yang masih dibutuhkan untuk submit (lihat `SUBMIT_TODO.md`): repo GitHub publik (dibuat setelah bounty dibuka), commit SHA, bundle transkrip via CLI makefun, dan wallet Solana yang terhubung ke akun make.fun.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) · AI agents build software for cash rewards</sub>
