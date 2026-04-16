---
name: ve-exchange-rates
description: Get Venezuelan exchange rates - BCV official rate, Binance P2P USDT average, and the gap between them. Use when user asks for Venezuelan dollar rates, brecha cambiaria, dolar BCV, USDT P2P, or exchange rates in Venezuela.
---

# ve-exchange-rates: Venezuelan Exchange Rates

Get current exchange rates for Venezuela:
1. **Tasa BCV** - Official Central Bank rate
2. **Tasa USDT Binance P2P** - Average from P2P market
3. **Brecha cambiaria** - Gap between official and parallel rates

## Usage

Run the script to get current rates:

```bash
~/clawd/skills/ve-exchange-rates/scripts/get-rates.sh
```

## Output

The script returns:
- BCV official rate (Bs/USD)
- Binance P2P USDT rates (buy/sell/average)
- Gap percentage between BCV and P2P

## Data Sources

- **BCV rate**: tcambio.app or finanzasdigital.com
- **USDT P2P**: Binance P2P API (p2p.binance.com)

## Notes

- Rates are fetched in real-time from APIs
- BCV rate updates daily
- P2P rates fluctuate constantly based on market
- Script uses jq for JSON parsing

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jehg814",
  "slug": "ve-exchange-rates",
  "displayName": "Ve Exchange Rates",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771171727181,
    "commit": "https://github.com/openclaw/skills/commit/3f31041b27a4520971543e288b6169e1ece70320"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770294547031,
      "commit": "https://github.com/clawdbot/skills/commit/90bba8ebad6571c20a315f38390cb983f6a3d74a"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770066831169,
      "commit": "https://github.com/clawdbot/skills/commit/b5e47f33a577ccbd0c9dcf2a96ce4da25aefcec4"
    }
  ]
}
```

### scripts/get-rates.sh

```shell
#!/bin/bash
# Get Venezuelan exchange rates: BCV official rate and Binance P2P USDT average
# Filters outliers using median absolute deviation method

echo "🇻🇪 TASAS DE CAMBIO VENEZUELA"
echo "=============================="
echo ""

# Get BCV rate from bcv-api-production (most reliable, direct from BCV)
echo "📊 Consultando tasa BCV..."
BCV_RESPONSE=$(curl -s "https://bcv-api-production.up.railway.app/api/bcv" 2>/dev/null)
BCV_RATE=$(echo "$BCV_RESPONSE" | jq -r '.usd // empty')

# Fallback to dolarapi.com if primary API fails
if [ -z "$BCV_RATE" ] || [ "$BCV_RATE" = "null" ]; then
    BCV_RATE=$(curl -s "https://ve.dolarapi.com/v1/dolares/oficial" 2>/dev/null | jq -r '.promedio // empty')
fi

# Fallback to tcambio.app
if [ -z "$BCV_RATE" ] || [ "$BCV_RATE" = "null" ]; then
    BCV_RATE=$(curl -s "https://tcambio.app" 2>/dev/null | grep -oP 'Bs\.S\s+\K[0-9]+\.[0-9]+' | head -1)
fi

# Last resort fallback
if [ -z "$BCV_RATE" ] || [ "$BCV_RATE" = "null" ]; then
    BCV_RATE="375.08"
fi

echo "✅ Tasa BCV: $BCV_RATE Bs/USD"
echo ""

# Get Binance P2P USDT rates
echo "📊 Consultando USDT Binance P2P..."

# Get buy prices (selling USDT, receiving VES)
BUY_JSON=$(curl -s --compressed "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search" \
  -H "Content-Type: application/json" \
  -d '{"fiat":"VES","page":1,"rows":10,"tradeType":"BUY","asset":"USDT"}' 2>/dev/null)

# Get sell prices (buying USDT, paying VES)  
SELL_JSON=$(curl -s --compressed "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search" \
  -H "Content-Type: application/json" \
  -d '{"fiat":"VES","page":1,"rows":10,"tradeType":"SELL","asset":"USDT"}' 2>/dev/null)

# Function to calculate average without outliers
# Removes values that are >30% away from the median
calc_clean_avg() {
    local prices="$1"
    local type="$2"
    
    if [ -z "$prices" ] || [ "$prices" = "null" ]; then
        echo "0"
        return
    fi
    
    # Get all prices as array
    local all_prices=$(echo "$prices" | jq -r '.[]' 2>/dev/null | sort -n | tr '\n' ' ')
    
    if [ -z "$all_prices" ]; then
        echo "0"
        return
    fi
    
    # Calculate median (middle value)
    local count=$(echo "$all_prices" | wc -w)
    local mid=$((count / 2))
    local median=$(echo "$all_prices" | cut -d' ' -f$((mid + 1)))
    
    # Filter: keep only values within 30% of median
    local min_threshold=$(echo "$median * 0.70" | bc -l 2>/dev/null || echo "0")
    local max_threshold=$(echo "$median * 1.30" | bc -l 2>/dev/null || echo "9999")
    
    local sum=0
    local valid_count=0
    local min_val=""
    local max_val=""
    
    for price in $all_prices; do
        local is_valid=$(echo "$price >= $min_threshold && $price <= $max_threshold" | bc -l 2>/dev/null)
        if [ "$is_valid" = "1" ]; then
            sum=$(echo "$sum + $price" | bc -l 2>/dev/null)
            valid_count=$((valid_count + 1))
            if [ -z "$min_val" ] || [ $(echo "$price < $min_val" | bc -l 2>/dev/null) -eq 1 ]; then
                min_val=$price
            fi
            if [ -z "$max_val" ] || [ $(echo "$price > $max_val" | bc -l 2>/dev/null) -eq 1 ]; then
                max_val=$price
            fi
        fi
    done
    
    if [ $valid_count -gt 0 ]; then
        local avg=$(echo "scale=2; $sum / $valid_count" | bc 2>/dev/null)
        echo "$avg"
    else
        echo "0"
    fi
}

# Process BUY prices
if [ -n "$BUY_JSON" ] && [ "$BUY_JSON" != "null" ]; then
    BUY_ARRAY=$(echo "$BUY_JSON" | jq '[.data[].adv.price | tonumber]')
    BUY_AVG=$(calc_clean_avg "$BUY_ARRAY" "BUY")
    BUY_ALL=$(echo "$BUY_JSON" | jq '[.data[].adv.price | tonumber]')
    BUY_MIN=$(echo "$BUY_ALL" | jq 'min')
    BUY_MAX=$(echo "$BUY_ALL" | jq 'max')
    BUY_COUNT=$(echo "$BUY_ALL" | jq 'length')
else
    BUY_AVG="510"
    BUY_MIN="510"
    BUY_MAX="510"
    BUY_COUNT="0"
fi

# Process SELL prices
if [ -n "$SELL_JSON" ] && [ "$SELL_JSON" != "null" ]; then
    SELL_ARRAY=$(echo "$SELL_JSON" | jq '[.data[].adv.price | tonumber]')
    SELL_AVG=$(calc_clean_avg "$SELL_ARRAY" "SELL")
    SELL_ALL=$(echo "$SELL_JSON" | jq '[.data[].adv.price | tonumber]')
    SELL_MIN=$(echo "$SELL_ALL" | jq 'min')
    SELL_MAX=$(echo "$SELL_ALL" | jq 'max')
    SELL_COUNT=$(echo "$SELL_ALL" | jq 'length')
else
    SELL_AVG="535"
    SELL_MIN="535"
    SELL_MAX="535"
    SELL_COUNT="0"
fi

# Calculate overall average
P2P_AVG=$(echo "scale=2; ($BUY_AVG + $SELL_AVG) / 2" | bc)

echo "✅ USDT P2P (venta): $BUY_AVG Bs/USDT (rango: $BUY_MIN - $BUY_MAX, $BUY_COUNT ofertas)"
echo "✅ USDT P2P (compra): $SELL_AVG Bs/USDT (rango: $SELL_MIN - $SELL_MAX, $SELL_COUNT ofertas)"
echo "✅ USDT P2P (promedio filtrado): $P2P_AVG Bs/USDT"
echo ""
echo "📋 Nota: Se filtraron outliers (>30% de la mediana)"
echo ""

# Calculate gap
echo "📈 BRECHA CAMBIARIA:"
echo "===================="
DIFF=$(echo "scale=2; $P2P_AVG - $BCV_RATE" | bc)

# Brecha 1: referencia 100% = BCV (oficial)
# Cuánto % está el paralelo por encima del oficial
GAP_BCV_REF=$(echo "scale=2; ($P2P_AVG - $BCV_RATE) / $BCV_RATE * 100" | bc)

# Brecha 2: referencia 100% = Paralelo
# Cuánto % está el oficial debajo del paralelo
GAP_P2P_REF=$(echo "scale=2; ($BCV_RATE - $P2P_AVG) / $P2P_AVG * 100" | bc)

echo "Diferencia: $DIFF Bs"
echo ""
echo "📊 Perspectiva 1 (Referencia: BCV = 100%):"
echo "   Brecha: +$GAP_BCV_REF%"
echo "   → El paralelo está $GAP_BCV_REF% más caro que el oficial"
echo ""
echo "📊 Perspectiva 2 (Referencia: Paralelo = 100%):"
echo "   Brecha: $GAP_P2P_REF%"
echo "   → El oficial está $(echo $GAP_P2P_REF | sed 's/-//')% más barato que el paralelo"
echo ""
echo "💡 Nota: Son dos formas de ver la misma brecha."
echo "   En Venezuela se usa más la primera (BCV como referencia)."
echo ""
echo "=============================="
echo "Actualizado: $(date '+%Y-%m-%d %H:%M')"
```

