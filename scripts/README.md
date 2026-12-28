# scripts/ — 재현 순서와 메모

**업데이트: 2026-12-28 11:20 KST** · 패키지: `publish/upf31-129-audit/`

모든 스크립트는 `publish/upf31-129-audit/` 에서 실행한다. 원시 AF3 출력은 패키지에
재배포하지 않으며(AlphaFold Server Output Terms of Use), 기본 경로는
`../../research/upf31-129`(로컬 작업 디렉터리)이다 — `--af3-root` 로 바꿀 수 있다.

| 순서 | 스크립트 | 입력 | 출력 |
| --- | --- | --- | --- |
| 0 | `00_phase1_headline.py` | `results/sequence_verification.json`, `results/homolog_conservation.json`, `results/novelty_audit.json`, `results/zenodo_cc36_list.json`, `results/af3_10model_table.json` (템플릿), raw AFDB mmCIF (`--raw-root`) | `results/phase1_headline.json` |
| 1 | `01_analyze_af3_10models.py` | `research/upf31-129/af3_operator_complex_40bp/` (129001), `…/af3_scrambled_complex_40bp/` (129002), `…/af3_operator_40bp_notemplate/` (129004, 있으면 자동 포함), `inputs/af3_upf31_129_*.json` | `results/af3_10model_table.{json,csv}`, `results/af3_summary.json`, `results/verified_numbers.json` |
| 2 | `02_make_fig1_benchmark.py` | `results/af3_10model_table.csv` | `figures/fig1_af3_10model_benchmark.{png,pdf}` |
| 3 | `03_make_fig2_phase1.py` | `results/phase1_headline.json` | `figures/fig2_phase1_sequence_geometry.{png,pdf}` |
| 4 | `04_make_fig3_interface.py` | `results/af3_10model_table.json` | `figures/fig3_dna_interface_contacts.{png,pdf}` |
| 5 | `05_make_fig4_base15.py` | `results/af3_10model_table.json` | `figures/fig4_base15_geometry.{png,pdf}` |
| 6 | `06_build_ko_pdf.py` | `figures/fig1–fig4 (*.png)`, 폰트 `reports/assets/fonts/Noto*KR*.ttf` | `MANUSCRIPT_KO.pdf` |

```bash
cd publish/upf31-129-audit
python3 scripts/00_phase1_headline.py
python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/upf31-129
python3 scripts/02_make_fig1_benchmark.py
python3 scripts/03_make_fig2_phase1.py
python3 scripts/04_make_fig3_interface.py
python3 scripts/05_make_fig4_base15.py
python3 scripts/06_build_ko_pdf.py
```

## 체인 귀속 (중요)

AF3 출력의 체인은 입력 JSON 순서를 가정하지 않고 **출력 mmCIF에서 직접 확인**한다.
`01_analyze_af3_10models.py` 는 모델마다 mmCIF `label_asym_id`에서 서열을 복원해
**A = Upf31 (224 aa, MET…AVE) · B = 40 nt plus-strand DNA · C = 40 nt complementary DNA**
를 assert 하고, full-data 토큰 수(224 / 40 / 40)와 원자 수(1797 / 827 / 815)도 확인한다.
`summary_confidences_*.json` 의 `chain_pair_iptm`·`chain_pair_pae_min` 행렬은 chain_ids
[A, B, C] 순서이므로 protein–DNA 인터페이스는 `[0][1]`(A–B), `[0][2]`(A–C)이고
`[1][2]` 는 DNA 이중가닥(B–C)이다.

## 파일 이름 메모

스크립트·결과 파일 이름은 초기 10모델 빌드 때의 `10models`/`10model` 어간을 유지했지만, 현재 표는 **3작업 15모델**(op 5 · opnt 5 · sc 5)이다.

## 템플릿-프리 작업 확장

`OPTIONAL_JOBS["opnt"]` = `af3_operator_40bp_notemplate/` (seed 129004, 첫 5모델).
폴더가 `--af3-root` 아래 있으면 `01_analyze_af3_10models.py` 가 자동으로 포함해
표·요약·검증 JSON 이 15모델(3작업)로 확장된다. 템플릿 폴더가 없으면
`templates: {present: false}` 로 기록한다. 추가 작업은 `OPTIONAL_JOBS` 에 같은 형식으로 넣으면 된다.

## 의존성

Python 3.12 · numpy · pandas · matplotlib · reportlab · PyMuPDF (`requirements.txt`).
