# Xenova (페르세우스) — Xen 기반 임베디드 멀티 OS 관리 · 장애 대응 플랫폼

> Raspberry Pi 4 한 대에 Xen 하이퍼바이저를 올려 Linux와 Zephyr RTOS를 격리 실행하고,
> 자율주행 RC카로 "VM 하나가 죽어도 차는 계속 달린다"를 실증한 프로젝트
> SSAFY 15기 자율 프로젝트 · 6인 팀 · **팀장**

- **기간**: 2026.10 ~ 2026.11
- **저장소**: [gbw11/perseus](https://github.com/gbw11/perseus) (GitLab 원본의 브랜치 11개를 합쳐 커밋 이력째 옮김 · 커밋 2,200여 개)
- **담당**: 팀장 · MQTT 메시지 계약 설계 · RC카 시나리오 앱(자율주행·시뮬레이터) · 관리 웹 콘솔/차량 화면 · 백엔드 일부 · 통합/CI
- **스택**: Xen (ARM64), Yocto, Zephyr RTOS, Python, MQTT (Mosquitto), Spring Boot, React/TypeScript, Jenkins

![Xenova overview](https://raw.githubusercontent.com/gbw11/perseus/main/docs/images/readme/XENOVA_overview.png)

## 개요

```
Jetson 인지 ──MQTT──▶ Zephyr 주행 VM (A: Active / B: Standby) ──▶ dom0 Gateway(제어권 중재) ──▶ ESP32 구동
                                  ▲                                        │
                    Recovery Worker (장애 감지·재시작·재합류)        웹 관리 콘솔 · HDMI 차량 화면
```

| 구성 | 역할 |
|---|---|
| Xen + dom0 (Yocto Linux) | VM 생성·정지·자원 할당, 장애 감시와 자동 복구, 주행 명령 중재 |
| Zephyr A / B | 같은 주행 펌웨어를 Active/Standby로 실행 — 활성 VM이 죽으면 예비 VM이 제어권 승계 |
| Debian VM | 계기판·인포테인먼트 화면 |
| 웹 콘솔 | VM 제어, 자원 모니터링, 장애·복구 타임라인, 장애 주입 |

검증 시나리오: 활성 Zephyr VM 장애 → Standby 승계 / Jetson 인지 장애 → 수동 주행 전환 / 장애 VM 자동 복구 → Standby 재합류 등 7종

## 담당 역할

### 팀장 — 계약 먼저, 그다음 구현
- VM 간 통신을 **MQTT 메시지 계약 문서**(`docs/contracts/mqtt-contract-v1.md`)로 먼저 고정하고 v1.0 → v1.7까지 개정 관리
  - 공통 봉투(9필드)로 발행자 형식을 통일, 토픽 체계 `xenova/v1/...`, ACL 표
  - 주행 명령 50Hz · QoS 0 · latest-only, Gateway가 **명령 끊김 100ms**로 제어권 전환 판정, ESP32 와치독 300ms
  - heartbeat(5초, STALE 15초 / OFFLINE 30초)는 VM 재시작 판단에만 쓰도록 역할 분리
- 계약을 바꿀 때마다 영향받는 파트 리뷰를 받는 규칙, 통합 브랜치(`backend`·`frontend`·`platform`·`vehicle`)를 거쳐 develop으로 가는 머지 흐름을 정하고 Jira 백로그·스프린트 운영

### RC카 시나리오 앱 · 시뮬레이터 (`platform/apps/`)
- 자율 조향을 **pure pursuit**로 바꿔 급코너에서 안쪽으로 파고들던 문제 제거, 인지 대역 차선을 원호 모델로 맞춰 급코너 정확도 개선
- 실물 차 없이도 시연·시험이 되도록 **시뮬레이터** 구축 — 서킷 10종, 전방 카메라 프레임, 출발 신호·랩, 장애물 배치 검사(NO_GAP·TOO_DENSE·TOO_CLOSE)
- 주행 앱 Zephyr 전환과 Python ↔ C MQTT 정책 표 일치

### 관리 웹 콘솔 · 차량 화면 (`frontend/`)
- VM 제어·모니터링 화면, 시뮬레이터 탭(트랙 조작·장애물 끌어 놓기·수동 주행), 자율주행 자동 복귀 3·2·1 카운트다운과 취소
- **HDMI 차량 화면**: 계기판과 인포테인먼트를 합친 화면 + 자율↔수동 전환·안전 정지 전면 안내 — "운전자는 관리자 화면이 아니라 차량 화면을 본다"는 기준으로 설계
- 장애 주입(VM 강제 종료) 버튼, 오류 코드별 한글 안내, 여러 탭이 동시에 세션을 재발급해 계정 전체가 로그아웃되던 문제 수정

### 백엔드 · 플랫폼 일부 (`backend/`, `platform/services/`)
- 장애 주입용 VM 강제 종료 API(backend ↔ dom0-manager), 재개 카운트다운 운영자 취소(계약 v1.7)
- VM 목록 런타임 캐시와 전용 갱신 루프, VM 삭제 시 retained inventory 정리, 보드에서 바꾼 VM 등록을 웹에 자동 반영

### 통합 · CI
- Jenkins에 vehicle 대상 MR 검사 Job과 develop·master 통합 검사의 vehicle 단계 추가

## 트러블슈팅

**문서와 실제 구현의 어긋남**
- 파트가 6개로 나뉘면서 계약 문서·API 문서와 실제 코드가 조금씩 어긋났고, 통합 시점에야 드러나는 오류가 많았습니다.
- 계약 절마다 구현과 대조해 heartbeat 끊김 기준, 오류 응답 형식, 조회 한도(5초), 이름 충돌 코드(VMNameConflict) 등을 한 번에 맞추고, dom0-manager OpenAPI는 계약 테스트로 묶었습니다.

**실보드 E2E · 악성 사용자 테스트**
- 시연 전 관리 콘솔 전 페이지 + 실보드 E2E 점검과, 연타·극단값·흐름 깨기 위주의 악성 사용자 테스트를 직접 설계해 돌렸습니다.
- VM 생성·삭제 반복 시 IP 풀 고갈, 생성 도중 삭제 시 고아 VM, 수동 주행 키 고착(한/영 전환), HDMI 출력 허가 전 "복귀" 안내 등 37개 항목을 찾아 담당자별 요청 문서로 나눠 전달하고, 내 몫은 직접 수정했습니다.

**MQTT 수신 스레드가 조용히 죽는 문제**
- 형식이 틀린 메시지 하나, 콜백 예외 하나로 수신 스레드·인지 발행 스레드가 끝나 버려 화면이 멈춘 것처럼 보였습니다.
- 봉투 검증 실패와 콜백 예외를 스레드 밖으로 새지 않게 막고, 재연결 뒤 retained 제어권을 다시 받도록 고쳤습니다. 주행·시뮬레이터 MQTT 동작에는 10초 대기 한도를 두었습니다.
