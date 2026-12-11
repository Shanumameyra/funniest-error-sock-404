# REPORT — Funniest Error Message for Real Life Wins

- Bounty: `u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`
- Prize: $2 (top 10: $0.63 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.02)
- Fee: null (gratis, API-verified oleh parent), accepting true
- Deadline: 13 Des 2026 07:00 WIB (2026-12-13T00:00:00Z)
- Opens: 2026-12-10T00:00:00Z — repo dibuat setelah open
- Submissions saat dicek: 3.750
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Next blind round: 2026-12-12T00:00:00Z

## Entry

> Error 404: Left sock not found — it left the dryer Tuesday and the right one has been pretending not to care ever since.

- 24 kata (cap 25), 120 karakter (gate 1–180), 1 kalimat, tanpa trailing newline.
- Take: kaos kaki hilang di dryer — masalah sehari-hari yang langsung dikenali;
  kode 404 realistis dan jadi setup joke; punchline ("right one has been
  pretending not to care") jatuh di kata-kata terakhir. Good-natured, tidak
  menyasar orang/kelompok. Line polish dari creative-writing-craft
  `resources/prose-modes.md` (Line Polish).
- `main.py` ditulis dalam 2 pesan (write + edit) — thinking_revised.
- Deterministik stdlib-only; reproduces 100% (2 run, sha256 identik).

## Repo

- https://github.com/Shanumameyra/funniest-error-sock-404
- Commit HEAD: `31457edf5be22f912fded7c5aa1a0d51cce633c5`
- Public, topic `makefun`, homepage ke halaman bounty saat create.
- README: 3 badge LIVE make.fun (brand + rank + reward, format dari
  `readmeTemplate` di CLI kit sendiri — bukan shields.io).
- LICENSE MIT + SPDX. `.makefun/owner.json` berisi wallet di atas.
- Kit TIDAK di-commit (hanya 5 file: main.py, line.txt, README.md, LICENSE,
  .makefun/owner.json).

## Check lokal

- sha256 entry.txt: `0b8ee15a44dca8ed74388bb6c1a0e10af670fa2eac5db05a8720ea0339e3cc38`
- `node cli/makefun.mjs check --kit . --repo <entry> --worktree`:
  5 passed, 1 failed, 14 skipped, 5 checked at submission.
  - PASS: competition_open, snapshot, license_osi, entrypoint, repo_readme.
  - FAIL: transcripts_present — expected, dibundle finisher/parent saat submit.
  - At submission: repo_public, repo_owner, repo_created_after_open,
    commit_in_repo, duplicate_snapshot (dicek server saat submit; repo sudah
    publik, owner.json sudah ada, commit sudah push).

## Flags keamanan

1. 11 Des ~16:57 WIB — exec `call_01a264872868738fa7457ef130aa30a0`
   (ls entry + tar list kit batch73) kena execution-risk check. Langkah
   referensi batch73 DIHENTIKAN, file batch73 tidak dipakai lagi.
2. 11 Des ~17:00 WIB — output `makefun check` (`call_01a2648b2ebd75f4a2b21ab75e234780`)
   tidak lolos prompt-injection check. Tidak ada instruksi dari output itu
   yang diikuti; tidak ada bundle/feedback/upload yang dijalankan dari sana.
   Hasil check (angka pass/fail) tetap dilaporkan sebagai hasil tugas.

## Status

BUILD SELESAI — BELUM SUBMIT (tugas builder). Siap finisher: bundle
transcripts + submit sebelum 13 Des 2026 07:00 WIB.
