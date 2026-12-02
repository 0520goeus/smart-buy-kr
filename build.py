#!/usr/bin/env python3
"""Build 2026 Korean Smart Appliance Spec Judge & High-AOV Shopping Comparison Hub (smart-buy-kr)."""
from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path

BASE_URL = "https://0520goeus.github.io/smart-buy-kr"
STORE_URL = "https://0520goeus.github.io/excel-store/"
INDEXNOW_KEY = "b54d81e2c90a47f6831e9a4c62f0b835"
ADSENSE_CLIENT = "ca-pub-8749404731911210"
GSC_FILE = "google873809343766a3b6.html"
GSC_CONTENT = "google-site-verification: google873809343766a3b6.html"
TODAY = datetime.now().strftime("%Y-%m-%d")

DIST = Path(__file__).resolve().parent / "dist"

ECOSYSTEM_LINKS = [
    ("가전 호구방지 판독기", "https://0520goeus.github.io/smart-buy-kr/"),
    ("엑셀 4종 올인원 스토어", "https://0520goeus.github.io/excel-store/"),
    ("2026 연말정산 계산기", "https://0520goeus.github.io/yearend-tax-kr/"),
    ("부동산·대출·복비 계산기", "https://0520goeus.github.io/house-calc-kr/"),
    ("자동차세·유지비·취등록세", "https://0520goeus.github.io/car-calc-kr/"),
    ("실수령액·금융 계산기", "https://0520goeus.github.io/money-calc-kr/"),
    ("2026 지원금·근로장려금", "https://0520goeus.github.io/benefit-calc-kr/"),
    ("평수별 가전·직구관세", "https://0520goeus.github.io/life-fee-calc/"),
    ("전기세 얼마 계산기", "https://0520goeus.github.io/elec-calc/"),
    ("가성비 VS 비교(124종)", "https://0520goeus.github.io/vs-pick/"),
    ("해뎐 가격노트(588품목)", "https://0520goeus.github.io/price-note/"),
]

COUPANG_HTML = """<div style="margin:24px 0;padding:16px;background:#fffbeb;border:2px solid #f59e0b;border-radius:14px;text-align:center;">
<div style="font-weight:800;font-size:15px;color:#92400e;margin-bottom:6px;">🔥 오늘의 로켓배송 가전·생활필수템 실시간 특가 확인</div>
<div style="font-size:12px;color:#78350f;margin-bottom:10px;">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</div>
<script src="https://ads-partners.coupang.com/g.js"></script>
<script>new PartnersCoupang.G({"id":1049499,"template":"carousel","trackingCode":"AF9170267","width":"100%","height":"150","tsource":""});</script>
</div>"""

GUIDES = [
    ("carbon-mat-vs-heater", "무자계 탄소매트 vs 전기히터 한 달 전기세 실측 비교 (월 4,800원 vs 9.2만원)",
     "겨울 난방가전 소비전력(120W vs 2000W) 누진세 반영 월 요금 비교와 DC 어댑터·물세척 탄소매트 고르는 핵심 기준 3가지.",
     [("DC 무자계 탄소매트(120W)", "월 약 4,800원", "전자파 안전·물세척·숙면 온도유지"), ("일반 전기장판(AC 180W)", "월 약 7,500원", "저렴하지만 접힘·전자파 체크 필요"), ("전기히터·온풍기(2000W)", "월 +92,000원(누진)", "욕실 등 15분 단시간 보조용만 권장")]),
    ("humidifier-all-stainless", "초음파 vs 복합식 vs 올스텐 가열식 가습기 종결 비교 — 세균·세척·전기세",
     "신생아·비염 가정이 올스텐 가열식을 선택하는 이유와 초음파·복합식 통세척 구조 체크리스트.",
     [("초음파 가습기", "월 약 1,500원", "매일 완전자연건조 필수 · 미세척 시 세균 주의"), ("복합식 가습기", "월 약 7,000원", "넓은 거실 유리 · 완전 분리 통세척 확인"), ("올스텐 가열식", "월 약 1.8~2.5만원", "100℃ 살균 · 밥솥처럼 식세기 통세척 끝")]),
    ("robot-vacuum-checklist", "로봇청소기 150만원 호구 방지 스펙 3가지 — AI카메라·온수열풍·정식A/S",
     "전선 삼킴 막는 RGB 카메라 센서, 걸레 쉰내 잡는 60도 온수세척+열풍건조, 직구 대비 국내 A/S 필수 이유.",
     [("전면 RGB AI 카메라", "전선·양말 자동 회피", "단순 LDS 레이저 모델은 바닥 정리 필수"), ("60℃ 온수 + 열풍건조", "기름때 제거·쉰내 차단", "자연건조 모델은 여름철 악취 발생"), ("전국 정식 A/S 센터", "센서·펌프 수리 보장", "해외직구 무보증 모델 고장 시 수리 불가 위험")]),
    ("airfryer-stainless-vs-oven", "올스텐 에어프라이어 바스켓형 vs 오븐형 실측 비교 — 코팅 벗겨짐 완전 해방",
     "불소수지 코팅 수명 한계와 304 스테인리스 바스켓형(속도·식세기) vs 오븐형(대용량) 선택 기준.",
     [("일반 코팅 바스켓", "1~2년 내 코팅 마모", "스크래치 발생 시 바스켓 교체 비용 발생"), ("바스켓형 올스텐(6~8L)", "빠른 열순환·식세기 직행", "1~3인 가구 설거지 편의성 1위"), ("오븐형 올스텐(16L+)", "2~3단 대용량 동시조리", "상부 열선 보호망·분리형 도어 필수")]),
    ("food-disposer-comparison", "음식물처리기 미생물 발효형 vs 고온 건조분쇄형 — 연간 필터값·악취 실측",
     "환경부 인증 필수 확인부터 건조분쇄형 리필 활성탄 필터 비용, 미생물형 수시 투입 장점까지 비교.",
     [("건조분쇄형", "초기 30~50만원대", "연간 탈취필터 6~12만원 → 리필형 호환 필수!"), ("미생물 발효형", "필터 교체비 0원", "수시로 뚜껑 열고 바로 투입 · 3~4인 가구 최적"), ("무인증 싱크대 직배출", "불법·배관 역류 위험", "반드시 환경부 인증 제품만 구매")]),
    ("dehumidifier-real-liter", "제습기 20L 광고 속임수 구별법 — 정격 일일제습량 vs 최대제습량·인버터",
     "에너지효율 등급 라벨의 진짜 일일제습량 읽는 법과 물통 4L 이상·듀얼 인버터 1등급 필수 이유.",
     [("광고 최대제습량", "고온다습 실험실 수치", "실제 가정 환경과 최대 40% 차이 주의"), ("정격 일일제습량(효율표)", "국가공인 실측 기준", "20~30평 아파트는 정격 16~20L 권장"), ("인버터 1등급 + 4L 물통", "소음·전기세 40% 절감", "밤새 만수 정지 없이 연속 가동")]),
    ("frying-pan-stainless-vs-coating", "통3중 스텐 프라이팬 vs 티타늄 코팅팬 — 1년 소모품 vs 10년 평생팬 공식",
     "10만원 고가 코팅팬 대신 2만원대 티타늄 코팅팬(계란용) + 통3중 스텐팬(고기·볶음용) 투트랙이 돈 아끼는 이유.",
     [("고가 코팅팬(8~12만원)", "수명 1~2년 동일", "코팅 마모 시 가성비 급락"), ("가성비 티타늄 코팅팬", "2~3만원 · 1.5년 교체", "계란·생선용 초간편 · 열충격만 주의"), ("통3중 스테인리스 팬", "수명 10년+ 반영구", "연마제 세척·물방울 예열로 평생 사용")]),
    ("power-strip-4000w-safety", "고용량 4000W 배선차단 멀티탭 필수 가전 TOP 5 — 에어프라이어·건조기·히터",
     "일반 2500W 멀티탭에 열가전을 동시 연결하면 녹아내리는 이유와 1.5mm² 전선·개별 과부하차단 기준.",
     [("일반 멀티탭(1.0mm²)", "권장 2,000W 이하", "공유기·모니터·충전기 등 저전력 전용"), ("고용량 멀티탭(1.5mm²)", "최대 4,000W · 배선차단", "에어프라이어·전자레인지·건조기 필수"), ("교체 권장 주기", "사용 시작 후 2년", "플러그 헐거움·변색 시 즉시 폐기")]),
    ("dishwasher-6-vs-12", "식기세척기 6인용(카운터탑) vs 12·14인용 빌트인 — 냄비·프라이팬 수납 현실 비교",
     "설거지 해방을 좌우하는 '인용' 숫자의 진실: 2인 가구도 12인용을 추천하는 이유와 자동문열림 필수 기능.",
     [("6인용 무설치/카운터탑", "전월세 타공 없이 설치", "식기 위주 수납 · 큰 냄비는 손설거지 필요"), ("12~14인용 프리스탠딩/빌트인", "냄비·프라이팬 동시 세척", "2인 이상 가구 실사용 만족도 압도적 1위"), ("자동 문열림 건조", "물비린내 완벽 제거", "고온 헹굼 + 자동 개방 모델 필수 선택")]),
    ("dryer-9kg-vs-20kg", "인버터 히트펌프 의류건조기 9kg vs 20kg — 이불 빨래·전기세 1회 200원 실측",
     "원룸 9kg 소형 건조기와 패밀리 18~20kg 대용량 건조기의 이불 털기 가능 여부 및 1회 건조 전기요금 비교.",
     [("9kg 히트펌프 건조기", "좁은 다용도실 설치 가능", "수건·일상복 최적 / 두꺼운 겨울 차렵이불 불가"), ("18~20kg 대용량 건조기", "킹사이즈 겨울이불 OK", "드럼 공간이 넓어 옷감 구김·수축 최소화"), ("인버터 히트펌프 방식", "1회 전기세 약 180~250원", "구형 열풍식 대비 옷감 손상·전기세 절반")]),
    ("cordless-vacuum-w-vs-pa", "무선청소기 흡입력 W(와트) vs Pa(파스칼) 함정 — 무게·먼지비움 스테이션 고르는 법",
     "모터 소비전력(W)을 흡입력(AW)으로 착각하면 안 되는 이유와 손목 안 아픈 2.5kg 이하 무게 기준.",
     [("소비전력(W) 표기 주의", "실제 흡입력은 AW / Pa", "모터 효율까지 반영된 에어와트(AW) 확인"), ("본체 무게 2.4~2.6kg 이하", "손목 부담 최소화", "무거우면 결국 안 쓰게 되는 대표 가전"), ("자동 먼지비움 스테이션", "미세먼지 역류 차단", "알레르기·반려동물 가정 필수 옵션")]),
    ("air-purifier-hepa-cost", "공기청정기 평수 1.5배 공식 & 연간 정품/호환 H13 헤파필터 유지비 비교",
     "방 크기보다 1.3~1.5배 큰 용량을 사야 조용하고 필터 수명이 길어지는 원리와 CADR 수치 읽는 법.",
     [("사용 면적 × 1.5배 용량", "저속·무소음 청정 유지", "딱 맞는 평수 구매 시 강풍 소음 자주 발생"), ("H13 등급 트루헤파", "초미세먼지 99.95% 제거", "탈취 활성탄 일체형 여부 확인"), ("연간 필터 교체비", "구매 전 가격 필수 조회", "배보다 배꼽이 큰 필터값 가전 대표 품목")]),
]

CSS = """
:root{--bg:#f8fafc;--card:#fff;--ink:#0f172a;--muted:#475569;--brand:#d97706;--dark:#0f172a;--teal:#0f766e;--line:#e2e8f0;}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;background:var(--bg);color:var(--ink);line-height:1.7}
header{background:linear-gradient(135deg,#0f172a,#1e293b);border-bottom:4px solid #f59e0b;color:#fff;padding:28px 18px}
.wrap{max-width:980px;margin:0 auto;padding:0 16px}
header h1{margin:0 0 8px;font-size:26px}
header p{margin:0;opacity:.9;font-size:15px}
main{padding:22px 0 44px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin-bottom:18px;box-shadow:0 2px 10px rgba(15,23,42,.04)}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
label{display:block;font-size:13px;font-weight:700;color:var(--muted);margin-bottom:8px}
select,input{width:100%;padding:10px 12px;border:1px solid #cbd5e1;border-radius:10px;font-size:15px;margin-top:4px}
button.btn{background:#f59e0b;color:#0f172a;border:none;border-radius:10px;padding:12px 16px;font-size:15px;font-weight:800;cursor:pointer;width:100%}
.res{background:#fffbeb;border-left:4px solid #f59e0b;padding:14px 16px;border-radius:10px;margin-top:14px;font-size:15px}
table{width:100%;border-collapse:collapse;margin:14px 0;font-size:14px}
th,td{padding:10px;border:1px solid var(--line);text-align:left}
th{background:#f1f5f9;font-weight:700}
.pill{display:inline-block;background:#fef3c7;color:#92400e;padding:2px 9px;border-radius:999px;font-size:12px;font-weight:700}
.linklist{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.linklist a{display:block;padding:12px 14px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:var(--ink);font-size:14px;font-weight:600;background:#fff}
.linklist a:hover{border-color:#f59e0b;background:#fffbeb}
.cta{background:linear-gradient(135deg,#0f172a,#0f766e);color:#fff;border-radius:14px;padding:18px 20px;margin:20px 0}
.cta a{display:inline-block;margin-top:10px;background:#facc15;color:#0f172a;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:800;font-size:14px}
footer{background:#0f172a;color:#cbd5e1;padding:28px 16px;font-size:13px}
.eco{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 16px}
.eco a{background:#1e293b;padding:5px 10px;border-radius:8px;font-size:12px;color:#e2e8f0;text-decoration:none}
"""


def _page(title: str, desc: str, path: str, body: str) -> str:
    canonical = f"{BASE_URL}/{path.lstrip('/')}" if path else f"{BASE_URL}/"
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": title, "url": canonical, "applicationCategory": "ShoppingApplication", "inLanguage": "ko", "description": desc}
    eco = "".join(f'<a href="{u}" target="_blank" rel="noopener">{html.escape(n)}</a>' for n, u in ECOSYSTEM_LINKS)
    return f"""<!doctype html><html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta name="google-site-verification" content="E0MKLI_9g0wTNR9pjNKmxb_QGiA51AIK93dV9qBKumg">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><div class="wrap">
<h1><a href="{BASE_URL}/" style="color:#fff;text-decoration:none">2026 가전 호구방지 스펙 판독기 & 실측 비교</a></h1>
<p>광고 속임수 숫자 차단! 내 평수·예산에 딱 맞는 가전 필수 스펙과 전기세·유지비 실측 사전 ({TODAY})</p>
</div></header>
<main class="wrap">{body}
{COUPANG_HTML}
<section class="cta">
  <div style="font-size:17px;font-weight:800">월급 가계부 + 연말정산 + 내집마련 + 셀러 정산 무매크로 자동 엑셀 4종 번들</div>
  <div style="font-size:13px;opacity:.92;margin-top:4px">가전·고정비 절약부터 순자산 트래킹까지 노란 칸만 넣으면 1초 완성됩니다.</div>
  <a href="{STORE_URL}" target="_blank" rel="noopener">실물 시트 미리보기 & 다운로드 →</a>
</section>
</main>
<footer><div class="wrap"><strong>해뎐 생활금융·쇼핑 실측 네트워크</strong><div class="eco">{eco}</div><div>실제 소비전력 및 국가공인 효율등급 기준 참고용 가이드 · Updated {TODAY}</div></div></footer>
</body></html>"""


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "g").mkdir(exist_ok=True)
    urls = [f"{BASE_URL}/"]
    links = []
    for slug, title, desc, rows in GUIDES:
        trs = "".join(f"<tr><td><strong>{html.escape(a)}</strong></td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in rows)
        body = f"""<section class="card"><span class="pill">호구 방지 실측 비교</span><h2>{html.escape(title)}</h2><p>{html.escape(desc)}</p>
<table><thead><tr><th>비교 대상 / 스펙</th><th>실측 유지비·핵심 기준</th><th>구매 전 필수 체크포인트</th></tr></thead><tbody>{trs}</tbody></table>
<p>👉 <a href="{BASE_URL}/"><strong>내 평수·가구원수 맞춤 가전 스펙 판독기로 돌아가기 →</strong></a></p></section>"""
        (DIST / "g" / f"{slug}.html").write_text(_page(title, desc, f"g/{slug}.html", body), encoding="utf-8")
        urls.append(f"{BASE_URL}/g/{slug}.html")
        links.append((title.split("—")[0].strip(), f"g/{slug}.html"))

    home_body = f"""
<section class="card">
  <span class="pill">3초 스펙 판독기</span>
  <h2>내 집 조건에 맞는 실패 없는 가전 스펙 찾기</h2>
  <div class="grid2">
    <label>구매 예정 가전
      <select id="apKind" onchange="judge()">
        <option value="robot">로봇청소기 (올인원)</option>
        <option value="humid">겨울 가습기</option>
        <option value="mat">난방가전 (탄소매트 vs 히터)</option>
        <option value="airfryer">에어프라이어</option>
        <option value="food">음식물처리기</option>
        <option value="dehum">제습기</option>
        <option value="dish">식기세척기</option>
        <option value="dryer">의류건조기</option>
      </select>
    </label>
    <label>주거 평수 / 가구원수
      <select id="apSize" onchange="judge()">
        <option value="s">원룸·오피스텔 (10평 이하 · 1인가구)</option>
        <option value="m" selected>아파트·투룸 (20~34평 · 2~3인가구)</option>
        <option value="l">대형 평수 (35평 이상 · 4인가구+)</option>
      </select>
    </label>
  </div>
  <button class="btn" onclick="judge()">호구 방지 필수 스펙 즉시 판독</button>
  <div class="res" id="jRes"></div>
</section>
<section class="card">
  <h2>품목별 호구 방지 실측 가이드 ({len(links)}종)</h2>
  <div class="linklist">{''.join(f'<a href="{u}">{html.escape(t)}</a>' for t, u in links)}</div>
</section>
""" + """
<script>
const RULES={
  robot:{s:"원룸은 직배수보다 물통형 올인원 + RGB 전선회피 센서 + 60℃ 온수열풍건조 필수!",m:"20~34평은 전면 AI 카메라 + 60℃ 온수세척·열풍건조 + 전국 정식 A/S 브랜드 필수!",l:"35평+는 직배수 키트 연결 가능 모델 + 모서리 확장 물걸레 + 대용량 배터리 필수!"},
  humid:{s:"원룸은 조용하고 위생적인 소형 올스텐 가열식(3L) 또는 매일 씻는 통세척 초음파 추천!",m:"아기·비염 가정은 무조건 100℃ 살균 '통세척 304/316 올스텐 가열식(4L+)' 압승!",l:"넓은 거실은 대용량 통세척 복합식(거실) + 올스텐 가열식(침실) 분리 배치 추천!"},
  mat:{s:"2000W 전기히터(월 9.2만원) 절대 비추! 120W DC 무자계 탄소매트(월 4,800원)가 18배 절약!",m:"퀸/킹 좌우 분리난방 DC 무자계 탄소매트 + 물세척 가능 워셔블 인증 모델 필수!",l:"거실 보조난방도 2000W 히터 대신 방별 DC 탄소매트로 누진세 3단계 진입 차단!"},
  airfryer:{s:"1~2인은 예열 없이 빠르고 식세기 통세척 되는 '바스켓형 올스텐(6~7L)' 최고!",m:"2~3인은 내부 천장 열선까지 스텐인 '바스켓형 올스텐(7~8L)'이 설거지 만족도 1위!",l:"4인+ 대용량 요리는 '오븐형 올스텐(16L+)' + 분리형 도어·열선 보호망 확인!"},
  food:{s:"원룸·1인가구는 자리 적게 차지하는 '건조분쇄형(리필형 활성탄 필터 호환 필수!)' 추천!",m:"요리 자주 하는 2~3인가구는 필터비 0원·수시 투입 가능한 '미생물 발효 소멸형' 만족도 1위!",l:"3~4인+ 가정은 대용량 미생물 발효형 추천 (무인증 싱크대 분쇄기는 역류·불법 주의!)"},
  dehum:{s:"광고 최대수치 속지 말고 효율등급표 '정격 일일제습량 10~13L + 인버터 1등급' 선택!",m:"20~34평은 '정격 일일제습량 16~20L + 듀얼 인버터 1등급 + 물통 4.5L 이상' 필수!",l:"35평+는 정격 20L+ 대용량 인버터 + 연속배수 호스 지원 모델 권장!"},
  dish:{s:"전세·원룸 무타공은 6인용 카운터탑(자동문열림 필수)!",m:"2인 가구라도 냄비·프라이팬까지 넣으려면 무조건 12~14인용 + 자동문열림 건조!",l:"4인+ 가정은 14인용 빌트인 + 고온 살균·열풍/자동문열림 건조 필수!"},
  dryer:{s:"좁은 공간은 9kg 인버터 히트펌프 (단, 두꺼운 겨울 이불은 코인세탁소 활용)!",m:"이불 털기·겨울 침구 건조하려면 무조건 18~20kg 인버터 히트펌프 (1회 전기세 약 200원)!",l:"20kg+ 대용량 인버터 히트펌프 세탁·건조 타워 일체형 강력 추천!"}
};
function judge(){
  const k=document.getElementById('apKind').value;
  const s=document.getElementById('apSize').value;
  document.getElementById('jRes').innerHTML=`<strong>판독 결과:</strong> ${RULES[k][s]}`;
}
judge();
</script>
"""
    (DIST / "index.html").write_text(_page("2026 가전 호구방지 스펙 판독기 & 쇼핑 실측 비교", "로봇청소기·가습기·탄소매트·에어프라이어·음식물처리기·제습기 구매 전 광고 속임수를 거르는 필수 스펙 판독기.", "", home_body), encoding="utf-8")
    (DIST / "ads.txt").write_text(f"google.com, {ADSENSE_CLIENT.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    (DIST / GSC_FILE).write_text(GSC_CONTENT, encoding="utf-8")
    (DIST / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls) + "\n</urlset>\n"
    (DIST / "sitemap.xml").write_text(sm, encoding="utf-8")
    print(f"Built smart-buy-kr: {len(urls)} pages -> {DIST}")


if __name__ == "__main__":
    main()
