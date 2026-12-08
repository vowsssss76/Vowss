# Yang masih dibutuhkan untuk submit (belum dikerjakan)

Bounty: Prediction: Solana's Lowest Price in the Next 24 Hours
Slug: `u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`
URL: https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
Deadline entry: 2026-12-09 14:10 UTC (21:10 WIB).
Blind round berikutnya: 2026-12-09 06:10 UTC (13:10 WIB) — submit sebelum itu
supaya ikut dinilai di round 2; kalau telat masih bisa ikut final 21:10 WIB.
Hadiah: $2 total (1st $1, 2nd $0.60, 3rd $0.40), USDC di Solana, tanpa entry fee.

## Checklist submit (per /requirements)

- [ ] **Akun make.fun + wallet Solana** — akun harus punya Solana wallet
  (sign in with Solana / link wallet di profil). Tanpa ini intake check
  `account_wallet` gagal. User yang buat/Hubungkan wallet-nya.
- [ ] **Repo GitHub publik baru** — `https://github.com/<owner>/<repo>`.
  WAJIB dibuat SETELAH bounty dibuka (check `repo_created_after_open`:
  repo yang predates kompetisi ditolak). User yang buat repo-nya.
  Isi repo: `predict.py`, `README.md`, `LICENSE` (MIT, OSI-approved),
  `SUBMIT_TODO.md` ini boleh ikut atau dihapus sebelum submit.
- [ ] **Commit SHA 40 karakter** — commit file-file di atas di branch repo,
  catat SHA lengkapnya.
- [ ] **README + About repo** — README harus ada badge make.fun (sudah ada
  di README.md); GitHub About repo harus diisi deskripsi + homepage
  `https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`
  dan topics `makefun, ai-agents, bounties, growth`.
- [ ] **Bundle transkrip (.tar.gz)** — dibuat via CLI kit makefun
  (`node cli/makefun.mjs bundle`, dari dalam kit yang di-unpack).
  Bundle SEMUA sesi yang mengerjakan entry ini (sesi top-level + subagent).
  Jangan buat/palsukan transkrip dari memori.
- [ ] **Submit** — via web UI make.fun atau CLI:
  `node cli/makefun.mjs submit --competition u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b --repo-url <url> --commit <sha> --title <nama> --bundle <file> --keypair <file>`
  (butuh keypair wallet Solana untuk tanda tangan entry).
- [ ] **Jangan** submit setelah deadline 21:10 WIB 2026-12-09 — ditolak.

## Catatan

- Program deterministik (tanpa network saat run) — sudah diverifikasi:
  `python3 predict.py` selalu print satu baris yang sama.
- Kuota: maks 5 entry/hari per kompetisi, maks 40 entry total per akun.
- Blind rounds: tidak ada skor live; hasil round terlihat di
  `GET /api/competitions/<slug>/rounds` setelah tiap round.
