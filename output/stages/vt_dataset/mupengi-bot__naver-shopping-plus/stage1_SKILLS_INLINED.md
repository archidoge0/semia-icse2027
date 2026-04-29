---
name: naver-shopping-plus
description: 한국형 쇼핑 검색 스킬. 네이버 쇼핑 API + 쿠팡/11번가 웹 스크래핑으로 배송비 포함 최저가를 자동 비교합니다.
---

# Naver Shopping Plus

네이버 쇼핑, 쿠팡, 11번가에서 상품을 검색하고 배송비 포함 최저가를 비교합니다.

## 기능

- **다중 플랫폼 검색**: 네이버 쇼핑 API + 쿠팡/11번가 웹 스크래핑
- **배송비 포함 가격**: 실제 구매 가격 자동 계산
- **최저가 자동 정렬**: 플랫폼별 최저가 상품 우선 표시
- **깔끔한 출력**: Discord/터미널 친화적 포맷

## 사용법

```bash
/Users/mupeng/.openclaw/workspace/skills/naver-shopping-plus/scripts/search.py "검색어"
```

### 옵션

- `--display <number>`: 플랫폼당 결과 수 (기본: 3, 최대: 10)
- `--platforms <naver,coupang,11st>`: 검색할 플랫폼 선택 (기본: 전체)
- `--sort <price|review>`: 정렬 기준 (price: 가격순, review: 리뷰순)
- `--max-price <number>`: 최대 가격 필터 (원 단위)

### 예시

```bash
# 기본 검색 (전체 플랫폼)
search.py "아이폰 16 프로"

# 네이버만 검색, 5개 결과
search.py "갤럭시 버즈" --platforms naver --display 5

# 최대 50만원, 가격순 정렬
search.py "노트북" --max-price 500000 --sort price
```

## 환경 변수

`.env` 파일에 다음 변수 필요:
- `NAVER_Client_ID`: 네이버 API 클라이언트 ID
- `NAVER_Client_Secret`: 네이버 API 시크릿 키

## 출력 형식

```
🛍️ [네이버 쇼핑] 갤럭시 버즈2 프로
   💰 159,000원 (배송비 무료) = 총 159,000원
   ⭐ 리뷰 1,234개 (4.5/5)
   🔗 https://shopping.naver.com/...

🛒 [쿠팡] 갤럭시 버즈2 프로
   💰 155,000원 (배송비 2,500원) = 총 157,500원 ⭐ 최저가!
   ⭐ 로켓배송
   🔗 https://coupang.com/...
```

## 의존성

```bash
pip install requests beautifulsoup4 lxml
```

## 주의사항

- 웹 스크래핑은 사이트 구조 변경 시 동작하지 않을 수 있습니다
- 과도한 요청 시 IP 차단될 수 있으니 적절히 사용하세요
- 쿠팡/11번가는 로그인 필요 없는 검색 결과만 수집합니다

## [Additional Markdown]

### README.md

# Naver Shopping Plus

한국형 쇼핑 검색 스킬 - 네이버 쇼핑 API + 쿠팡/11번가 웹 스크래핑 통합

## 특징

✅ **다중 플랫폼 검색**
- 네이버 쇼핑 API (공식)
- 쿠팡 웹 스크래핑
- 11번가 웹 스크래핑

✅ **배송비 포함 최저가 계산**
- 상품 가격 + 배송비 = 실제 구매 가격
- 플랫폼별 최저가 자동 표시

✅ **깔끔한 출력**
- Discord/터미널 친화적 포맷
- 가격 비교 한눈에 확인
- 로켓배송 등 배송 정보 표시

## 설치

### 1. 의존성 설치

```bash
pip install requests beautifulsoup4 lxml
```

### 2. 환경 변수 설정

`.env` 파일에 네이버 API 키 추가:

```env
NAVER_Client_ID=your_client_id
NAVER_Client_Secret=your_client_secret
```

네이버 API 키 발급: https://developers.naver.com/

### 3. 실행 권한 부여

```bash
chmod +x /Users/mupeng/.openclaw/workspace/skills/naver-shopping-plus/scripts/search.py
```

## 사용법

### 기본 검색

```bash
./scripts/search.py "검색어"
```

### 고급 옵션

```bash
# 플랫폼당 5개씩, 네이버만 검색
./scripts/search.py "갤럭시 버즈" --platforms naver --display 5

# 최대 50만원까지, 가격순 정렬
./scripts/search.py "노트북" --max-price 500000 --sort price

# JSON 출력 (API 용도)
./scripts/search.py "아이폰" --json
```

### 옵션 설명

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--display` | 플랫폼당 결과 수 (1-10) | 3 |
| `--platforms` | 검색 플랫폼 (naver,coupang,11st) | 전체 |
| `--sort` | 정렬 기준 (price, review) | price |
| `--max-price` | 최대 가격 필터 (원) | 없음 |
| `--json` | JSON 형식 출력 | 텍스트 |

## 출력 예시

```
🔍 검색 결과: 9개 상품

🛒 [쿠팡] 갤럭시 버즈2 프로 그래파이트
   💰 155,000원 (배송비 무료) = 총 155,000원 ⭐ 최저가!
   🚀 로켓배송
   🔗 https://www.coupang.com/...

🛍️ [네이버쇼핑] 삼성전자 갤럭시버즈2 프로
   💰 159,000원 (배송비 무료) = 총 159,000원
   🏪 G마켓
   🔗 https://shopping.naver.com/...

🏬 [11번가] 갤럭시 버즈2 프로 SM-R510
   💰 158,900원 (배송비 2,500원) = 총 161,400원
   🔗 https://www.11st.co.kr/...
```

## 기술 스택

- **Python 3.7+**
- **requests**: HTTP 클라이언트
- **BeautifulSoup4**: HTML 파싱
- **lxml**: XML/HTML 파서
- **urllib**: 네이버 API 호출

## 제한사항

⚠️ **웹 스크래핑 관련**
- 쿠팡/11번가는 사이트 구조 변경 시 동작하지 않을 수 있습니다
- 과도한 요청 시 IP 차단 가능성이 있습니다
- 로그인이 필요한 정보는 수집할 수 없습니다

⚠️ **배송비 정보**
- 네이버 API는 배송비 정보를 제공하지 않습니다
- 쿠팡/11번가 배송비는 일반 상품 기준으로 추정됩니다
- 실제 배송비는 상품 페이지에서 확인하세요

## 개발자 정보

- **스킬 이름**: naver-shopping-plus
- **버전**: 1.0.0
- **제작**: OpenClaw Agent
- **라이선스**: MIT

## 문제 해결

### "의존성 설치 필요" 에러

```bash
pip install requests beautifulsoup4 lxml
```

### "네이버 API 에러"

`.env` 파일에 올바른 API 키가 있는지 확인:
```bash
echo $NAVER_Client_ID
echo $NAVER_Client_Secret
```

### 웹 스크래핑 에러

사이트 구조가 변경되었을 가능성이 있습니다. 이슈 리포트 부탁드립니다.

## 업데이트 계획

- [ ] 네이버 스마트스토어 직접 스크래핑 (배송비 정보 수집)
- [ ] 쿠팡 API 연동 (공식 API 사용 시)
- [ ] 옥션/G마켓 추가
- [ ] 리뷰 수/평점 기반 정렬
- [ ] 가격 히스토리 추적

## 기여

버그 리포트나 기능 제안은 환영합니다!


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "naver-shopping-plus",
  "displayName": "Naver Shopping Plus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771256277130,
    "commit": "https://github.com/openclaw/skills/commit/41abc10fe2f1624504414fe26bda4a8138cbae70"
  },
  "history": []
}
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Naver Shopping Plus - 한국형 쇼핑 검색 스킬
네이버 쇼핑 API + 쿠팡/11번가 웹 스크래핑 통합
"""

import os
import sys
import json
import argparse
import re
import urllib.request
import urllib.parse
from typing import List, Dict, Optional

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("⚠️  의존성 설치 필요: pip install requests beautifulsoup4 lxml", file=sys.stderr)
    sys.exit(1)


class ProductSearcher:
    def __init__(self):
        self.naver_client_id = os.getenv('NAVER_Client_ID')
        self.naver_client_secret = os.getenv('NAVER_Client_Secret')
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }
    
    def search_naver(self, query: str, display: int = 3) -> List[Dict]:
        """네이버 쇼핑 API 검색"""
        if not self.naver_client_id or not self.naver_client_secret:
            return []
        
        enc_query = urllib.parse.quote(query)
        url = f"https://openapi.naver.com/v1/search/shop.json?query={enc_query}&display={display}&sort=asc"
        
        request = urllib.request.Request(url)
        request.add_header("X-Naver-Client-Id", self.naver_client_id.strip())
        request.add_header("X-Naver-Client-Secret", self.naver_client_secret.strip())
        
        try:
            response = urllib.request.urlopen(request)
            if response.getcode() == 200:
                data = json.loads(response.read().decode('utf-8'))
                return self._parse_naver_results(data.get('items', []))
        except Exception as e:
            print(f"⚠️  네이버 API 에러: {e}", file=sys.stderr)
        
        return []
    
    def _parse_naver_results(self, items: List[Dict]) -> List[Dict]:
        """네이버 API 결과 파싱"""
        results = []
        for item in items:
            # HTML 태그 제거
            title = re.sub(r'<[^>]+>', '', item.get('title', ''))
            price = int(item.get('lprice', 0))
            
            # 네이버는 배송비 정보가 API에 없으므로 0으로 가정
            shipping = 0
            
            results.append({
                'platform': '네이버쇼핑',
                'title': title,
                'price': price,
                'shipping': shipping,
                'total': price + shipping,
                'url': item.get('link', ''),
                'image': item.get('image', ''),
                'mall': item.get('mallName', ''),
                'brand': item.get('brand', ''),
                'category': item.get('category1', ''),
            })
        
        return results
    
    def search_coupang(self, query: str, display: int = 3) -> List[Dict]:
        """쿠팡 웹 스크래핑"""
        results = []
        try:
            url = f"https://www.coupang.com/np/search?q={urllib.parse.quote(query)}"
            response = requests.get(url, headers=self.headers, timeout=5)
            
            if response.status_code != 200:
                return results
            
            soup = BeautifulSoup(response.text, 'lxml')
            
            # 쿠팡 상품 리스트 파싱 (실제 셀렉터는 사이트 구조에 따라 조정 필요)
            products = soup.select('li.search-product')[:display]
            
            for product in products:
                try:
                    # 제목
                    title_elem = product.select_one('.name')
                    if not title_elem:
                        continue
                    title = title_elem.get_text(strip=True)
                    
                    # 가격
                    price_elem = product.select_one('.price-value')
                    if not price_elem:
                        continue
                    price_text = price_elem.get_text(strip=True).replace(',', '')
                    price = int(re.sub(r'\D', '', price_text))
                    
                    # 배송비 (로켓배송은 무료, 일반은 2,500원 가정)
                    is_rocket = product.select_one('.badge-rocket')
                    shipping = 0 if is_rocket else 2500
                    
                    # URL
                    link_elem = product.select_one('a')
                    url = 'https://www.coupang.com' + link_elem.get('href', '') if link_elem else ''
                    
                    results.append({
                        'platform': '쿠팡',
                        'title': title,
                        'price': price,
                        'shipping': shipping,
                        'total': price + shipping,
                        'url': url,
                        'is_rocket': bool(is_rocket),
                    })
                except Exception as e:
                    continue
        
        except Exception as e:
            print(f"⚠️  쿠팡 스크래핑 에러: {e}", file=sys.stderr)
        
        return results
    
    def search_11st(self, query: str, display: int = 3) -> List[Dict]:
        """11번가 웹 스크래핑"""
        results = []
        try:
            url = f"https://search.11st.co.kr/Search.tmall?kwd={urllib.parse.quote(query)}"
            response = requests.get(url, headers=self.headers, timeout=5)
            
            if response.status_code != 200:
                return results
            
            soup = BeautifulSoup(response.text, 'lxml')
            
            # 11번가 상품 리스트 파싱 (실제 셀렉터는 사이트 구조에 따라 조정 필요)
            products = soup.select('div.c_card')[:display]
            
            for product in products:
                try:
                    # 제목
                    title_elem = product.select_one('.c_card__title')
                    if not title_elem:
                        continue
                    title = title_elem.get_text(strip=True)
                    
                    # 가격
                    price_elem = product.select_one('.c_card__price strong')
                    if not price_elem:
                        continue
                    price_text = price_elem.get_text(strip=True).replace(',', '')
                    price = int(re.sub(r'\D', '', price_text))
                    
                    # 배송비 (일반적으로 2,500원, 무료배송 표시 확인)
                    free_shipping = product.select_one('.c_card__delivery:contains("무료")')
                    shipping = 0 if free_shipping else 2500
                    
                    # URL
                    link_elem = product.select_one('a')
                    url = link_elem.get('href', '') if link_elem else ''
                    if url and not url.startswith('http'):
                        url = 'https://www.11st.co.kr' + url
                    
                    results.append({
                        'platform': '11번가',
                        'title': title,
                        'price': price,
                        'shipping': shipping,
                        'total': price + shipping,
                        'url': url,
                    })
                except Exception as e:
                    continue
        
        except Exception as e:
            print(f"⚠️  11번가 스크래핑 에러: {e}", file=sys.stderr)
        
        return results
    
    def search_all(self, query: str, platforms: List[str], display: int) -> List[Dict]:
        """모든 플랫폼 검색 및 병합"""
        all_results = []
        
        if 'naver' in platforms:
            all_results.extend(self.search_naver(query, display))
        
        if 'coupang' in platforms:
            all_results.extend(self.search_coupang(query, display))
        
        if '11st' in platforms:
            all_results.extend(self.search_11st(query, display))
        
        return all_results


def format_price(price: int) -> str:
    """가격 포맷팅 (천 단위 쉼표)"""
    return f"{price:,}원"


def format_output(results: List[Dict], sort_by: str = 'price') -> str:
    """결과를 보기 좋게 포맷팅"""
    if not results:
        return "❌ 검색 결과가 없습니다."
    
    # 정렬
    if sort_by == 'price':
        results.sort(key=lambda x: x['total'])
    
    # 최저가 찾기
    min_price = min(r['total'] for r in results)
    
    output = []
    output.append(f"🔍 검색 결과: {len(results)}개 상품\n")
    
    for i, item in enumerate(results, 1):
        platform_icon = {
            '네이버쇼핑': '🛍️',
            '쿠팡': '🛒',
            '11번가': '🏬',
        }.get(item['platform'], '🏪')
        
        # 제목 (너무 길면 자르기)
        title = item['title']
        if len(title) > 60:
            title = title[:57] + '...'
        
        output.append(f"{platform_icon} [{item['platform']}] {title}")
        
        # 가격 정보
        price_line = f"   💰 {format_price(item['price'])}"
        if item['shipping'] > 0:
            price_line += f" (배송비 {format_price(item['shipping'])})"
        else:
            price_line += " (배송비 무료)"
        
        price_line += f" = 총 {format_price(item['total'])}"
        
        # 최저가 표시
        if item['total'] == min_price:
            price_line += " ⭐ 최저가!"
        
        output.append(price_line)
        
        # 추가 정보
        if item.get('is_rocket'):
            output.append("   🚀 로켓배송")
        
        if item.get('mall'):
            output.append(f"   🏪 {item['mall']}")
        
        # URL
        if item.get('url'):
            output.append(f"   🔗 {item['url']}")
        
        output.append("")  # 빈 줄
    
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description='한국형 쇼핑 검색 - 네이버/쿠팡/11번가 통합 검색',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
예시:
  search.py "갤럭시 버즈"
  search.py "아이폰 16" --platforms naver,coupang --display 5
  search.py "노트북" --max-price 1000000 --sort price
        """
    )
    
    parser.add_argument('query', help='검색어')
    parser.add_argument('--display', type=int, default=3, help='플랫폼당 결과 수 (기본: 3, 최대: 10)')
    parser.add_argument('--platforms', default='naver,coupang,11st', help='검색할 플랫폼 (쉼표 구분)')
    parser.add_argument('--sort', default='price', choices=['price', 'review'], help='정렬 기준')
    parser.add_argument('--max-price', type=int, help='최대 가격 필터 (원 단위)')
    parser.add_argument('--json', action='store_true', help='JSON 형식으로 출력')
    
    args = parser.parse_args()
    
    # 유효성 검사
    if args.display < 1 or args.display > 10:
        print("❌ display는 1-10 사이여야 합니다.", file=sys.stderr)
        sys.exit(1)
    
    platforms = [p.strip() for p in args.platforms.split(',')]
    valid_platforms = {'naver', 'coupang', '11st'}
    platforms = [p for p in platforms if p in valid_platforms]
    
    if not platforms:
        print("❌ 유효한 플랫폼이 없습니다. (naver, coupang, 11st)", file=sys.stderr)
        sys.exit(1)
    
    # 검색 실행
    searcher = ProductSearcher()
    results = searcher.search_all(args.query, platforms, args.display)
    
    # 가격 필터
    if args.max_price:
        results = [r for r in results if r['total'] <= args.max_price]
    
    # 출력
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(format_output(results, args.sort))


if __name__ == '__main__':
    main()
```

