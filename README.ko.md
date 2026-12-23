# CDX Atlas (`cdx-atlas` v2.0.0)

**한국어** | [English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**외부 전송 0 Byte, 내 PC 안에서 AI 코딩 세션 쿼터를 약 60% 절감합니다.**  
명령어 한 줄로 **Claude Code · Cursor · VS Code (Copilot) · OpenAI Codex CLI · Google Antigravity** 5대 개발 환경을 자동 연결하고, **1턴 Repo GPS 프로젝트 지도**, **1턴 `@impact` 순수 원문 편집 팩**, **9종 다국어·JSON 정밀 발췌**, **ERROR 없는 지연·메모리 급증(`>= 2.5σ`) 자동 포착**, **자동 정돈 5대 IDE 기억 이어달리기**를 제공합니다.

```bash
# macOS / Linux (PEP-668 안전 · 권장):
uv tool install cdx-atlas && cdx-atlas --install

# Windows / 가상환경 (pip):
pip install cdx-atlas && cdx-atlas --install
```

- **100% 로컬 실행 (외부 전송 0 Byte):** 사전 컴파일된 네이티브 휠(`.so` / `.pyd`, Python `3.10`~`3.13`)로 동작하며 외부 LLM API 키나 계정 토큰을 일절 요구하지 않습니다.
- **가입 없이 7일 전 기능 무료 체험 선오픈 (`$0`):** 설치 즉시 7일 체험이 자동 시작되며, 8일차부터는 에러 없는 **Safe Pass-Through** 모드로 무중단 전환됩니다.
- **공식 제품 페이지:** https://cdxengine.com/atlas.html  
- **개발자 문서 및 CLI 가이드:** https://cdxengine.com/atlas_docs.html  
- **공지 & 전환 안내:** https://cdxengine.com/updates.html#atlas-v2-story  
- **PyPI 공식 패키지:** https://pypi.org/project/cdx-atlas/

---

## 기존 CDX Code Booster (1.x) → CDX Atlas v2.0.0 전환 안내

기존 **CDX Code Booster (1.x, 최종 `v1.5.2`)**는 신규 기능 업데이트가 종료되고 단계적 종료(Sunset) 예정이며, 모든 차세대 기능은 독립 후속 패키지 **`cdx-atlas` (v2.0+)**로 통합되었습니다.

- **IDE 설정 자동 교체:** `cdx-atlas --install` 실행 시 Cursor·VS Code의 기존 `cdx-code-booster` MCP 설정이 자동으로 정리되고 `cdx-atlas`로 교체됩니다.
- **기존 공유 기억 무손실 이전:** `cdx-code-booster --export-team-memory .cdx/team_memory.json`으로 내보낸 뒤 `cdx-atlas --import-team-memory .cdx/team_memory.json`으로 그대로 가져올 수 있습니다.

---

## 12컷 테크 웹툰으로 보는 CDX Atlas v2.0.0 신기능

### 1부 (1~4컷): 폴더째 Repo GPS 지도 · 동명 충돌 경고 · 1턴 `@impact`
![CDX Atlas v2.0 웹툰 1부](assets/cdx_atlas_v2_comic_part1_ko.jpg)

### 2부 (5~8컷): 9종 다국어·JSON 정밀 발췌 & ERROR 없는 지연 급증 포착
![CDX Atlas v2.0 웹툰 2부](assets/cdx_atlas_v2_comic_part2_ko.jpg)

### 3부 (9~12컷): 구버전 자동 병합·실패 격리 & 명령어 1줄 5대 IDE 연결
![CDX Atlas v2.0 웹툰 3부](assets/cdx_atlas_v2_comic_part3_ko.jpg)

---

## 3대 초경량 로컬 MCP 도구 (스키마 총 ~600 토큰)

| MCP 도구 | 주요 역할 | 자체 벤치마크 기준 |
| :--- | :--- | :--- |
| `cdx_smart_file_read` | **Repo GPS** 폴더 지도(PageRank 허브 + `[SHADOW HAZARD]` 동명 파일 충돌 경고), **1턴 `@impact:심볼`** 줄 번호 접두사 없는 순수 원문(정의·호출부·테스트) 묶음, AST·호출 그래프 및 **9종 다국어(`NFKC`/CJK)·대형 JSON** 발췌 | 단건 **약 70%~98%** 절감 · 탐색 턴 **-63.2%** |
| `cdx_slim_log` | 반복 CI·빌드 노이즈 제거, 내 프로젝트 에러 좌표 최상단 고정 및 `ERROR` 키워드 없는 운영 지연·메모리 급증(`>= 2.5σ`) 자동 보존 | 로그 **약 70%~99%** 절감 (1,000줄 `INFO` 급증 `22,569 -> 78` 토큰) |
| `cdx_agent_memory` | 5대 IDE 로컬 SQLite WAL 공유 기억 — 구버전 초안(`v1 -> v2`) 자동 병합 및 폐기 시도(`[reverted]`) `obsolete` 격리 후 핵심 Top-9 브리프(`~230` 토큰) 제공 | 메모 **약 91%** 압축 · 툴 전환 시 재설명 제거 |

---

## 실전 예제 모음

- [`examples/01_quickstart_install.sh`](examples/01_quickstart_install.sh) — OS별 1줄 설치, 개별 IDE 타겟 등록 및 커스텀 `--data-dir` 설정
- [`examples/02_verify_local_savings.py`](examples/02_verify_local_savings.py) — 내 저장소에서 Repo GPS, `@impact`, 토큰 절감률을 5초 만에 직접 측정하는 스크립트
- [`examples/03_memory_relay_workflow.md`](examples/03_memory_relay_workflow.md) — Claude Code ↔ Cursor ↔ VS Code ↔ Codex ↔ Antigravity 기억 이어달리기 프롬프트 모음

---

## 보안 및 라이선스
본 공개 저장소는 공식 `cdx-atlas` PyPI 패키지의 문서·웹툰·로컬 연동 예제를 제공합니다. 핵심 엔진은 PyPI(`https://pypi.org/project/cdx-atlas/`)를 통해 사전 컴파일된 네이티브 휠로 배포됩니다.

- 로컬 프라이버시 정책: [`SECURITY.md`](SECURITY.md)
- 라이선스 및 이용약관: [`LICENSE`](LICENSE) / [`EULA.md`](EULA.md)
- 문의: `support@cdxengine.com`
