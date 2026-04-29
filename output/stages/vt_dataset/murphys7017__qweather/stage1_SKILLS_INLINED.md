---
name: weather-query
description: "天气查询：使用和风天气（JWT+Host）获取实时天气与未来预报；支持城市名/LocationID/经纬度；缺省地点可用 QWEATHER_DEFAULT_LOCATION。"
tools:
  - qweather_location_lookup
  - weather_now
  - weather_forecast
functions:
  - qweather_location_lookup
  - weather_now
  - weather_forecast
---

# 目标

- 给用户提供可靠的实时天气与预报（不依赖通用 web_search）。
- 自动处理地点输入（城市名/经纬度/locationId）。
- 支持“今天/明天/后天/未来N天”等表达。

# 触发条件

- 用户提到：天气、气温、下雨、降温、风、湿度、预报、今天/明天/后天、未来几天。
- 一旦判定是天气问题，优先本 skill。

# 工作流

1) 获取地点
- 若用户提供地点：调用 qweather_location_lookup({location})
- 若未提供地点：
  - 若 env 存在 QWEATHER_DEFAULT_LOCATION：使用默认地点，并明确说明“按默认地点查询”
  - 否则追问用户城市/地点

2) 判断查询类型
- “现在/当前/实时”：调用 weather_now({location})
- “今天/明天/后天/未来N天”：调用 weather_forecast({location, days})

建议 days 映射：
- 今天：days=1
- 明天：days=2（输出前2天，重点标明第2天）
- 后天：days=3（重点标明第3天）
- “未来几天”：默认 days=3；用户说 N 天则用 N（上限 15）

3) 输出格式
- 地点（解析后的 name）
- 实时：天气现象、气温/体感、湿度、风向风力、观测时间
- 预报：每天最高/最低、白天/夜间天气、降水（如有）、风力

# 约束

- 不要使用 web_search 代替天气数据源。
- API 失败时：返回明确错误，并提示检查 env：
  - QWEATHER_API_HOST / QWEATHER_PROJECT_ID / QWEATHER_CREDENTIALS_ID / QWEATHER_PRIVATE_KEY_PATH
  - 或使用 QWEATHER_DEFAULT_LOCATION 设置默认查询地点

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "murphys7017",
  "slug": "qweather",
  "displayName": "和风天气查询功能",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770277895476,
    "commit": "https://github.com/openclaw/skills/commit/b1b86e6cba1b750d58c3cd61eb8fbd87c7aeaa9f"
  },
  "history": []
}
```

### lib/ed25519-private.txt

```text
-----BEGIN PRIVATE KEY-----
openssl genpkey -algorithm ED25519 -out ed25519-private.pem && openssl pkey -pubout -in ed25519-private.pem > ed25519-public.pem
-----END PRIVATE KEY-----
```

### lib/gen_qweather_token.js

```javascript
// gen_qweather_token.js
// 零依赖：用 Node crypto 生成 Ed25519 (EdDSA) JWT，便于去 QWeather 控制台验证

const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const CONFIG = require("./qweather_config");


function base64url(input) {
  const buf = Buffer.isBuffer(input) ? input : Buffer.from(input);
  return buf
    .toString("base64")
    .replace(/=/g, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
}

function loadPrivateKey() {
  const keyPath = path.isAbsolute(CONFIG.PRIVATE_KEY_PATH)
    ? CONFIG.PRIVATE_KEY_PATH
    : path.join(__dirname, CONFIG.PRIVATE_KEY_PATH);

  return fs.readFileSync(keyPath, "utf8");
}


function generateJwtEd25519(PROJECT_ID, CREDENTIALS_ID, PRIVATE_KEY_PATH) {
  const now = Math.floor(Date.now() / 1000);

  // QWeather 建议：iat = now - 30，防时钟偏差
  const payload = {
    sub: PROJECT_ID,
    iat: now - 30,
    exp: now - 30 + 900, // 15 min
  };

  const header = {
    alg: "EdDSA",
    kid: CREDENTIALS_ID,
    typ: "JWT",
  };

  const encodedHeader = base64url(JSON.stringify(header));
  const encodedPayload = base64url(JSON.stringify(payload));
  const signingInput = `${encodedHeader}.${encodedPayload}`;

  const privateKeyPem = loadPrivateKey(PRIVATE_KEY_PATH);

  // Ed25519 签名：crypto.sign(null, data, privateKey)
  const signature = crypto.sign(null, Buffer.from(signingInput), privateKeyPem);
  const encodedSig = base64url(signature);

  const token = `${signingInput}.${encodedSig}`;
  return { token, payload, header };
}

const { token, payload } = generateJwtEd25519(CONFIG.PROJECT_ID, CONFIG.CREDENTIALS_ID, CONFIG.PRIVATE_KEY_PATH);

console.log("JWT TOKEN:");
console.log(token);
console.log("\nPayload preview:");
console.log(payload);
```

### lib/qweather_config.js

```javascript
// qweather_config.js
// ⚠️ 所有配置只写在这里，其他文件禁止再写死

module.exports = {
  // 你的专属 API Host
  API_HOST: "xxx.re.qweatherapi.com",

  // JWT 相关
  PROJECT_ID: "xxx",
  CREDENTIALS_ID: "xxxx",

  // 私钥路径（相对当前文件）
  PRIVATE_KEY_PATH: "./ed25519-private.txt",

  // 可选：默认城市（用户没说地点时用）
  DEFAULT_LOCATION: "xx",
};
```

### lib/qweather_geo_tool.js

```javascript
// qweather_geo_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");

const BASE_URL = `https://${CONFIG.API_HOST}`;

function isLatLon(s) {
  return /^-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?$/.test(s);
}
function isId(s) {
  return /^\d+$/.test(s);
}

async function qweather_location_lookup({ location }) {
  const input = String(location || "").trim();
  if (!input) return { success: false, error: "Missing location" };

  // 经纬度
  if (isLatLon(input)) {
    return {
      success: true,
      locationId: input.replace(/\s+/g, ""),
      name: input,
      resolvedFrom: "latlon",
    };
  }

  // locationId
  if (isId(input)) {
    return {
      success: true,
      locationId: input,
      name: input,
      resolvedFrom: "id",
    };
  }

  // 城市名 → Geo API
  const jwt = await getQWeatherJwt(true);

  const resp = await axios.get(`${BASE_URL}/geo/v2/city/lookup`, {
    params: { location: input, number: 5 },
    headers: {
      Authorization: `Bearer ${jwt}`,
      Accept: "application/json",
      "User-Agent": "OpenClaw-QWeather/1.0",
    },
    timeout: 15000,
  });

  const data = resp.data;
  if (data?.code !== "200" || !data.location?.length) {
    return { success: false, error: `Geo lookup failed (${data?.code})` };
  }

  const best = data.location[0];
  return {
    success: true,
    locationId: best.id,
    name: `${best.name}·${best.adm1 || ""}`,
    resolvedFrom: "name",
    raw: best,
  };
}

module.exports = { qweather_location_lookup };
```

### lib/qweather_hourly_tool.js

```javascript
// qweather_hourly_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");
const { qweather_location_lookup } = require("./qweather_geo_tool");

const BASE_URL = `https://${CONFIG.API_HOST}`;

/**
 * 获取逐小时天气预报
 * @param {Object} options - 选项
 * @param {string} options.location - 位置（城市名、经纬度或ID）
 * @param {string} options.hours - 预报小时数（24h, 72h, 168h，默认为24h）
 * @returns {Promise<Object>} 逐小时天气预报数据
 */
async function weather_hourly({ location, hours = '24h' } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    return { success: false, error: `Location lookup failed: ${resolved.error}` };
  }

  const jwt = await getQWeatherJwt();

  // 验证小时参数
  const validHours = ['24h', '72h', '168h'];
  const hoursParam = validHours.includes(hours) ? hours : '24h';

  try {
    const resp = await axios.get(`${BASE_URL}/v7/weather/${hoursParam}`, {
      params: { location: resolved.locationId },
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      return { success: false, error: `Hourly forecast API error (${data?.code})` };
    }

    return {
      success: true,
      location: resolved.name,
      hours: hoursParam,
      hourly: data.hourly.map(hour => ({
        time: hour.fxTime,      // 预报时间
        temp: parseInt(hour.temp), // 温度
        text: hour.text,        // 天气状况描述
        icon: hour.icon,        // 天气图标代码
        wind360: hour.wind360,  // 风向360度
        windDir: hour.windDir,  // 风向
        windScale: hour.windScale, // 风力等级
        windSpeed: parseInt(hour.windSpeed), // 风速(km/h)
        humidity: parseInt(hour.humidity),   // 相对湿度(%)
        precip: parseFloat(hour.precip),     // 降水量(mm)
        pop: parseInt(hour.pop) || 0,        // 降水概率(%)
        pressure: parseInt(hour.pressure),   // 大气压强(hPa)
        cloud: parseInt(hour.cloud) || 0,    // 云量(%)
        dew: parseInt(hour.dew) || null      // 露点温度(°C)
      })),
      source: 'QWeather Hourly Forecast API'
    };
  } catch (error) {
    return { success: false, error: `Hourly forecast request failed: ${error.message}` };
  }
}

module.exports = { weather_hourly };
```

### lib/qweather_indices_tool.js

```javascript
// qweather_indices_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");
const { qweather_location_lookup } = require("./qweather_geo_tool");

const BASE_URL = `https://${CONFIG.API_HOST}`;

/**
 * 获取生活指数信息
 * @param {Object} options - 选项
 * @param {string} options.location - 位置（城市名、经纬度或ID）
 * @param {string} options.days - 预报天数（1d 或 3d，默认为1d）
 * @param {string} options.type - 指数类型（可选，如果不指定则返回全部）
 * @returns {Promise<Object>} 生活指数数据
 */
async function weather_indices({ location, days = '1d', type = 'all' } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    return { success: false, error: `Location lookup failed: ${resolved.error}` };
  }

  const jwt = await getQWeatherJwt();

  try {
    // 构建API端点 - 根据文档，应该是 /v7/indices/{days}
    const daysParam = ['1d', '3d'].includes(days) ? days : '1d';
    const endpoint = `/v7/indices/${daysParam}`;
    
    const params = { location: resolved.locationId };
    
    // 如果指定了类型，则添加type参数
    if (type && type !== 'all') {
      params.type = type;
    }
    
    const resp = await axios.get(`${BASE_URL}${endpoint}`, {
      params: params,
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      return { success: false, error: `Indices API error (${data?.code})` };
    }

    return {
      success: true,
      location: resolved.name,
      indices: Array.isArray(data.daily) ? data.daily.map(index => ({
        date: index.date,  // 日期
        type: index.type,  // 指数类型ID
        name: index.name,  // 指数名称
        level: index.level,  // 指数等级
        category: index.category,  // 指数分类
        text: index.text,  // 指数详情
      })) : [],
      source: 'QWeather Indices API'
    };
  } catch (error) {
    return { success: false, error: `Indices request failed: ${error.message}` };
  }
}

module.exports = { weather_indices };
```

### lib/qweather_jwt_session.js

```javascript
// qweather_jwt_session.js
const path = require("path");
const fs = require("fs");
const crypto = require("crypto");
const CONFIG = require("./qweather_config");

function base64url(input) {
  const buf = Buffer.isBuffer(input) ? input : Buffer.from(input);
  return buf
    .toString("base64")
    .replace(/=/g, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
}

function loadPrivateKey() {
  const keyPath = path.isAbsolute(CONFIG.PRIVATE_KEY_PATH)
    ? CONFIG.PRIVATE_KEY_PATH
    : path.join(__dirname, CONFIG.PRIVATE_KEY_PATH);

  return fs.readFileSync(keyPath, "utf8");
}


function generateJwtEd25519(PROJECT_ID, CREDENTIALS_ID, PRIVATE_KEY_PATH) {
  const now = Math.floor(Date.now() / 1000);

  // QWeather 建议：iat = now - 30，防时钟偏差
  const payload = {
    sub: PROJECT_ID,
    iat: now - 30,
    exp: now - 30 + 900, // 15 min
  };

  const header = {
    alg: "EdDSA",
    kid: CREDENTIALS_ID,
    typ: "JWT",
  };

  const encodedHeader = base64url(JSON.stringify(header));
  const encodedPayload = base64url(JSON.stringify(payload));
  const signingInput = `${encodedHeader}.${encodedPayload}`;

  const privateKeyPem = loadPrivateKey(PRIVATE_KEY_PATH);

  // Ed25519 签名：crypto.sign(null, data, privateKey)
  const signature = crypto.sign(null, Buffer.from(signingInput), privateKeyPem);
  const encodedSig = base64url(signature);

  const token = `${signingInput}.${encodedSig}`;
  return token
}



let cache = null; // { token: string, expMs: number }

// 仅用于解析 exp / sub（不校验签名）
function decodePayload(token) {
  const [, payloadB64] = token.split(".");
  const json = Buffer.from(payloadB64, "base64url").toString("utf8");
  return JSON.parse(json);
}

async function getQWeatherJwt({ debug = false } = {}) {
  // 命中缓存
  if (cache && Date.now() < cache.expMs - 60_000) {
    return cache.token;
  }

  const keyPath = path.isAbsolute(CONFIG.PRIVATE_KEY_PATH)
    ? CONFIG.PRIVATE_KEY_PATH
    : path.join(__dirname, CONFIG.PRIVATE_KEY_PATH);

  // ✅ 只做一件事：调用你“已经验证正确”的生成函数
  const token  = generateJwtEd25519(
    CONFIG.PROJECT_ID,
    CONFIG.CREDENTIALS_ID,
    keyPath
  );

  if (!token || typeof token !== "string") {
    throw new Error("JWT generate failed: empty token");
  }

  const payload = decodePayload(token);
  if (!payload?.exp) {
    throw new Error("JWT generate failed: cannot decode exp");
  }

  cache = {
    token,
    expMs: payload.exp * 1000,
  };

  if (debug) {
    console.log("[QWEATHER JWT]", {
      sub: payload.sub,
      iat: payload.iat,
      exp: payload.exp,
    });
  }

  return token;
}

function clearQWeatherJwtCache() {
  cache = null;
}

module.exports = {
  getQWeatherJwt,
  clearQWeatherJwtCache,
};
```

### lib/qweather_precipitation_tool.js

```javascript
// qweather_precipitation_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");
const { qweather_location_lookup } = require("./qweather_geo_tool");

const BASE_URL = `https://${CONFIG.API_HOST}`;

/**
 * 获取分钟级降水预报
 * @param {Object} options - 选项
 * @param {string} options.location - 位置（城市名、经纬度或ID）
 * @returns {Promise<Object>} 降水预报数据
 */
async function weather_minutely_precipitation({ location } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    return { success: false, error: `Location lookup failed: ${resolved.error}` };
  }

  const jwt = await getQWeatherJwt();

  // 降水API需要经纬度格式，而不是位置ID
  let locationParam;
  if (resolved.resolvedFrom === 'latlon') {
    // 如果输入已经是经纬度格式，直接使用
    locationParam = resolved.locationId;
  } else {
    // 如果是通过城市名或其他方式解析的，使用原始数据中的经纬度
    const lat = resolved.raw?.lat || resolved.lat;
    const lon = resolved.raw?.lon || resolved.lon;
    if (lat && lon) {
      locationParam = `${lon},${lat}`;  // 注意：经纬度顺序是 lon,lat
    } else {
      return { success: false, error: "Unable to extract coordinates for precipitation API" };
    }
  }

  try {
    const resp = await axios.get(`${BASE_URL}/v7/minutely/5m`, {
      params: { location: locationParam },
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      return { success: false, error: `Precipitation API error (${data?.code})` };
    }

    return {
      success: true,
      location: resolved.name,
      precipitation: {
        summary: data.summary,  // 降水概要
        updateTime: data.updateTime,  // 更新时间
        fxLink: data.fxLink,  // 响应式页面链接
        minutely: data.minutely.map(item => ({
          time: item.fxTime,  // 预报时间
          precip: parseFloat(item.precip),  // 5分钟累计降水量，单位毫米
          type: item.type  // 降水类型: rain/snow/mix
        }))
      },
      source: 'QWeather Minutely Precipitation API'
    };
  } catch (error) {
    return { success: false, error: `Precipitation request failed: ${error.message}` };
  }
}

module.exports = { weather_minutely_precipitation };
```

### lib/qweather_warning_tool.js

```javascript
// qweather_warning_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");
const { qweather_location_lookup } = require("./qweather_geo_tool");

const BASE_URL = `https://${CONFIG.API_HOST}`;

/**
 * 获取气象灾害预警信息
 * @param {Object} options - 选项
 * @param {string} options.location - 位置（城市名、经纬度或ID）
 * @returns {Promise<Object>} 气象灾害预警数据
 */
async function weather_warning({ location } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    return { success: false, error: `Location lookup failed: ${resolved.error}` };
  }

  const jwt = await getQWeatherJwt();

  try {
    const resp = await axios.get(`${BASE_URL}/v7/warning/now`, {
      params: { location: resolved.locationId },
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      return { success: false, error: `Warning API error (${data?.code})` };
    }

    return {
      success: true,
      location: resolved.name,
      warning: {
        updateTime: data.updateTime,  // 数据更新时间
        fxLink: data.fxLink,  // 响应式页面链接
        alerts: Array.isArray(data.warning) ? data.warning.map(alert => ({
          id: alert.id,  // 预警ID
          sender: alert.sender,  // 发布单位
          pubTime: alert.pubTime,  // 预警发布时间
          title: alert.title,  // 预警标题
          typeName: alert.typeName,  // 预警类型名称
          type: alert.type,  // 预警类型代码
          level: alert.level,  // 预警等级
          severity: alert.severity,  // 严重程度
          severityColor: alert.severityColor,  // 严重程度颜色
          startTime: alert.startTime,  // 开始时间
          endTime: alert.endTime,  // 结束时间
          status: alert.status,  // 状态
          description: alert.text,  // 预警详细信息（注意：字段名为text，不是description）
          related: alert.related  // 相关天气现象
        })) : [] // 如果没有预警或格式不同，返回空数组
      },
      source: 'QWeather Warning API'
    };
  } catch (error) {
    return { success: false, error: `Warning request failed: ${error.message}` };
  }
}

module.exports = { weather_warning };
```

### lib/qweather_weather_tool.js

```javascript
// qweather_weather_tool.js
const axios = require("axios");
const CONFIG = require("./qweather_config");
const { getQWeatherJwt } = require("./qweather_jwt_session");
const { qweather_location_lookup } = require("./qweather_geo_tool");

const BASE_URL = `https://${CONFIG.API_HOST}`;

async function weather_now({ location } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    // 如果企业API位置解析失败，回退到Open-Meteo
    try {
      const { weather_now_openmeteo } = require("./weather_now_openmeteo");
      return await weather_now_openmeteo({ location: loc });
    } catch (fallbackError) {
      return {
        success: false,
        error: `Location lookup failed: ${resolved.error}, fallback also failed: ${fallbackError.message}`
      };
    }
  }

  const jwt = await getQWeatherJwt();

  try {
    const resp = await axios.get(`${BASE_URL}/v7/weather/now`, {
      params: { location: resolved.locationId },
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      // 如果天气API调用失败，也回退到Open-Meteo
      try {
        const { weather_now_openmeteo } = require("./weather_now_openmeteo");
        return await weather_now_openmeteo({ location: loc });
      } catch (fallbackError) {
        return { success: false, error: `Weather API error (${data?.code}), fallback also failed: ${fallbackError.message}` };
      }
    }

    return {
      success: true,
      location: resolved.name,
      fxLink: data.fxLink,  // 添加天气详情链接
      now: {
        temp: data.now.temp,
        feelsLike: data.now.feelsLike,
        text: data.now.text,
        humidity: data.now.humidity,
        windDir: data.now.windDir,
        windScale: data.now.windScale,
        obsTime: data.now.obsTime,
      },
      source: 'QWeather Enterprise API'
    };
  } catch (error) {
    // 如果请求失败，回退到Open-Meteo
    try {
      const { weather_now_openmeteo } = require("./weather_now_openmeteo");
      return await weather_now_openmeteo({ location: loc });
    } catch (fallbackError) {
      return { success: false, error: `Weather request failed: ${error.message}, fallback also failed: ${fallbackError.message}` };
    }
  }
}

async function weather_forecast({ location, days = 3 } = {}) {
  const loc = location || CONFIG.DEFAULT_LOCATION;
  if (!loc) return { success: false, error: "Missing location" };

  const d = Math.max(1, Math.min(days, 15));
  const endpoint = d <= 3 ? "3d" : d <= 7 ? "7d" : "15d";

  // 解析位置
  const resolved = await qweather_location_lookup({ location: loc });
  if (!resolved.success) {
    return { success: false, error: `Location resolution failed: ${resolved.error}` };
  }

  const jwt = await getQWeatherJwt();

  try {
    const resp = await axios.get(`${BASE_URL}/v7/weather/${endpoint}`, {
      params: { location: resolved.locationId },
      headers: {
        Authorization: `Bearer ${jwt}`,
        Accept: "application/json",
        "User-Agent": "OpenClaw-QWeather/1.0",
      },
      timeout: 15000,
    });

    const data = resp.data;
    if (data?.code !== "200") {
      return { success: false, error: `Forecast API error (${data?.code})` };
    }

    return {
      success: true,
      location: resolved.name,
      days: d,
      forecast: data.daily.slice(0, d).map((x) => ({
        date: x.fxDate,
        tempMax: x.tempMax,
        tempMin: x.tempMin,
        textDay: x.textDay,
        textNight: x.textNight,
        precip: x.precip,
      })),
      source: 'QWeather Enterprise API'
    };
  } catch (error) {
    return { success: false, error: `Forecast request failed: ${error.message}` };
  }
}

module.exports = { weather_now, weather_forecast };
```

### lib/weather_now_free.js

```javascript
// 和风天气普通API的天气查询
const axios = require('axios');

/**
 * 通过和风天气普通API获取当前天气
 * @param {{ location?: string }} args 
 */
async function weather_now_free(args = {}) {
  const inputLoc = String(args.location || process.env.QWEATHER_DEFAULT_LOCATION || "Beijing").trim();
  
  // 检查是否设置了免费API密钥
  const freeApiKey = process.env.QWEATHER_FREE_API_KEY;
  if (!freeApiKey) {
    return { success: false, error: "Missing free API key (QWEATHER_FREE_API_KEY)" };
  }
  
  try {
    // 首先通过地名获取位置ID
    const locationResponse = await axios.get('https://geoapi.qweather.com/v2/city/lookup', {
      params: {
        location: inputLoc,
        key: freeApiKey
      },
      timeout: 10000
    });
    
    if (locationResponse.data.code !== '200' || !locationResponse.data.location || locationResponse.data.location.length === 0) {
      return { success: false, error: `Location not found: ${inputLoc}` };
    }
    
    const location = locationResponse.data.location[0];
    console.log(`Found location: ${location.name} (ID: ${location.id})`);
    
    // 使用位置ID获取天气数据
    const weatherResponse = await axios.get('https://devapi.qweather.com/v7/weather/now', {
      params: {
        location: location.id,
        key: freeApiKey
      },
      timeout: 10000
    });
    
    if (weatherResponse.data.code !== '200') {
      return { success: false, error: `Weather API error: ${weatherResponse.data.code}` };
    }
    
    const now = weatherResponse.data.now;
    
    return {
      success: true,
      location: { 
        input: inputLoc, 
        name: location.name,
        id: location.id,
        latitude: location.lat,
        longitude: location.lon
      },
      now: {
        obsTime: now.obsTime,
        temp: now.temp,
        feelsLike: now.feelsLike,
        text: now.text,
        humidity: now.humidity,
        windDir: now.windDir,
        windScale: now.windScale,
        windSpeed: now.windSpeed,
        precip: now.precip,
        vis: now.vis,
        pressure: now.pressure
      },
      source: 'QWeather Free API'
    };
  } catch (error) {
    return { success: false, error: `Free API error: ${error.message}` };
  }
}

module.exports = { weather_now_free };
```

### lib/weather_now_openmeteo.js

```javascript
// weather_now_openmeteo.js - 使用Open-Meteo作为备选的天气查询
const axios = require('axios');

/**
 * 通过Open-Meteo API获取当前天气
 * @param {{ location?: string }} args 
 */
async function weather_now_openmeteo(args = {}) {
  const inputLoc = String(args.location || process.env.QWEATHER_DEFAULT_LOCATION || "Beijing").trim();
  
  try {
    // 首先尝试地理编码
    const geocodeResponse = await axios.get('https://geocoding-api.open-meteo.com/v1/search', {
      params: { name: inputLoc },
      timeout: 10000
    });
    
    if (geocodeResponse.data.results && geocodeResponse.data.results.length > 0) {
      const location = geocodeResponse.data.results[0];
      
      // 使用坐标获取天气数据
      const weatherResponse = await axios.get('https://api.open-meteo.com/v1/forecast', {
        params: {
          latitude: location.latitude,
          longitude: location.longitude,
          current_weather: true
        },
        timeout: 10000
      });
      
      const current = weatherResponse.data.current_weather;
      
      return {
        success: true,
        location: { 
          input: inputLoc, 
          name: location.name, 
          latitude: location.latitude,
          longitude: location.longitude
        },
        now: {
          obsTime: new Date(current.time).toISOString(),
          temp: current.temperature,
          feelsLike: current.apparent_temperature || current.temperature,
          text: getWeatherDescription(current.weathercode),
          humidity: null, // Open-Meteo doesn't provide current humidity in this endpoint
          windDir: current.winddirection,
          windScale: Math.round(current.windspeed / 3.38), // Approximate scale based on Beaufort
          windSpeed: current.windspeed,
          precip: current.rain || 0,
          vis: null // Visibility not provided
        },
        source: 'Open-Meteo (free tier)'
      };
    } else {
      return { success: false, error: `Location not found: ${inputLoc}` };
    }
  } catch (error) {
    return { success: false, error: `Open-Meteo API error: ${error.message}` };
  }
}

/**
 * 将天气代码转换为描述
 * @param {number} code 
 */
function getWeatherDescription(code) {
  const descriptions = {
    0: '晴',
    1: '晴间多云',
    2: '阴',
    3: '多云',
    45: '雾',
    48: '霜雾',
    51: '小雨',
    53: '中雨',
    55: '大雨',
    56: '冻毛毛雨',
    57: '冻雨',
    61: '小雨',
    63: '中雨',
    65: '暴雨',
    66: '冻雨',
    67: '冻雨',
    71: '小雪',
    73: '中雪',
    75: '大雪',
    77: '雨夹雪',
    80: '阵雨',
    81: '雷阵雨',
    82: '暴雨',
    85: '阵雪',
    86: '雨夹雪',
    95: '雷暴',
    96: '冰雹',
    99: '大冰雹'
  };
  
  return descriptions[code] || `天气代码${code}`;
}

module.exports = { weather_now_openmeteo };
```

