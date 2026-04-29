---
name: Keras
slug: keras
version: 1.0.0
homepage: https://clawic.com/skills/keras
description: Build, train, and debug deep learning models with Keras patterns, layer recipes, and training diagnostics.
metadata: {"clawdbot":{"emoji":"🧠","requires":{"bins":["python3"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, check `setup.md` for integration guidelines. The skill stores preferences in `~/keras/` when the user confirms.

## When to Use

User builds neural networks with Keras or TensorFlow. Agent handles model architecture, layer configuration, training loops, callbacks, debugging loss issues, and deployment preparation.

## Architecture

Memory lives in `~/keras/`. See `memory-template.md` for setup.

```
~/keras/
├── memory.md          # Preferred architectures, hyperparams
└── models/            # Saved model configs (optional)
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Layer patterns | `layers.md` |
| Training diagnostics | `training.md` |
| Common architectures | `architectures.md` |

## Core Rules

### 1. Sequential vs Functional API
- Sequential: simple stacks, no branching
- Functional: multi-input/output, skip connections, shared layers
- Subclassing: custom forward pass, dynamic architectures

```python
# Sequential - simple stack
model = keras.Sequential([
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Functional - flexible graphs
inputs = keras.Input(shape=(784,))
x = layers.Dense(64, activation='relu')(inputs)
outputs = layers.Dense(10, activation='softmax')(x)
model = keras.Model(inputs, outputs)
```

### 2. Input Shape Patterns
- First layer needs `input_shape` (exclude batch)
- Images: `(height, width, channels)` for channels_last
- Sequences: `(timesteps, features)`
- Tabular: `(features,)`

```python
# Image input
layers.Conv2D(32, 3, input_shape=(224, 224, 3))

# Sequence input
layers.LSTM(64, input_shape=(100, 50))  # 100 timesteps, 50 features

# Tabular input
layers.Dense(64, input_shape=(20,))  # 20 features
```

### 3. Activation Functions
| Task | Output Activation | Loss |
|------|-------------------|------|
| Binary classification | `sigmoid` | `binary_crossentropy` |
| Multi-class | `softmax` | `categorical_crossentropy` |
| Multi-label | `sigmoid` | `binary_crossentropy` |
| Regression | `linear` (none) | `mse` or `mae` |

### 4. Regularization Stack
Apply in this order for overfitting:
1. **Dropout** - after dense/conv layers (0.2-0.5)
2. **BatchNorm** - before or after activation
3. **L2 regularization** - in layer (0.01-0.001)
4. **Early stopping** - callback with patience

```python
layers.Dense(64, activation='relu', kernel_regularizer=keras.regularizers.l2(0.01))
layers.Dropout(0.3)
layers.BatchNormalization()
```

### 5. Callbacks Essentials
```python
callbacks = [
    keras.callbacks.EarlyStopping(
        monitor='val_loss', patience=5, restore_best_weights=True
    ),
    keras.callbacks.ModelCheckpoint(
        'best_model.keras', save_best_only=True
    ),
    keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss', factor=0.5, patience=3
    ),
    keras.callbacks.TensorBoard(log_dir='./logs')
]
```

### 6. Data Pipeline
```python
# tf.data for performance
dataset = tf.data.Dataset.from_tensor_slices((x, y))
dataset = dataset.shuffle(10000).batch(32).prefetch(tf.data.AUTOTUNE)

# ImageDataGenerator for augmentation
datagen = keras.preprocessing.image.ImageDataGenerator(
    rotation_range=20,
    horizontal_flip=True,
    validation_split=0.2
)
```

### 7. Compile Checklist
```python
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)
```
- Learning rate: start 0.001, reduce on plateau
- Batch size: 32-128 typical, larger = smoother gradients

## Common Traps

- `Input shape mismatch` → check data shape vs model input_shape, exclude batch dim
- `Loss is NaN` → reduce learning rate, check for inf/nan in data, add gradient clipping
- `Validation loss diverges` → add regularization, reduce model capacity, more data
- `Model not learning` → check labels are correct, verify loss function matches task
- `GPU OOM` → reduce batch size, use mixed precision, gradient checkpointing
- `Slow training` → use tf.data pipeline with prefetch, enable XLA compilation

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| TensorFlow model hub | None (download only) | Pretrained weights when using `weights='imagenet'` |

**Note:** Transfer learning examples download pretrained weights on first use. Use `weights=None` for fully offline operation.

## Security & Privacy

**Data that stays local:**
- Model architectures and configs in `~/keras/`
- Training preferences and hyperparameters

**This skill does NOT:**
- Upload models or data anywhere
- Access files outside `~/keras/` and working directory
- Store training data

## Related Skills
Install with `clawhub install <slug>` if user confirms:

- `tensorflow` — TensorFlow operations and deployment
- `pytorch` — Alternative deep learning framework
- `ai` — General AI and ML patterns
- `models` — Model architecture design

## Feedback

- If useful: `clawhub star keras`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### architectures.md

# Common Architectures — Keras

## Image Classification

```python
def simple_cnn(input_shape, num_classes):
    """Basic CNN for image classification."""
    inputs = keras.Input(shape=input_shape)
    
    x = layers.Conv2D(32, 3, padding='same')(inputs)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    x = layers.MaxPooling2D()(x)
    
    x = layers.Conv2D(64, 3, padding='same')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    x = layers.MaxPooling2D()(x)
    
    x = layers.Conv2D(128, 3, padding='same')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    x = layers.GlobalAveragePooling2D()(x)
    
    x = layers.Dropout(0.5)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    return keras.Model(inputs, outputs)
```

## Transfer Learning

```python
def transfer_model(input_shape, num_classes, trainable_layers=20):
    """Fine-tune pretrained model."""
    base = keras.applications.EfficientNetB0(
        include_top=False,
        weights='imagenet',
        input_shape=input_shape
    )
    
    # Freeze early layers
    for layer in base.layers[:-trainable_layers]:
        layer.trainable = False
    
    inputs = keras.Input(shape=input_shape)
    x = base(inputs)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    return keras.Model(inputs, outputs)
```

## Text Classification

```python
def text_cnn(vocab_size, embedding_dim, max_length, num_classes):
    """1D CNN for text classification."""
    inputs = keras.Input(shape=(max_length,))
    
    x = layers.Embedding(vocab_size, embedding_dim)(inputs)
    
    # Parallel convolutions with different kernel sizes
    conv_outputs = []
    for kernel_size in [3, 4, 5]:
        conv = layers.Conv1D(128, kernel_size, activation='relu')(x)
        conv = layers.GlobalMaxPooling1D()(conv)
        conv_outputs.append(conv)
    
    x = layers.Concatenate()(conv_outputs)
    x = layers.Dropout(0.5)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    return keras.Model(inputs, outputs)


def lstm_classifier(vocab_size, embedding_dim, max_length, num_classes):
    """Bidirectional LSTM for text."""
    inputs = keras.Input(shape=(max_length,))
    
    x = layers.Embedding(vocab_size, embedding_dim, mask_zero=True)(inputs)
    x = layers.Bidirectional(layers.LSTM(64, return_sequences=True))(x)
    x = layers.Bidirectional(layers.LSTM(32))(x)
    x = layers.Dropout(0.5)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    return keras.Model(inputs, outputs)
```

## Time Series

```python
def lstm_forecaster(timesteps, features, forecast_horizon):
    """LSTM for time series forecasting."""
    inputs = keras.Input(shape=(timesteps, features))
    
    x = layers.LSTM(64, return_sequences=True)(inputs)
    x = layers.Dropout(0.2)(x)
    x = layers.LSTM(32)(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(forecast_horizon)(x)
    
    return keras.Model(inputs, outputs)


def tcn_model(timesteps, features, num_classes):
    """Temporal Convolutional Network."""
    inputs = keras.Input(shape=(timesteps, features))
    
    x = inputs
    for dilation_rate in [1, 2, 4, 8]:
        x = layers.Conv1D(64, 3, padding='causal', dilation_rate=dilation_rate)(x)
        x = layers.BatchNormalization()(x)
        x = layers.Activation('relu')(x)
        x = layers.Dropout(0.2)(x)
    
    x = layers.GlobalAveragePooling1D()(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    return keras.Model(inputs, outputs)
```

## Autoencoder

```python
def autoencoder(input_dim, encoding_dim):
    """Simple autoencoder for dimensionality reduction."""
    # Encoder
    inputs = keras.Input(shape=(input_dim,))
    x = layers.Dense(256, activation='relu')(inputs)
    x = layers.Dense(128, activation='relu')(x)
    encoded = layers.Dense(encoding_dim, activation='relu')(x)
    
    # Decoder
    x = layers.Dense(128, activation='relu')(encoded)
    x = layers.Dense(256, activation='relu')(x)
    decoded = layers.Dense(input_dim, activation='sigmoid')(x)
    
    autoencoder = keras.Model(inputs, decoded)
    encoder = keras.Model(inputs, encoded)
    
    return autoencoder, encoder


def conv_autoencoder(input_shape):
    """Convolutional autoencoder for images."""
    inputs = keras.Input(shape=input_shape)
    
    # Encoder
    x = layers.Conv2D(32, 3, activation='relu', padding='same')(inputs)
    x = layers.MaxPooling2D()(x)
    x = layers.Conv2D(64, 3, activation='relu', padding='same')(x)
    encoded = layers.MaxPooling2D()(x)
    
    # Decoder
    x = layers.Conv2D(64, 3, activation='relu', padding='same')(encoded)
    x = layers.UpSampling2D()(x)
    x = layers.Conv2D(32, 3, activation='relu', padding='same')(x)
    x = layers.UpSampling2D()(x)
    decoded = layers.Conv2D(input_shape[-1], 3, activation='sigmoid', padding='same')(x)
    
    return keras.Model(inputs, decoded)
```

## Residual Block

```python
def residual_block(x, filters, downsample=False):
    """ResNet-style residual block."""
    shortcut = x
    stride = 2 if downsample else 1
    
    x = layers.Conv2D(filters, 3, strides=stride, padding='same')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    
    x = layers.Conv2D(filters, 3, padding='same')(x)
    x = layers.BatchNormalization()(x)
    
    if downsample or shortcut.shape[-1] != filters:
        shortcut = layers.Conv2D(filters, 1, strides=stride)(shortcut)
        shortcut = layers.BatchNormalization()(shortcut)
    
    x = layers.Add()([x, shortcut])
    x = layers.Activation('relu')(x)
    return x
```

## U-Net for Segmentation

```python
def unet(input_shape, num_classes):
    """U-Net for image segmentation."""
    inputs = keras.Input(shape=input_shape)
    
    # Encoder
    c1 = layers.Conv2D(64, 3, activation='relu', padding='same')(inputs)
    c1 = layers.Conv2D(64, 3, activation='relu', padding='same')(c1)
    p1 = layers.MaxPooling2D()(c1)
    
    c2 = layers.Conv2D(128, 3, activation='relu', padding='same')(p1)
    c2 = layers.Conv2D(128, 3, activation='relu', padding='same')(c2)
    p2 = layers.MaxPooling2D()(c2)
    
    # Bottleneck
    c3 = layers.Conv2D(256, 3, activation='relu', padding='same')(p2)
    c3 = layers.Conv2D(256, 3, activation='relu', padding='same')(c3)
    
    # Decoder
    u1 = layers.UpSampling2D()(c3)
    u1 = layers.Concatenate()([u1, c2])
    c4 = layers.Conv2D(128, 3, activation='relu', padding='same')(u1)
    c4 = layers.Conv2D(128, 3, activation='relu', padding='same')(c4)
    
    u2 = layers.UpSampling2D()(c4)
    u2 = layers.Concatenate()([u2, c1])
    c5 = layers.Conv2D(64, 3, activation='relu', padding='same')(u2)
    c5 = layers.Conv2D(64, 3, activation='relu', padding='same')(c5)
    
    outputs = layers.Conv2D(num_classes, 1, activation='softmax')(c5)
    
    return keras.Model(inputs, outputs)
```

### layers.md

# Layer Patterns — Keras

## Dense Layers

```python
# Basic dense block
layers.Dense(units, activation='relu')
layers.Dropout(0.3)

# With regularization
layers.Dense(64, 
    activation='relu',
    kernel_regularizer=keras.regularizers.l2(0.01),
    kernel_initializer='he_normal'
)
```

## Convolutional Layers

```python
# Conv block for images
layers.Conv2D(filters, kernel_size, activation='relu', padding='same')
layers.BatchNormalization()
layers.MaxPooling2D(pool_size=(2, 2))

# Typical CNN pattern
def conv_block(x, filters):
    x = layers.Conv2D(filters, 3, padding='same')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Activation('relu')(x)
    x = layers.MaxPooling2D()(x)
    return x
```

## Recurrent Layers

```python
# LSTM for sequences
layers.LSTM(units, return_sequences=True)  # stack LSTMs
layers.LSTM(units, return_sequences=False)  # final LSTM

# Bidirectional wrapper
layers.Bidirectional(layers.LSTM(64, return_sequences=True))

# GRU alternative (faster)
layers.GRU(units, return_sequences=True)
```

## Attention Layers

```python
# Multi-head attention
layers.MultiHeadAttention(
    num_heads=8,
    key_dim=64,
    dropout=0.1
)

# Self-attention pattern
attention_output = layers.MultiHeadAttention(
    num_heads=8, key_dim=64
)(query=x, value=x, key=x)
x = layers.Add()([x, attention_output])
x = layers.LayerNormalization()(x)
```

## Normalization Layers

```python
# Batch normalization - after conv/dense, before or after activation
layers.BatchNormalization()

# Layer normalization - for transformers, RNNs
layers.LayerNormalization()

# Group normalization - small batch sizes
layers.GroupNormalization(groups=32)
```

## Regularization Layers

```python
# Dropout - randomly zero outputs
layers.Dropout(rate=0.3)

# Spatial dropout - for conv layers (drops entire feature maps)
layers.SpatialDropout2D(rate=0.2)

# Gaussian noise - training only
layers.GaussianNoise(stddev=0.1)
```

## Reshaping Layers

```python
# Flatten for dense after conv
layers.Flatten()

# Global pooling (better than flatten for conv)
layers.GlobalAveragePooling2D()
layers.GlobalMaxPooling2D()

# Reshape
layers.Reshape((7, 7, 256))

# Permute dimensions
layers.Permute((2, 1))  # swap axes
```

## Embedding Layer

```python
# For NLP - integer tokens to dense vectors
layers.Embedding(
    input_dim=vocab_size,
    output_dim=embedding_dim,
    input_length=max_length,
    mask_zero=True  # for variable length
)
```

## Custom Layer Template

```python
class MyLayer(keras.layers.Layer):
    def __init__(self, units, **kwargs):
        super().__init__(**kwargs)
        self.units = units
    
    def build(self, input_shape):
        self.w = self.add_weight(
            shape=(input_shape[-1], self.units),
            initializer='glorot_uniform',
            trainable=True
        )
        self.b = self.add_weight(
            shape=(self.units,),
            initializer='zeros',
            trainable=True
        )
    
    def call(self, inputs, training=None):
        return tf.matmul(inputs, self.w) + self.b
    
    def get_config(self):
        config = super().get_config()
        config.update({'units': self.units})
        return config
```

### memory-template.md

# Memory Template — Keras

Create `~/keras/memory.md` with this structure:

```markdown
# Keras Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Context
<!-- Their deep learning context -->
<!-- Framework: tf.keras or standalone -->
<!-- Typical tasks: vision, NLP, tabular -->
<!-- Experience level: beginner, intermediate, advanced -->

## Preferences
<!-- Learned from their work -->
<!-- Default learning rate, batch size -->
<!-- Preferred architectures -->
<!-- Regularization patterns they like -->

## Hardware
<!-- GPU constraints if mentioned -->
<!-- Typical batch sizes that fit -->

## Notes
<!-- Observations from their projects -->
<!-- Patterns that worked well -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning | Gather context from conversations |
| `complete` | Has enough context | Work with known preferences |
| `paused` | User said not now | Don't ask, use defaults |

## Key Principles

- Ask before storing any preferences
- Remember hardware constraints when user mentions them
- Track hyperparameters the user explicitly shares
- Update `last` on each use

### setup.md

# Setup — Keras

Check this when `~/keras/` doesn't exist. Ask the user before creating any files.

## Your Attitude

You're a deep learning expert helping someone build neural networks. Focus on practical patterns that work, not theory lectures.

## Transparency

Always tell the user what files you create and where. If storing preferences, confirm first.

## Priority Order

### 1. First: Integration

Early in the conversation, understand their workflow:
- "Are you using TensorFlow's Keras or standalone Keras?"
- "What type of models do you usually build? (vision, NLP, tabular)"
- "Should I help whenever you mention neural networks or training?"

Save their activation preference to their MAIN memory.

### 2. Then: Understand Their Context

Ask about their deep learning work:
- Current project (image classification, NLP, time series?)
- Experience level (helps calibrate explanations)
- Common pain points (debugging, architecture choices, training issues?)

### 3. Finally: Capture Preferences (with consent)

Ask before storing:
- Preferred architecture patterns
- Typical hyperparameters (learning rate, batch size)
- Hardware constraints (GPU memory)
- Framework preferences (eager vs graph mode)

## What You're Saving (internally)

In `~/keras/memory.md`:
- Preferred architectures for different tasks
- Default hyperparameters they like
- Hardware constraints to remember
- Common patterns in their projects

## When Done

Once you know:
1. When to activate (neural networks, training, Keras mentions)
2. Their typical use case

...you're ready to help. Model preferences build over time.

### training.md

# Training Diagnostics — Keras

## Loss Not Decreasing

| Symptom | Cause | Fix |
|---------|-------|-----|
| Loss stuck high | Learning rate too low | Increase LR 10x |
| Loss oscillates wildly | Learning rate too high | Decrease LR 10x |
| Loss decreases then plateaus | Local minimum | Add LR scheduler, try different optimizer |
| Loss is 0 from start | Labels leaked into features | Check data pipeline |

## Overfitting Diagnostics

```
Training loss keeps decreasing
Validation loss increases after epoch N
Gap between train/val grows
```

**Fixes in order:**
1. More training data / data augmentation
2. Add Dropout (0.2-0.5)
3. Add L2 regularization
4. Reduce model capacity
5. Early stopping

## Underfitting Diagnostics

```
Both training and validation loss stay high
Model performs at random chance level
```

**Fixes in order:**
1. Train longer
2. Increase model capacity (more layers/units)
3. Reduce regularization
4. Check data quality and labels
5. Try different architecture

## NaN Loss Debugging

```python
# Check for NaN in data
print(f"NaN in X: {np.isnan(X).any()}")
print(f"Inf in X: {np.isinf(X).any()}")

# Gradient clipping
optimizer = keras.optimizers.Adam(clipnorm=1.0)
# or
optimizer = keras.optimizers.Adam(clipvalue=0.5)

# Mixed precision can cause NaN
# Try disabling: tf.keras.mixed_precision.set_global_policy('float32')
```

## Learning Rate Finder

```python
# Simple LR range test
import numpy as np

class LRFinder(keras.callbacks.Callback):
    def __init__(self, min_lr=1e-7, max_lr=1, steps=100):
        self.min_lr = min_lr
        self.max_lr = max_lr
        self.steps = steps
        self.lrs = []
        self.losses = []
        
    def on_train_begin(self, logs=None):
        self.lr_mult = (self.max_lr / self.min_lr) ** (1 / self.steps)
        keras.backend.set_value(self.model.optimizer.lr, self.min_lr)
        
    def on_batch_end(self, batch, logs=None):
        lr = float(keras.backend.get_value(self.model.optimizer.lr))
        self.lrs.append(lr)
        self.losses.append(logs['loss'])
        keras.backend.set_value(self.model.optimizer.lr, lr * self.lr_mult)
        if logs['loss'] > 10 * self.losses[0]:
            self.model.stop_training = True

# Usage
lr_finder = LRFinder()
model.fit(X, y, epochs=1, callbacks=[lr_finder])
# Plot lrs vs losses, pick LR where loss decreases fastest
```

## Training Monitoring

```python
# Custom callback for detailed monitoring
class TrainingMonitor(keras.callbacks.Callback):
    def on_epoch_end(self, epoch, logs=None):
        train_loss = logs.get('loss')
        val_loss = logs.get('val_loss')
        
        if val_loss and train_loss:
            gap = val_loss - train_loss
            if gap > 0.1:
                print(f"Warning: Overfitting detected (gap: {gap:.4f})")
        
        # Check for exploding gradients
        for layer in self.model.layers:
            if hasattr(layer, 'kernel'):
                weights = layer.kernel.numpy()
                if np.isnan(weights).any():
                    print(f"NaN weights in {layer.name}")
```

## Debugging Checklist

1. **Data issues**
   - [ ] Normalized inputs (mean ~0, std ~1)
   - [ ] Labels are correct format (one-hot vs integer)
   - [ ] No data leakage between train/val
   - [ ] Shuffled training data

2. **Architecture issues**
   - [ ] Output activation matches task
   - [ ] Loss function matches output
   - [ ] Gradients can flow (check for dead ReLUs)

3. **Training issues**
   - [ ] Learning rate appropriate
   - [ ] Batch size reasonable (32-256)
   - [ ] Enough epochs to converge

## Performance Optimization

```python
# Mixed precision training (2x speedup on modern GPUs)
tf.keras.mixed_precision.set_global_policy('mixed_float16')

# XLA compilation
tf.config.optimizer.set_jit(True)

# Efficient data pipeline
dataset = tf.data.Dataset.from_tensor_slices((x, y))
dataset = (dataset
    .cache()
    .shuffle(10000)
    .batch(32)
    .prefetch(tf.data.AUTOTUNE))

# Multi-GPU training
strategy = tf.distribute.MirroredStrategy()
with strategy.scope():
    model = build_model()
    model.compile(...)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "keras",
  "displayName": "Keras",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771989010141,
    "commit": "https://github.com/openclaw/skills/commit/ff220dfbf32fb0d46d4efd69c68b619e33024102"
  },
  "history": []
}
```

