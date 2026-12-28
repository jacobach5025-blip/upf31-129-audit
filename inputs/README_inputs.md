# #129 Upf31 입력 파일 (검증된 서열 · AF3 JSON)

> 업데이트: 2026-12-28 11:20 KST
> 이 폴더의 서열과 AF3 JSON은 모두 공개 데이터(NCBI GenBank `CP014846.1` · `NZ_OR146256.1`, NCBI protein `AMR82478.1`, AlphaFold DB `AF-A0A142JWL6-F1`)에서 직접 검증해 만든 것입니다.
> **진행 상태:** Phase 1(2026-12-27) 작성 당시에는 미제출이었고, 이후 복합체 **3작업 × 5모델 = 15모델**이 완료되었습니다 — `op` operator 40 bp + 템플릿 ON(seed 129001), `sc` scrambled 40 bp + 템플릿 ON(seed 129002), `opnt` operator 40 bp + 템플릿 OFF(seed 129004). 단량체 템플릿-프리(`seed 129003`)는 준비만 하고 **미제출**.

## 1. 파일 목록

| 파일 | 내용 |
| --- | --- |
| `UPF31_129_sequences_verified.fasta` | 검증 서열 5종 — Upf31 224 aa · operator 40 bp(+) · operator 40 bp(−) · scrambled 40 bp(+) · scrambled 40 bp(−) |
| `UPF31_129_sequence_metadata.json` | 길이·SHA-256·좌표·base 15 위치·설계 메모·검증 체크(전부 true) |
| `af3_upf31_129_operator_complex_40bp.json` | AF3 ① `UPF31_129_operator_complex_40bp` — Upf31(224 aa) + operator 40 bp dsDNA, `useStructureTemplate: true`, seed `129001` (제출·완료, 5모델) |
| `af3_upf31_129_scrambled_complex_40bp.json` | AF3 ② `UPF31_129_scrambled_complex_40bp` — Upf31 + scrambled 40 bp dsDNA 대조, `useStructureTemplate: true`, seed `129002` (제출·완료, 5모델) |
| `af3_upf31_129_operator_complex_40bp_notemplate.json` | AF3 ③ `UPF31_129_operator_40bp_notemplate` — operator 40 bp dsDNA, **`useStructureTemplate: false`** 템플릿-프리 대조, seed `129004` (제출·완료, 5모델; `templates/` 없음) |
| `af3_upf31_129_monomer_notemplate.json` | AF3 ④ `UPF31_129_monomer_notemplate` — Upf31 단량체, **`useStructureTemplate: false`**, seed `129003` (**미제출**) |

AF3 JSON은 AlphaFold Server(alphafoldserver.com) 업로드 형식(`dialect: "alphafoldserver"`, `version: 3`)입니다. 각 파일은 작업 1건짜리 리스트입니다. DNA는 단일가닥 타입 `dnaSequence` 2개(비주형 + 역상보 주형)로 넣었습니다. 이름은 영숫자·밑줄만 사용(마침표 없음).

## 2. 서열 출처 (모두 실측 검증)

| 항목 | 값 | 출처 |
| --- | --- | --- |
| Upf31 | **AMR82478.1 / A2G96_31905**, 224 aa, product "DNA methylase" | `CP014846.1` (Cupriavidus nantongensis strain X1 plasmid, 60,711 bp) `complement(17491..18165)`. 번역이 GenPept `AMR82478.1`과 100% 동일. UniProt `A0A142JWL6` (= `A0A4D4JHJ0`, 동일 서열), RefSeq `WP_062804243.1`. |
| operator (제시된 결합 자리) | 18 bp **`ATCGTCAGAAATGGCGAT`** = `ATCG-N10-CGAT` | `CP014846.1` **18201..18218**(+ strand 좌표). upf31 CDS 시작코돈(18163–18165, − strand)에서 **근단 36 bp 상류**(18165→18201, operator 원단 53 bp)의 프로모터 근접 operator. 플라스미드 전체 `ATCG.{10}CGAT` 16개. |
| 40 bp DNA 창 | `CP014846.1` **18190..18229** | 5′ 쪽 11 bp + operator 18 bp(창 내 12–29) + 5 bp 간격 + **base 15**(창 내 35) + 3′ 쪽 5 bp |
| plus 가닥 5′→3′ | `ACTTGGCCAGCATCGTCAGAAATGGCGATGCTGTCAAGGA` | 직접 절취 (40 bp, GC 52.5%) |
| minus 가닥 5′→3′ | `TCCTTGACAGCATCGCCATTTCTGACGATGCTGGCCAAGT` | plus의 역상보 |
| base 15 (plus orient.) | 창 내 **35번째** = **C** (`CP014846` 18224) | operator 중심(20.5, 게놈 18209.5)에서 14.5 bp = 15번째 염기 |
| base 15 (minus orient.) | 창 내 **35번째**(minus 5′→3′) = **C** (`CP014846` 18195, plus 가닥은 G) | operator 중심에서 반대 방향 14.5 bp = 15번째 염기 |
| scrambled 40 bp (+) | `GTACGGGGAGCAGAATCTGAAGGACTATTCCGCTTCCGAA` | 같은 염기 조성(11A/9C/12G/8T, GC 52.5%) 셔플, seed=1. operator `ATCG.{10}CGAT` 없음, 원서열과 공유 substring ≥7 nt 없음, 16/40 일치 |
| scrambled 40 bp (−) | `TTCGGAAGCGGAATAGTCCTTCAGATTCTGCTCCCCGTAC` | 위의 역상보 |

검증 체크(`UPF31_129_sequence_metadata.json`, 전부 true): Upf31 224 aa, 창 안 operator, base 15 양 방향 C, minus = plus 역상보, scrambled 조성 일치.

## 3. 설계 근거 · 주의점

- **operator 선택**: `CP014846`의 16개 `ATCG-N10-CGAT` 중 upf31 시작코돈 바로 위(근단 36 bp 상류)의 **18201**을 골랐다. 이 자리는 원문 1(Elg et al. 2025)이 "upf31가 스스로의 전사를 억제하며 결합하는 가장 뚜렷한 operator-like 서열"이라 한 프로모터 부위이고, 같은 operator 서열 `ATCGTCAGAAATGGCGAT`은 pBP136(`NZ_OR146256.1`)의 operator array(17467)에도 **동일하게** 존재한다. 바로 뒤 18245가 두 번째 operator(array 간격 44 bp).
- **40 bp 창**: operator 중심(18209.5)을 사이에 두고 양쪽 20 bp를 조금 넘게 잡아, operator(18 bp)와 **양쪽 방향의 base-15 후보 C**를 모두 포함한다. 이 operator는 palindromic이 아니므로(`ATCGTCAGAAATGGCGAT`의 역상보는 `ATCGCCATTTCTGACGAT`), "base 15"는 왼쪽 끝(18201)에서 3′ 쪽으로 6 bp 떨어진 **18224(C, plus)** 와 오른쪽 끝(18218)에서 반대 방향 6 bp 떨어진 **18195(C, minus)** 두 자리가 가능하다. 두 자리 모두 창의 35번째(각 가닥 5′→3′ 기준)에 들어 있다.
- **base 15까지 거리**: operator 중심 → base 15 = 14.5 bp ≈ 34.3°/bp로 **1.38바퀴**, B-DNA 축 방향으로 **≈49 Å**.
- **scrambled 대조**: 조성만 맞춘 같은 길이 dsDNA. operator 모티프가 없고, 원 operator 창과 7 nt 이상 공유하는 부분서열이 없다.
- **`useStructureTemplate`**: ① `op` (129001)과 ② `sc` (129002)는 `true`, ③ `opnt` (129004)는 **`false`** (템플릿 순환 우려를 우회하는 템플릿-프리 대조; `templates/` 디렉터리 없음), ④ 단량체 (129003)만 `false` 로 준비·미제출.
- **provenance**: `CP014846.1` = BioProject PRJNA315593 (C. nantongensis X1, chlorpyrifos 분해 균주, 2016); `NZ_OR146256.1` = pBP136 (Bordetella pertussis, Kamachi et al. 2006, 42,389 bp; upf31 = WP_011666394.1, AMR82478.1과 89.7% 동일, 185–186 = F/R).

## 4. 재현

```bash
cd publish/upf31-129-audit
python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/upf31-129
```
