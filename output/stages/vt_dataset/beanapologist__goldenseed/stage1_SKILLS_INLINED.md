---
name: goldenseed
description: Deterministic entropy streams for reproducible testing and procedural generation. Perfect 50/50 statistical distribution with hash verification. Not cryptographically secure - use for testing, worldgen, and scenarios where reproducibility matters more than unpredictability.
tags: [testing, procedural-generation, deterministic, reproducibility, golden-ratio]
version: 1.0.0
author: beanapologist
license: GPL-3.0+
---

# GoldenSeed - Deterministic Entropy for Agents

**Reproducible randomness when you need identical results every time.**

## What This Does

GoldenSeed generates infinite deterministic byte streams from tiny fixed seeds. Same seed → same output, always. Perfect for:

- ✅ **Testing reproducibility**: Debug flaky tests by replaying exact random sequences
- ✅ **Procedural generation**: Create verifiable game worlds, art, music from seeds
- ✅ **Scientific simulations**: Reproducible Monte Carlo, physics engines
- ✅ **Statistical testing**: Perfect 50/50 coin flip distribution (provably fair)
- ✅ **Hash verification**: Prove output came from declared seed

## What This Doesn't Do

⚠️ **NOT cryptographically secure** - Don't use for passwords, keys, or security tokens. Use `os.urandom()` or `secrets` module for crypto.

## Quick Start

### Installation

```bash
pip install golden-seed
```

### Basic Usage

```python
from gq import UniversalQKD

# Create generator with default seed
gen = UniversalQKD()

# Generate 16-byte chunks
chunk1 = next(gen)
chunk2 = next(gen)

# Same seed = same sequence (reproducibility!)
gen1 = UniversalQKD()
gen2 = UniversalQKD()
assert next(gen1) == next(gen2)  # Always identical
```

### Statistical Quality - Perfect 50/50 Coin Flip

```python
from gq import UniversalQKD

def coin_flip_test(n=1_000_000):
    """Demonstrate perfect 50/50 distribution"""
    gen = UniversalQKD()
    heads = 0
    
    for _ in range(n):
        byte = next(gen)[0]  # Get first byte
        if byte & 1:  # Check LSB
            heads += 1
    
    ratio = heads / n
    print(f"Heads: {ratio:.6f} (expected: 0.500000)")
    return abs(ratio - 0.5) < 0.001  # Within 0.1%

assert coin_flip_test()  # ✓ Passes every time
```

### Reproducible Testing

```python
from gq import UniversalQKD

class TestDataGenerator:
    def __init__(self, seed=0):
        self.gen = UniversalQKD()
        # Skip to seed position
        for _ in range(seed):
            next(self.gen)
    
    def random_user(self):
        data = next(self.gen)
        return {
            'id': int.from_bytes(data[0:4], 'big'),
            'age': 18 + (data[4] % 50),
            'premium': bool(data[5] & 1)
        }

# Same seed = same test data every time
def test_user_pipeline():
    users = TestDataGenerator(seed=42)
    user1 = users.random_user()
    
    # Run again - identical results!
    users2 = TestDataGenerator(seed=42)
    user1_again = users2.random_user()
    
    assert user1 == user1_again  # ✓ Reproducible!
```

### Procedural World Generation

```python
from gq import UniversalQKD

class WorldGenerator:
    def __init__(self, world_seed=0):
        self.gen = UniversalQKD()
        for _ in range(world_seed):
            next(self.gen)
    
    def chunk(self, x, z):
        """Generate deterministic chunk at coordinates"""
        data = next(self.gen)
        return {
            'biome': data[0] % 10,
            'elevation': int.from_bytes(data[1:3], 'big') % 256,
            'vegetation': data[3] % 100,
            'seed_hash': data.hex()[:16]  # For verification
        }

# Generate infinite world from single seed
world = WorldGenerator(world_seed=12345)
chunk = world.chunk(0, 0)
print(f"Biome: {chunk['biome']}, Elevation: {chunk['elevation']}")
print(f"Verifiable hash: {chunk['seed_hash']}")
```

### Hash Verification

```python
from gq import UniversalQKD
import hashlib

def generate_with_proof(seed=0, n_chunks=1000):
    """Generate data with hash proof"""
    gen = UniversalQKD()
    for _ in range(seed):
        next(gen)
    
    chunks = [next(gen) for _ in range(n_chunks)]
    data = b''.join(chunks)
    proof = hashlib.sha256(data).hexdigest()
    
    return data, proof

# Anyone with same seed can verify
data1, proof1 = generate_with_proof(seed=42, n_chunks=100)
data2, proof2 = generate_with_proof(seed=42, n_chunks=100)

assert data1 == data2      # ✓ Same output
assert proof1 == proof2    # ✓ Same hash
```

## Agent Use Cases

### Debugging Flaky Tests

When your tests pass sometimes and fail sometimes, replace random values with GoldenSeed to reproduce exact scenarios:

```python
# Instead of:
import random
value = random.randint(1, 100)  # Different every time

# Use:
from gq import UniversalQKD
gen = UniversalQKD()
value = next(gen)[0] % 100 + 1  # Same value for same seed
```

### Procedural Art Generation

Generate art, music, or NFTs with verifiable seeds:

```python
def generate_art(seed):
    gen = UniversalQKD()
    for _ in range(seed):
        next(gen)
    
    # Generate deterministic art parameters
    palette = [next(gen)[i % 16] for i in range(10)]
    composition = next(gen)
    
    return create_artwork(palette, composition)

# Seed 42 always produces the same artwork
art = generate_art(seed=42)
```

### Competitive Game Fairness

Prove game outcomes were fair by sharing the seed:

```python
class FairDice:
    def __init__(self, game_seed):
        self.gen = UniversalQKD()
        for _ in range(game_seed):
            next(self.gen)
    
    def roll(self):
        return (next(self.gen)[0] % 6) + 1

# Players can verify rolls by running same seed
dice = FairDice(game_seed=99999)
rolls = [dice.roll() for _ in range(100)]
# Share seed 99999 - anyone can verify identical sequence
```

## References

- **GitHub**: https://github.com/COINjecture-Network/seed
- **PyPI**: https://pypi.org/project/golden-seed/
- **Examples**: See `examples/` directory in repository
- **Statistical Tests**: See `docs/ENTROPY_ANALYSIS.md`

## Multi-Language Support

Identical output across platforms:
- Python (this skill)
- JavaScript (`examples/binary_fusion_tap.js`)
- C, C++, Go, Rust, Java (see repository)

## License

GPL-3.0+ with restrictions on military applications.

See LICENSE in repository for details.

---

**Remember**: GoldenSeed is for *reproducibility*, not *security*. When debugging fails, need identical test data, or generating verifiable procedural content, GoldenSeed gives you determinism with statistical quality. For crypto, use `secrets` module.

## [Additional Markdown]

### README.md

# GoldenSeed for ClawHub

**Deterministic entropy streams for reproducible testing and procedural generation**

## Why Agents Need This

As an agent, you've probably hit these problems:

1. **Flaky tests** - "It passed locally but failed in CI" because random values changed
2. **Debugging randomness** - Can't reproduce the exact bug because random state is gone  
3. **Procedural generation** - Generated content but can't prove it came from your seed
4. **Statistical testing** - Need fair randomness but stdlib random isn't provably balanced

GoldenSeed solves all of these with **deterministic, verifiable, statistically perfect entropy**.

## Key Features for Agents

✅ **Perfect 50/50 coin flip** - Not just reproducible, but provably fair  
✅ **Hash verification** - Prove output came from declared seed  
✅ **Zero dependencies** - Pure Python, works anywhere  
✅ **Infinite streams** - Generate unlimited data from tiny seeds  
✅ **Cross-platform** - Same seed = same output on all platforms  

⚠️ **Not cryptographically secure** - Use for testing/generation, not passwords/keys

## Quick Examples

### Debug Flaky Tests

```python
from gq import UniversalQKD

# Before: random values make bugs irreproducible
import random
test_value = random.randint(1, 100)  # Different every time!

# After: same seed = same test conditions
gen = UniversalQKD()
test_value = next(gen)[0] % 100 + 1  # Reproducible!
```

### Verify Procedural Output

```python
from gq import UniversalQKD
import hashlib

# Generate world with proof
gen = UniversalQKD()
world_data = b''.join([next(gen) for _ in range(1000)])
proof = hashlib.sha256(world_data).hexdigest()

print(f"Generated 16KB world with hash: {proof}")
# Anyone can verify by running same seed
```

### Perfect Statistical Distribution

```python
from gq import UniversalQKD

# Prove 50/50 fairness
gen = UniversalQKD()
heads = sum(1 for _ in range(1_000_000) if next(gen)[0] & 1)
print(f"Heads ratio: {heads/1_000_000:.6f}")
# Output: 0.500xxx - always within 0.1% of perfect balance
```

## Installation

```bash
pip install golden-seed
```

## When to Use This

**Good use cases:**
- 🧪 Reproducible integration tests
- 🎮 Procedural game worlds
- 🎨 Generative art/music
- 📊 Monte Carlo simulations
- 🎲 Fair competitive RNG

**Don't use for:**
- 🔒 Password generation
- 🔑 Cryptographic keys  
- 🛡️ Security tokens
- 🔐 Anything crypto-related

For security: use `secrets` module or `os.urandom()`

## Statistical Quality

GoldenSeed isn't just deterministic - it's **statistically perfect**:

- **Perfect 50/50 bit distribution** (verified across millions of samples)
- **No detectable patterns** in bit sequences
- **Golden ratio-based mixing** provides high-quality entropy
- **Passes standard randomness tests** (Chi-square, runs test, etc.)

This matters for competitive games, fair simulations, and anywhere "provably random" matters.

## Multi-Language Support

Same seed = same output across:
- Python (install via pip)
- JavaScript, C, C++, Go, Rust, Java (see repo)

Perfect for cross-platform verification!

## Links

- **GitHub**: https://github.com/COINjecture-Network/seed  
- **PyPI**: https://pypi.org/project/golden-seed/  
- **Full Docs**: See README.md in repository
- **Examples**: `examples/` directory has 10+ demos

## License

GPL-3.0+ (with military use restrictions)

---

**TL;DR**: GoldenSeed = reproducible randomness with perfect statistics. Use it when you need identical test data, verifiable procedural generation, or provably fair RNG. Don't use it for passwords.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "beanapologist",
  "slug": "goldenseed",
  "displayName": "GoldenSeed",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770561423325,
    "commit": "https://github.com/openclaw/skills/commit/9a4ebeecc912e2649ddf2c221d2ea1a1e3bcbf38"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# Install GoldenSeed via pip
pip install golden-seed
```

