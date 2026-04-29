---
name: k-cinema-bridge
description: Query Korean multiplex (Lotte Cinema, CGV, Megabox) box office rankings and upcoming movie data enriched with KOBIS details. Use when the user asks about Korean movies currently showing, box office rankings, upcoming releases, or wants movie recommendations based on genre, director, actor, or rating.
homepage: https://uyeong.github.io/k-cinema-bridge/
allowed-tools: WebFetch
---

# k-cinema-bridge

A JSON API providing Korean multiplex (Lotte Cinema, CGV, Megabox) box office and upcoming movie data, enriched with detailed information such as genre, director, and cast from KOBIS (Korean Film Council). Data is automatically refreshed daily at 00:00 UTC.

## API Reference

- Base URL: `https://uyeong.github.io/k-cinema-bridge`
- All endpoints are accessible via `GET` requests without authentication.
- The `info` field may be `null`, so always perform a `null` check before accessing it.

| Endpoint | Description |
|---|---|
| GET /api/boxoffice.json | Combined box office from all sources (`{lotte, cgv, megabox}`) |
| GET /api/boxoffice/{source}.json | Box office by source (`BoxOfficeMovie[]`) |
| GET /api/upcoming.json | Combined upcoming movies from all sources (`{lotte, cgv, megabox}`) |
| GET /api/upcoming/{source}.json | Upcoming movies by source (`UpcomingMovie[]`) |

Valid source values: `lotte`, `cgv`, `megabox`

## Data Models

### BoxOfficeMovie

```
source: "lotte" | "cgv" | "megabox"
rank: number          -- Box office rank (starting from 1)
title: string         -- Movie title
rating: string        -- Audience rating
posterUrl: string     -- Poster image URL
info?: MovieInfo      -- KOBIS detailed info (may be null)
```

### UpcomingMovie

```
source: "lotte" | "cgv" | "megabox"
title: string         -- Movie title
rating: string        -- Audience rating
posterUrl: string     -- Poster image URL
releaseDate: string   -- Release date (YYYY-MM-DD, may be an empty string)
info?: MovieInfo      -- KOBIS detailed info (may be null)
```

### MovieInfo

```
code, title, englishTitle, originalTitle: string
runtime: string (minutes)
productionYear, openDate (YYYYMMDD), productionStatus, type: string
nations: string[]     -- Production countries
genres: string[]
directors: {name, englishName}[]
actors: {name, englishName, role, roleEnglish}[]
showTypes: {group, name}[]
companies: {code, name, englishName, part}[]
audits: {number, grade}[]
staff: {name, englishName, role}[]
```

## Instructions

### Recommending Popular Movies

When the user asks for movie recommendations or what's popular:

1. Fetch `GET {BASE_URL}/api/boxoffice.json` to retrieve combined box office data from all sources.
2. Identify movies that appear across multiple sources with low rank values — lower rank means higher popularity.
3. Present the top-ranked movies with their title, rating, and genre from `info.genres` if available.

### Announcing Upcoming Releases

When the user asks about upcoming or soon-to-be-released movies:

1. Fetch `GET {BASE_URL}/api/upcoming.json` to retrieve combined upcoming movie data.
2. Filter results by `releaseDate` (YYYY-MM-DD) to match the user's requested time range.
3. Provide details such as genre, directors, and actors from the `info` field if available.

### Searching by Genre, Director, or Actor

When the user asks about a specific genre, director, or actor:

1. Fetch both `GET {BASE_URL}/api/boxoffice.json` and `GET {BASE_URL}/api/upcoming.json`.
2. Filter results using the `info` field:
    - Genre: match against `info.genres`
    - Director: match against `info.directors[].name`
    - Actor: match against `info.actors[].name`
3. Always null-check the `info` field before accessing nested properties.

### Filtering by Audience Rating

When the user asks for age-appropriate movies:

1. Use the `rating` field to filter. This field is always present and does not require the `info` field.
2. Known rating values: "전체 관람가" (All ages), "12세 관람가" (12+), "15세 관람가" (15+), "청소년 관람불가" (Adults only).

### Querying a Specific Multiplex

When the user asks about a specific cinema chain:

1. Fetch `GET {BASE_URL}/api/boxoffice/{source}.json` or `GET {BASE_URL}/api/upcoming/{source}.json`.
2. Valid source values: `lotte`, `cgv`, `megabox`.

### Comparing Across Multiplexes

When the user asks to compare rankings between cinema chains:

1. Fetch `GET {BASE_URL}/api/boxoffice.json` to retrieve combined data.
2. Find movies with the same `title` across different sources and compare their `rank` values.

## Response Guidelines

- Respond in the same language the user is using.
- When presenting movie lists, include title, rank or release date, rating, and genre when available.
- If `info` is `null` for a movie, present only the base fields (title, rank, rating, posterUrl) without guessing missing details.
- When comparing across multiplexes, use a table format for clarity.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "uyeong",
  "slug": "k-cinema-bridge",
  "displayName": "K Cinema Bridge",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770914903188,
    "commit": "https://github.com/openclaw/skills/commit/7010261861da40ad5a3dfcf2e0c73266b3865d4e"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770786312361,
      "commit": "https://github.com/openclaw/skills/commit/dab6b058c2804e140c806cbec10a75fde979ce47"
    }
  ]
}
```

### openapi.json

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "k-cinema-bridge",
    "description": "한국 멀티플렉스(롯데시네마, CGV, 메가박스) 영화 데이터 통합 JSON API. KOBIS 영화진흥위원회 데이터로 보강된 박스오피스 및 상영예정작 정보를 제공합니다.",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://uyeong.github.io/k-cinema-bridge"
    }
  ],
  "paths": {
    "/api/boxoffice.json": {
      "get": {
        "operationId": "getAllBoxOffice",
        "summary": "전체 소스 박스오피스 종합",
        "description": "롯데시네마, CGV, 메가박스의 박스오피스 데이터를 소스별로 그룹화하여 반환합니다.",
        "responses": {
          "200": {
            "description": "소스별 박스오피스 목록",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "lotte": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/BoxOfficeMovie" }
                    },
                    "cgv": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/BoxOfficeMovie" }
                    },
                    "megabox": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/BoxOfficeMovie" }
                    }
                  },
                  "required": ["lotte", "cgv", "megabox"]
                }
              }
            }
          }
        }
      }
    },
    "/api/boxoffice/{source}.json": {
      "get": {
        "operationId": "getBoxOfficeBySource",
        "summary": "소스별 박스오피스",
        "description": "특정 멀티플렉스의 박스오피스 데이터를 반환합니다.",
        "parameters": [
          {
            "name": "source",
            "in": "path",
            "required": true,
            "schema": { "$ref": "#/components/schemas/CinemaSource" },
            "description": "멀티플렉스 소스"
          }
        ],
        "responses": {
          "200": {
            "description": "박스오피스 목록",
            "content": {
              "application/json": {
                "schema": {
                  "type": "array",
                  "items": { "$ref": "#/components/schemas/BoxOfficeMovie" }
                }
              }
            }
          }
        }
      }
    },
    "/api/upcoming.json": {
      "get": {
        "operationId": "getAllUpcoming",
        "summary": "전체 소스 상영예정작 종합",
        "description": "롯데시네마, CGV, 메가박스의 상영예정작 데이터를 소스별로 그룹화하여 반환합니다.",
        "responses": {
          "200": {
            "description": "소스별 상영예정작 목록",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "lotte": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/UpcomingMovie" }
                    },
                    "cgv": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/UpcomingMovie" }
                    },
                    "megabox": {
                      "type": "array",
                      "items": { "$ref": "#/components/schemas/UpcomingMovie" }
                    }
                  },
                  "required": ["lotte", "cgv", "megabox"]
                }
              }
            }
          }
        }
      }
    },
    "/api/upcoming/{source}.json": {
      "get": {
        "operationId": "getUpcomingBySource",
        "summary": "소스별 상영예정작",
        "description": "특정 멀티플렉스의 상영예정작 데이터를 반환합니다.",
        "parameters": [
          {
            "name": "source",
            "in": "path",
            "required": true,
            "schema": { "$ref": "#/components/schemas/CinemaSource" },
            "description": "멀티플렉스 소스"
          }
        ],
        "responses": {
          "200": {
            "description": "상영예정작 목록",
            "content": {
              "application/json": {
                "schema": {
                  "type": "array",
                  "items": { "$ref": "#/components/schemas/UpcomingMovie" }
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "CinemaSource": {
        "type": "string",
        "enum": ["lotte", "cgv", "megabox"],
        "description": "멀티플렉스 소스 (lotte: 롯데시네마, cgv: CGV, megabox: 메가박스)"
      },
      "BoxOfficeMovie": {
        "type": "object",
        "properties": {
          "source": { "$ref": "#/components/schemas/CinemaSource" },
          "rank": { "type": "integer", "description": "박스오피스 순위" },
          "title": { "type": "string", "description": "영화 제목" },
          "rating": { "type": "string", "description": "관람 등급" },
          "posterUrl": { "type": "string", "format": "uri", "description": "포스터 이미지 URL" },
          "info": {
            "oneOf": [
              { "$ref": "#/components/schemas/MovieInfo" },
              { "type": "null" }
            ],
            "description": "KOBIS 영화 상세 정보 (매칭 실패 시 null)"
          }
        },
        "required": ["source", "rank", "title", "rating", "posterUrl"]
      },
      "UpcomingMovie": {
        "type": "object",
        "properties": {
          "source": { "$ref": "#/components/schemas/CinemaSource" },
          "title": { "type": "string", "description": "영화 제목" },
          "rating": { "type": "string", "description": "관람 등급" },
          "posterUrl": { "type": "string", "format": "uri", "description": "포스터 이미지 URL" },
          "releaseDate": { "type": "string", "description": "개봉 예정일 (YYYY-MM-DD)" },
          "info": {
            "oneOf": [
              { "$ref": "#/components/schemas/MovieInfo" },
              { "type": "null" }
            ],
            "description": "KOBIS 영화 상세 정보 (매칭 실패 시 null)"
          }
        },
        "required": ["source", "title", "rating", "posterUrl", "releaseDate"]
      },
      "MovieInfo": {
        "type": "object",
        "description": "KOBIS 영화진흥위원회 영화 상세 정보",
        "properties": {
          "code": { "type": "string", "description": "KOBIS 영화 코드" },
          "title": { "type": "string", "description": "영화 제목 (한글)" },
          "englishTitle": { "type": "string", "description": "영문 제목" },
          "originalTitle": { "type": "string", "description": "원제" },
          "runtime": { "type": "string", "description": "상영 시간 (분)" },
          "productionYear": { "type": "string", "description": "제작 연도" },
          "openDate": { "type": "string", "description": "개봉일 (YYYYMMDD)" },
          "productionStatus": { "type": "string", "description": "제작 상태" },
          "type": { "type": "string", "description": "영화 유형 (장편, 단편 등)" },
          "nations": { "type": "array", "items": { "type": "string" }, "description": "제작 국가" },
          "genres": { "type": "array", "items": { "type": "string" }, "description": "장르" },
          "directors": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "name": { "type": "string" },
                "englishName": { "type": "string" }
              },
              "required": ["name", "englishName"]
            },
            "description": "감독"
          },
          "actors": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "name": { "type": "string" },
                "englishName": { "type": "string" },
                "role": { "type": "string" },
                "roleEnglish": { "type": "string" }
              },
              "required": ["name", "englishName", "role", "roleEnglish"]
            },
            "description": "출연 배우"
          },
          "showTypes": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "group": { "type": "string" },
                "name": { "type": "string" }
              },
              "required": ["group", "name"]
            },
            "description": "상영 형태 (2D, IMAX 등)"
          },
          "companies": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "code": { "type": "string" },
                "name": { "type": "string" },
                "englishName": { "type": "string" },
                "part": { "type": "string" }
              },
              "required": ["code", "name", "englishName", "part"]
            },
            "description": "관련 회사 (배급사, 제작사 등)"
          },
          "audits": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "number": { "type": "string" },
                "grade": { "type": "string" }
              },
              "required": ["number", "grade"]
            },
            "description": "심의 정보"
          },
          "staff": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "name": { "type": "string" },
                "englishName": { "type": "string" },
                "role": { "type": "string" }
              },
              "required": ["name", "englishName", "role"]
            },
            "description": "스태프"
          }
        },
        "required": ["code", "title", "englishTitle", "originalTitle", "runtime", "productionYear", "openDate", "productionStatus", "type", "nations", "genres", "directors", "actors", "showTypes", "companies", "audits", "staff"]
      }
    }
  }
}
```

