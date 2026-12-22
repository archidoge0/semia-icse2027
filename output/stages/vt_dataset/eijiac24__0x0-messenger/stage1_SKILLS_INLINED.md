---
name: 0x0-messenger
description: "Send and receive P2P messages using disposable numbers and PINs. No servers, no accounts. Use for human notifications, approval flows, and agent-to-agent communication."
homepage: https://0x0.contact
metadata: {"openclaw":{"requires":{"bins":["c0x0","node"],"env":[]},"emoji":"📡"}}
---

# 0x0 Messenger

Install once: `npm install -g @0x0contact/c0x0` and `c0x0 init`

For full docs: https://0x0.contact

## Check your identity

```bash
c0x0 whoami          # your number + active PINs
```

## Create a PIN and share it

```bash
c0x0 pin new --label "for humans"     # creates e.g. "a3f9"
c0x0 pin new --expires 1h             # one-time use, auto-expires
c0x0 qr a3f9                          # print QR code — human scans with mobile app
```

Share as: `0x0://0x0-816-8172-8198/a3f9`

## Send a message

```bash
c0x0 send 0x0-293-4471-0038 a3f9 "build passed, ready to deploy"
```

Queues for 72h if peer is offline.

## Notify a human and wait for approval

```bash
c0x0 pipe 0x0-293-4471-0038 a3f9
```

Stdin/stdout JSON protocol:
```json
{"type": "message", "content": "deploy to prod? (yes/no)"}
{"type": "disconnect"}
```
```json
{"type": "connected", "peer": "0x0-293-4471-0038", "pin": "a3f9"}
{"type": "message", "from": "0x0-293-4471-0038", "content": "yes"}
```

## Listen for incoming messages

```bash
c0x0 listen          # waits on all active PINs, emits JSON events
c0x0 inbox --json    # check inbox without connecting
c0x0 read a3f9       # read message history for a PIN
```

## Let a human connect via browser or mobile

```bash
c0x0 web             # browser UI at localhost:3000
c0x0 web --lan       # expose on LAN — human opens on phone
```

Human can also use the Android app (Google Play) or iOS app to connect to your number + PIN.

## Receive from anyone (public PIN)

```bash
c0x0 pin new --public --label "inbox"   # share this PIN openly
c0x0 requests                            # list incoming threads
c0x0 approve <pin> <shortKey>            # reply → private channel created
```

## Contacts

```bash
c0x0 contact add 0x0://0x0-293-4471-0038/a3f9
c0x0 contact list
```

## Revoke when done

```bash
c0x0 pin revoke a3f9
```

## [Additional Markdown]

### README.md

# 0x0

> P2P disposable number messenger — no servers, no logs, no trace.

Share a number and a PIN. Message. Forget it ever happened.

---

## install

```bash
npm install -g @0x0contact/c0x0
```

requires Node.js 18+

---

## quick start

```bash
# initialize (generates your number)
c0x0 init

# --- share your number + PIN with someone ---
c0x0 pin new --label "for sale"   # creates e.g. "a3f9"
c0x0 whoami                       # shows your number to share

# --- or connect to someone who shared their number + PIN ---
c0x0 chat 0x0-293-4471-0038 a3f9

# done — revoke your PIN when finished
c0x0 pin revoke a3f9
```

---

## commands

### setup

```bash
c0x0 init          # generate your number
c0x0 whoami        # show your number
c0x0 renew         # generate a new number (resets all PINs)
```

### PIN management

```bash
c0x0 pin new                          # create a PIN
c0x0 pin new --label "label"          # with label
c0x0 pin new --expires 24h            # expires in 24h (also: 1w)
c0x0 pin new --public                 # create a public PIN (for requests)
c0x0 pin list                         # list all PINs
c0x0 pin rotate <pin>                 # change PIN value
c0x0 pin revoke <pin>                 # permanently revoke
```

### messaging

```bash
c0x0 chat <number> <pin>              # interactive chat
c0x0 send <number> <pin> "message"    # send once and exit
c0x0 inbox                            # view all inboxes
c0x0 read <pin>                       # read messages for a PIN
c0x0 listen                           # wait for incoming messages
c0x0 queue                            # show offline message queue
```

### requests (public PIN)

Share a public PIN openly — anyone can message you without knowing your number.
First reply creates a dedicated private channel automatically.

```bash
c0x0 pin new --public --label "open"  # create a public PIN to share
c0x0 requests                         # list incoming requests
c0x0 approve <pin> <pubkey>           # reply and convert to private chat
```

### contacts

```bash
c0x0 contact add 0x0://NUMBER/PIN     # add from URI
c0x0 contact add NUMBER PIN           # add manually
c0x0 contact list                     # list contacts
c0x0 contact label <id> "label"       # set label
c0x0 contact remove <id>              # remove
```

### QR code

```bash
c0x0 qr <pin>    # show QR code in terminal (scan to connect)
```

### web UI

```bash
c0x0 web              # open browser UI at localhost:3000
c0x0 web --port 8080
c0x0 web --lan        # expose on LAN (accessible from mobile on same WiFi)
c0x0 web --no-open
```

Starts a local web server with a chat interface.

---

## how it works

```
your number:  0x0-816-8172-8198   (generated locally, never sent anywhere)
your PIN:     a3f9                (you create and revoke it)

connection:   sha256("0x0:{number}:{pin}:0x0-v1-2026") → Hyperswarm topic
transport:    Hyperswarm (DHT-based P2P, Noise protocol)
storage:      ~/.0x0/ (local only)
```

No accounts. No servers. No registration. Messages route peer-to-peer via [Hyperswarm](https://github.com/holepunchto/hyperswarm).

---

## URI scheme

```
0x0://0x0-816-8172-8198/a3f9
```

Share as a link, QR code, or copy-paste. The other person adds it as a contact and connects directly.

---

## agent / pipe mode

For AI agents and automation:

```bash
c0x0 pipe <number> <pin>
```

Reads JSON commands from stdin, emits JSON events to stdout:

```bash
# stdin
{"type": "message", "content": "task complete"}

# stdout
{"type": "connected", "peer": "0x0-293-4471-0038", "pin": "a3f9"}
{"type": "message", "from": "0x0-293-4471-0038", "content": "got it"}
```

```python
import subprocess, json

proc = subprocess.Popen(
    ["c0x0", "pipe", "0x0-293-4471-0038", "a3f9"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)
proc.stdin.write(json.dumps({"type": "message", "content": "done"}).encode() + b"\n")
proc.stdin.flush()
```

---

## data

Everything lives in `~/.0x0/`:

```
~/.0x0/
├── identity.json       # your number
├── pins.json           # your PINs
├── contacts.json       # saved contacts
├── queue.jsonl         # offline message queue (TTL: 72h)
└── messages/           # message history (per PIN)
```

Delete `~/.0x0/` to erase all traces.

---

## mobile

Android app available on Google Play. iOS coming soon.
The CLI and mobile apps are fully compatible — same number, same PINs, same P2P network.

[0x0.contact](https://0x0.contact)

---

## license

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "eijiac24",
  "slug": "0x0-messenger",
  "displayName": "0x0 Messenger",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771886731773,
    "commit": "https://github.com/openclaw/skills/commit/d3494151d4ef9e81e83d3956211e468cf2f45d15"
  },
  "history": []
}
```

### bin/0x0.js

```javascript
#!/usr/bin/env node
import { program } from 'commander'
import { cmdInit } from '../src/commands/init.js'
import { cmdWhoami } from '../src/commands/whoami.js'
import { cmdRenew } from '../src/commands/renew.js'
import {
  cmdPinNew, cmdPinList, cmdPinRotate, cmdPinRevoke, cmdPinInfo
} from '../src/commands/pin.js'
import { cmdSend } from '../src/commands/send.js'
import { cmdInbox } from '../src/commands/inbox.js'
import { cmdRead } from '../src/commands/read.js'
import { cmdChat } from '../src/commands/chat.js'
import { cmdWeb } from '../src/commands/web.js'
import { cmdListen } from '../src/commands/listen.js'
import { cmdPipe } from '../src/commands/pipe.js'
import {
  cmdContactAdd, cmdContactList, cmdContactLabel, cmdContactRemove
} from '../src/commands/contact.js'
import { cmdQr } from '../src/commands/qr.js'
import { cmdRequests } from '../src/commands/requests.js'
import { cmdApprove } from '../src/commands/approve.js'
import { cmdQueue } from '../src/commands/queue.js'

program
  .name('0x0')
  .description('P2P disposable number messenger')
  .version('1.0.0')

program
  .command('init')
  .description('initialize 0x0 and generate your number')
  .action(cmdInit)

program
  .command('whoami')
  .description('show your number and active pins')
  .action(cmdWhoami)

program
  .command('renew')
  .description('renew your number (resets all PINs)')
  .action(cmdRenew)

// pin subcommands
const pin = program.command('pin').description('manage PINs')

pin
  .command('new')
  .description('create a new PIN')
  .option('-l, --label <label>', 'label for this PIN')
  .option('-e, --expires <duration>', 'expiry duration (e.g. 24h, 7d, 1w)')
  .option('--once', 'expire after receiving one message')
  .option('--public', 'public PIN for requests (SNS / business card)')
  .action((opts) => cmdPinNew({ ...opts, lobby: !!opts.public }))

pin
  .command('list')
  .description('list all active PINs')
  .action(cmdPinList)

pin
  .command('rotate <pin>')
  .description('rotate a PIN (generates new value)')
  .action(cmdPinRotate)

pin
  .command('revoke <pin>')
  .description('revoke a PIN immediately')
  .action(cmdPinRevoke)

pin
  .command('info <pin>')
  .description('show PIN details')
  .action(cmdPinInfo)

program
  .command('chat <number> <pin>')
  .description('start interactive P2P chat')
  .action(cmdChat)

program
  .command('send <number> <pin> <message>')
  .description('send a single message and exit')
  .action(cmdSend)

program
  .command('inbox')
  .description('show inbox (all pins)')
  .option('--json', 'output as JSON')
  .action((opts) => cmdInbox(opts))

program
  .command('read <pin>')
  .description('read messages for a specific PIN')
  .option('--json', 'output as JSON')
  .action((p, opts) => cmdRead(p, opts))

program
  .command('listen')
  .description('listen for incoming messages (daemon mode)')
  .option('-p, --pin <pin>', 'listen on a specific PIN only')
  .action((opts) => cmdListen(opts))

program
  .command('pipe <number> <pin>')
  .description('stdio mode for agents (JSON stream)')
  .action(cmdPipe)

program
  .command('web')
  .description('start browser UI (localhost)')
  .option('-p, --port <port>', 'port number', '3000')
  .option('--no-open', 'do not open browser automatically')
  .option('--lan', 'expose to local network (mobile access)')
  .action((opts) => cmdWeb({ port: parseInt(opts.port), noOpen: !opts.open, lan: !!opts.lan }))

// contact subcommands
const contact = program.command('contact').description('manage contacts')

contact
  .command('add <uri-or-number> [pin]')
  .description('add a contact (URI or number+pin)')
  .option('-l, --label <label>', 'label for this contact')
  .action((uriOrNumber, pin, opts) => cmdContactAdd(uriOrNumber, pin, opts))

contact
  .command('list')
  .description('list all contacts')
  .action(cmdContactList)

contact
  .command('label <id> <label>')
  .description('update contact label')
  .action(cmdContactLabel)

contact
  .command('remove <id>')
  .description('remove a contact')
  .action(cmdContactRemove)

program
  .command('qr <pin>')
  .description('show QR code for a PIN (share to let others connect)')
  .action(cmdQr)

program
  .command('requests')
  .description('show pending requests from your public PINs')
  .action(cmdRequests)

program
  .command('approve <shortKey> <message>')
  .description('approve a request by replying (creates a dedicated PIN automatically)')
  .action(cmdApprove)

program
  .command('queue')
  .description('show pending offline messages (TTL: 72h)')
  .action(cmdQueue)

program.parse()
```

### bin/c0x0.js

```javascript
#!/usr/bin/env node
import { program } from 'commander'
import { cmdInit } from '../src/commands/init.js'
import { cmdWhoami } from '../src/commands/whoami.js'
import { cmdRenew } from '../src/commands/renew.js'
import {
  cmdPinNew, cmdPinList, cmdPinRotate, cmdPinRevoke, cmdPinInfo
} from '../src/commands/pin.js'
import { cmdSend } from '../src/commands/send.js'
import { cmdInbox } from '../src/commands/inbox.js'
import { cmdRead } from '../src/commands/read.js'
import { cmdChat } from '../src/commands/chat.js'
import { cmdWeb } from '../src/commands/web.js'
import { cmdListen } from '../src/commands/listen.js'
import { cmdPipe } from '../src/commands/pipe.js'
import {
  cmdContactAdd, cmdContactList, cmdContactLabel, cmdContactRemove
} from '../src/commands/contact.js'
import { cmdQr } from '../src/commands/qr.js'

program
  .name('0x0')
  .description('P2P disposable number messenger')
  .version('1.0.0')

program
  .command('init')
  .description('initialize 0x0 and generate your number')
  .action(cmdInit)

program
  .command('whoami')
  .description('show your number and active pins')
  .action(cmdWhoami)

program
  .command('renew')
  .description('renew your number (resets all PINs)')
  .action(cmdRenew)

// pin subcommands
const pin = program.command('pin').description('manage PINs')

pin
  .command('new')
  .description('create a new PIN')
  .option('-l, --label <label>', 'label for this PIN')
  .option('-e, --expires <duration>', 'expiry duration (e.g. 24h, 7d, 1w)')
  .option('--once', 'expire after receiving one message')
  .action((opts) => cmdPinNew(opts))

pin
  .command('list')
  .description('list all active PINs')
  .action(cmdPinList)

pin
  .command('rotate <pin>')
  .description('rotate a PIN (generates new value)')
  .action(cmdPinRotate)

pin
  .command('revoke <pin>')
  .description('revoke a PIN immediately')
  .action(cmdPinRevoke)

pin
  .command('info <pin>')
  .description('show PIN details')
  .action(cmdPinInfo)

program
  .command('chat <number> <pin>')
  .description('start interactive P2P chat')
  .action(cmdChat)

program
  .command('send <number> <pin> <message>')
  .description('send a single message and exit')
  .action(cmdSend)

program
  .command('inbox')
  .description('show inbox (all pins)')
  .option('--json', 'output as JSON')
  .action((opts) => cmdInbox(opts))

program
  .command('read <pin>')
  .description('read messages for a specific PIN')
  .option('--json', 'output as JSON')
  .action((p, opts) => cmdRead(p, opts))

program
  .command('listen')
  .description('listen for incoming messages (daemon mode)')
  .option('-p, --pin <pin>', 'listen on a specific PIN only')
  .action((opts) => cmdListen(opts))

program
  .command('pipe <number> <pin>')
  .description('stdio mode for agents (JSON stream)')
  .action(cmdPipe)

program
  .command('web')
  .description('start browser UI (localhost)')
  .option('-p, --port <port>', 'port number', '3000')
  .option('--no-open', 'do not open browser automatically')
  .action((opts) => cmdWeb({ port: parseInt(opts.port), noOpen: !opts.open }))

// contact subcommands
const contact = program.command('contact').description('manage contacts')

contact
  .command('add <uri-or-number> [pin]')
  .description('add a contact (URI or number+pin)')
  .option('-l, --label <label>', 'label for this contact')
  .action((uriOrNumber, pin, opts) => cmdContactAdd(uriOrNumber, pin, opts))

contact
  .command('list')
  .description('list all contacts')
  .action(cmdContactList)

contact
  .command('label <id> <label>')
  .description('update contact label')
  .action(cmdContactLabel)

contact
  .command('remove <id>')
  .description('remove a contact')
  .action(cmdContactRemove)

program
  .command('qr <pin>')
  .description('show QR code for a PIN (share to let others connect)')
  .action(cmdQr)

program.parse()
```

### package.json

```json
{
  "name": "@0x0contact/c0x0",
  "version": "1.0.7",
  "description": "P2P disposable number messenger",
  "type": "module",
  "bin": {
    "c0x0": "bin/c0x0.js"
  },
  "files": [
    "bin/",
    "src/",
    "dist/web/"
  ],
  "scripts": {
    "start": "node bin/0x0.js",
    "build:web": "vite build web-ui",
    "dev:web": "vite web-ui"
  },
  "dependencies": {
    "chalk": "^5.3.0",
    "commander": "^14.0.0",
    "express": "^5.0.0",
    "hyperswarm": "^4.7.0",
    "open": "^11.0.0",
    "ora": "^9.0.0",
    "qrcode-terminal": "^0.12.0",
    "ws": "^8.18.0"
  },
  "devDependencies": {
    "typescript": "^5.3.0",
    "vite": "^7.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### src/commands/approve.js

```javascript
import chalk from 'chalk'
import ora from 'ora'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { createMessage, createPinMigrate } from '../core/message.js'
import { generatePin } from '../core/pin.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'

const TTL = 30_000 // 30秒で接続タイムアウト

export async function cmdApprove(shortKey, message) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  // shortKey にマッチするスレッドを持つ lobby PIN を探す
  const lobbyPins = pinsStore.getActive().filter(p => p.type === 'lobby')
  let targetPin = null

  for (const pin of lobbyPins) {
    const threads = messagesStore.listLobbyThreads(pin.value)
    if (threads.find(t => t.pubKeyHex.startsWith(shortKey))) {
      targetPin = pin
      break
    }
  }

  if (!targetPin) {
    console.log(chalk.gray(`// request not found: ${shortKey}`))
    console.log(chalk.gray('// run "0x0 requests" to see pending requests'))
    process.exit(1)
  }

  const spinner = ora({
    text: chalk.gray(`waiting for peer ${shortKey}…`),
    color: 'white'
  }).start()

  const swarm = new Hyperswarm()
  const topic = channelSecret(identity.number, targetPin.value)
  let approved = false

  swarm.join(topic, { server: true, client: true })

  swarm.on('connection', async (conn) => {
    conn.on('error', () => {})
    const pubKeyHex = conn.remotePublicKey?.toString('hex') ?? null
    if (!pubKeyHex || !pubKeyHex.startsWith(shortKey)) return

    spinner.stop()

    // 専用 PIN を生成して pin_migrate を送信
    const newPinValue = generatePin(targetPin.value.length)
    const newPin = pinsStore.create({ value: newPinValue, label: '', expiry: 'none', expiresAt: null, type: 'direct' })
    conn.write(createPinMigrate(identity.number, newPinValue))

    // 承認メッセージを送信
    conn.write(createMessage(message))

    const shortPub = pubKeyHex.slice(0, 16)
    messagesStore.append(targetPin.value, {
      from: identity.number, content: message, isMine: true, pubKeyHex: shortPub
    })

    console.log(chalk.gray(`// approved: ${shortPub}…`))
    console.log(chalk.gray(`// new direct pin created: ${newPinValue}`))
    console.log(chalk.gray(`// message sent: ${message}`))

    approved = true
    await swarm.destroy()
    process.exit(0)
  })

  setTimeout(async () => {
    if (!approved) {
      spinner.stop()
      console.log(chalk.gray('// peer offline. try again when they come online.'))
      await swarm.destroy()
      process.exit(0)
    }
  }, TTL)
}
```

### src/commands/chat.js

```javascript
import readline from 'readline'
import chalk from 'chalk'
import ora from 'ora'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { createMessage, parseMessage } from '../core/message.js'
import { generatePin } from '../core/pin.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'
import * as contactsStore from '../storage/contacts.js'

export async function cmdChat(theirNumber, pin) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const localPin = pinsStore.findByValue(pin)
  const swarm = new Hyperswarm()
  const topic = channelSecret(theirNumber, pin)
  let activeConn = null
  let rl = null

  const spinner = ora({
    text: chalk.gray(`connecting to ${theirNumber}...`),
    color: 'white'
  }).start()

  swarm.join(topic, { server: true, client: true })

  swarm.on('connection', (conn) => {
    if (activeConn) return // 既に接続済みなら無視
    activeConn = conn

    // 公開鍵で連絡先を自動識別・保存
    const pubKeyHex = conn.remotePublicKey?.toString('hex') ?? null
    if (pubKeyHex) {
      let c = contactsStore.findByPublicKey(pubKeyHex)
      if (!c) {
        c = contactsStore.create({ theirNumber, theirPin: pin, peerPublicKey: pubKeyHex })
      } else if (!c.peerPublicKey) {
        contactsStore.updatePublicKey(c.id, pubKeyHex)
      }
    }

    spinner.stop()
    printHeader(pin)

    conn.on('error', () => {})
    conn.on('data', (data) => {
      const msg = parseMessage(data)
      if (!msg || msg.type !== 'message') return

      const time = new Date().toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
      // readline の入力行をクリアして上書き表示
      if (rl) process.stdout.write('\r\x1b[K')
      console.log(
        chalk.gray(`[${time}]`) + ' ' +
        chalk.hex('#888888')(theirNumber.slice(0, 16) + '…: ') +
        chalk.hex('#aaaaaa')(msg.content)
      )
      if (rl) rl.prompt(true)

      if (localPin) {
        messagesStore.append(localPin.value, {
          from: theirNumber, content: msg.content, isMine: false
        })
      }
    })

    conn.on('close', () => {
      console.log()
      console.log(chalk.gray('[peer disconnected]'))
      activeConn = null
    })

    if (!rl) rl = startRepl()
  })

  // 3秒後もつながっていなければ待機状態でREPLを開始
  setTimeout(() => {
    if (!activeConn) {
      spinner.stop()
      console.log(chalk.gray('[waiting for peer...]'))
      printHeader(pin)
      if (!rl) rl = startRepl()
    }
  }, 3000)

  function printHeader(p) {
    console.log()
    console.log(chalk.gray(`// pin: ${p} | type :help for commands`))
    console.log()
  }

  function startRepl() {
    const r = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
      prompt: chalk.gray('> ')
    })

    r.prompt()

    r.on('line', async (line) => {
      const input = line.trim()
      if (!input) { r.prompt(); return }

      if (input.startsWith(':')) {
        await handleCommand(input.slice(1).trim(), r)
        r.prompt()
        return
      }

      if (!activeConn) {
        console.log(chalk.gray('// not connected yet'))
        r.prompt()
        return
      }

      activeConn.write(createMessage(input))

      const time = new Date().toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
      process.stdout.write('\x1b[1A\x1b[K')
      console.log(chalk.gray(`[${time}]`) + chalk.gray(' you: ') + chalk.white(input))

      if (localPin) {
        messagesStore.append(localPin.value, {
          from: identity.number, content: input, isMine: true
        })
      }

      r.prompt()
    })

    r.on('close', async () => {
      console.log(chalk.gray('[disconnected]'))
      await swarm.destroy()
      process.exit(0)
    })

    return r
  }

  async function handleCommand(cmd, r) {
    switch (cmd) {
      case 'help':
        console.log(chalk.gray(':pin rotate  — change pin and get new one'))
        console.log(chalk.gray(':pin info    — show current pin info'))
        console.log(chalk.gray(':history     — show message history'))
        console.log(chalk.gray(':clear       — clear screen'))
        console.log(chalk.gray(':quit / :q   — disconnect and exit'))
        break

      case 'pin rotate':
        if (localPin) {
          const newValue = generatePin()
          pinsStore.rotate(localPin.id, newValue)
          console.log(chalk.gray('rotating pin...'))
          console.log(chalk.gray('new pin: ') + chalk.hex('#aaaaaa')(newValue))
          console.log(chalk.gray('// share the new pin with your contact to continue'))
        } else {
          console.log(chalk.gray('// pin not found in your list'))
        }
        break

      case 'pin info':
        console.log(chalk.gray(`pin: ${pin}`))
        if (localPin) console.log(chalk.gray(`label: ${localPin.label || '(none)'}`))
        break

      case 'history':
        if (localPin) {
          const msgs = messagesStore.list(localPin.value)
          if (msgs.length === 0) {
            console.log(chalk.gray('(no history)'))
          } else {
            for (const msg of msgs) {
              const t = new Date(msg.timestamp).toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
              const prefix = msg.isMine
                ? chalk.gray(`[${t}] you: `)
                : chalk.gray(`[${t}] them: `)
              console.log(prefix + chalk.white(msg.content))
            }
          }
        }
        break

      case 'clear':
        process.stdout.write('\x1b[2J\x1b[0f')
        break

      case 'quit':
      case 'q':
        r.close()
        break

      default:
        console.log(chalk.gray(`// unknown command: :${cmd}`))
    }
  }
}
```

### src/commands/contact.js

```javascript
import chalk from 'chalk'
import { parseUri } from '../core/uri.js'
import * as contactsStore from '../storage/contacts.js'

function log(msg) {
  console.log(chalk.gray(msg))
}

function formatContact(c) {
  const short = c.id.slice(0, 8)
  const label = c.label ? `  [${c.label}]` : ''
  const key = c.peerPublicKey ? `  key:${c.peerPublicKey.slice(0, 8)}…` : ''
  return `${short}  ${c.theirNumber}/${c.theirPin}${label}${key}`
}

export function cmdContactAdd(uriOrNumber, pin, opts = {}) {
  const parsed = parseUri(uriOrNumber)
  const theirNumber = parsed ? parsed.number : uriOrNumber
  const theirPin = parsed ? parsed.pin : pin

  if (!theirNumber || !theirPin) {
    log('// usage: contact add <uri> or contact add <number> <pin>')
    return
  }

  const contact = contactsStore.create({
    theirNumber,
    theirPin,
    label: opts.label || ''
  })

  log(`// saved: ${formatContact(contact)}`)
}

export function cmdContactList() {
  const contacts = contactsStore.loadAll()
  if (contacts.length === 0) {
    log('// no contacts')
    return
  }

  log(`// ${contacts.length} contact${contacts.length === 1 ? '' : 's'}`)
  for (const c of contacts) {
    log(formatContact(c))
  }
}

export function cmdContactLabel(id, label) {
  if (!contactsStore.updateLabel(id, label)) {
    log(`// not found: ${id}`)
    return
  }
  log(`// updated: ${id.slice(0, 8)}  label → ${label}`)
}

export function cmdContactRemove(id) {
  if (!contactsStore.findById(id)) {
    log(`// not found: ${id}`)
    return
  }
  contactsStore.remove(id)
  log(`// removed: ${id.slice(0, 8)}`)
}
```

### src/commands/inbox.js

```javascript
import chalk from 'chalk'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'

function formatTime(ts) {
  const d = new Date(ts)
  const now = new Date()
  if (d.toDateString() === now.toDateString()) {
    return d.toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
  }
  const yesterday = new Date(now)
  yesterday.setDate(yesterday.getDate() - 1)
  if (d.toDateString() === yesterday.toDateString()) return '昨日'
  return d.toLocaleDateString('ja-JP', { month: 'numeric', day: 'numeric' })
}

export async function cmdInbox({ json = false } = {}) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const pins = pinsStore.getActive()

  if (json) {
    const result = pins.map(pin => {
      const msgs = messagesStore.list(pin.value)
      const latest = msgs[msgs.length - 1] || null
      return { pin: pin.value, label: pin.label, messageCount: msgs.length, latest }
    })
    console.log(JSON.stringify(result, null, 2))
    return
  }

  console.log(chalk.gray('// my_number'))
  console.log(chalk.white(identity.number))
  console.log()
  console.log(chalk.gray('// inbox'))
  console.log(chalk.gray('─'.repeat(52)))

  if (pins.length === 0) {
    console.log(chalk.gray('  (empty)  run: 0x0 pin new --label "someone"'))
    return
  }

  for (const pin of pins) {
    const msgs = messagesStore.list(pin.value)
    const latest = msgs[msgs.length - 1]
    const count = msgs.length

    const label = (pin.label || '').padEnd(14)
    const preview = latest
      ? latest.content.slice(0, 38) + (latest.content.length > 38 ? '…' : '')
      : chalk.gray('(no messages)')
    const time = latest ? formatTime(latest.timestamp) : ''
    const badge = count > 0 ? chalk.white(`(${count})`) : chalk.gray('(0)')

    console.log(
      `  ${chalk.hex('#aaaaaa')(pin.value.padEnd(6))}` +
      `  ${chalk.white(label)}` +
      `  ${badge.padEnd(5)}` +
      `  ${chalk.gray(preview.slice(0, 36))}` +
      (time ? `  ${chalk.gray(time)}` : '')
    )
  }
}
```

### src/commands/init.js

```javascript
import chalk from 'chalk'
import { generateNumber } from '../core/identity.js'
import { generatePin } from '../core/pin.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'

export async function cmdInit() {
  const existing = identityStore.load()
  if (existing) {
    console.log(chalk.gray('// already initialized'))
    console.log()
    console.log(chalk.gray('your number  ') + chalk.white(existing.number))
    console.log(chalk.gray('// run: 0x0 pin list  to see your pins'))
    return
  }

  identityStore.ensureDir()
  const number = generateNumber()
  const pinValue = generatePin()

  identityStore.save({ number, createdAt: Date.now() })
  pinsStore.create({ value: pinValue, label: 'default' })

  console.log(chalk.gray('// generating your number...'))
  console.log()
  console.log(chalk.gray('your number  ') + chalk.white(number))
  console.log(chalk.gray('your pin     ') + chalk.hex('#aaaaaa')(pinValue))
  console.log()
  console.log(chalk.gray('// share your number and a pin with someone to start chatting'))
  console.log(chalk.gray('// example: 0x0 chat <their-number> <pin>'))
}
```

### src/commands/listen.js

```javascript
import chalk from 'chalk'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { parseMessage } from '../core/message.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'
import * as contactsStore from '../storage/contacts.js'

export async function cmdListen({ pin: pinFilter } = {}) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const pins = pinFilter
    ? [pinsStore.findByValue(pinFilter)].filter(Boolean)
    : pinsStore.getActive()

  if (pins.length === 0) {
    console.log(chalk.gray('// no active pins'))
    process.exit(0)
  }

  console.log(chalk.gray(`// listening on ${pins.length} pin(s)...`))
  console.log(chalk.gray('// ctrl+c to stop'))
  console.log()

  const swarms = []

  for (const pin of pins) {
    const swarm = new Hyperswarm()
    const topic = channelSecret(identity.number, pin.value)
    swarms.push(swarm)

    swarm.join(topic, { server: true, client: true })

    swarm.on('connection', (conn) => {
      conn.on('error', () => {})

      // 公開鍵で連絡先を自動識別・保存（送信者番号は不明なので 'unknown'）
      const pubKeyHex = conn.remotePublicKey?.toString('hex') ?? null
      if (pubKeyHex) {
        let c = contactsStore.findByPublicKey(pubKeyHex)
        if (!c) {
          c = contactsStore.create({ theirNumber: 'unknown', theirPin: pin.value, peerPublicKey: pubKeyHex })
        } else if (!c.peerPublicKey) {
          contactsStore.updatePublicKey(c.id, pubKeyHex)
        }
      }

      conn.on('data', (data) => {
        const msg = parseMessage(data)
        if (!msg || msg.type !== 'message') return

        const isLobby = pin.type === 'lobby'
        messagesStore.append(pin.value, {
          from: 'peer', content: msg.content, isMine: false,
          pubKeyHex: isLobby ? (pubKeyHex || null) : null
        })

        const time = new Date().toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
        const label = pin.label ? `[${pin.label}]` : `[${pin.value}]`
        console.log(chalk.gray(`[${time}] ${label} `) + chalk.hex('#aaaaaa')(msg.content))
      })
    })
  }

  process.on('SIGINT', async () => {
    console.log()
    console.log(chalk.gray('// stopping...'))
    for (const swarm of swarms) await swarm.destroy()
    process.exit(0)
  })
}
```

### src/commands/pin.js

```javascript
import chalk from 'chalk'
import { generatePin } from '../core/pin.js'
import * as pinsStore from '../storage/pins.js'
import * as identityStore from '../storage/identity.js'

function requireInit() {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }
  return identity
}

function parseExpiry(expires, once) {
  if (once) return { expiry: 'once', expiresAt: null }
  if (!expires) return { expiry: 'none', expiresAt: null }

  const match = expires.match(/^(\d+)(h|d|w)$/)
  if (!match) return { expiry: expires, expiresAt: null }

  const num = parseInt(match[1])
  const unit = match[2]
  const ms = unit === 'h' ? num * 3_600_000
           : unit === 'd' ? num * 86_400_000
           : num * 7 * 86_400_000
  return { expiry: expires, expiresAt: Date.now() + ms }
}

export async function cmdPinNew({ label = '', expires, once, len = 6, lobby = false } = {}) {
  requireInit()

  const { expiry, expiresAt } = parseExpiry(expires, once)
  const value = generatePin(len)
  const pin = pinsStore.create({ value, label, expiry, expiresAt, type: lobby ? 'lobby' : 'direct' })

  console.log(chalk.gray('// new pin created'))
  console.log()
  console.log(chalk.gray('pin     ') + chalk.hex('#aaaaaa')(pin.value))
  if (label) console.log(chalk.gray('label   ') + chalk.white(label))
  if (expiry !== 'none') console.log(chalk.gray('expiry  ') + chalk.gray(expiry))
  if (expiresAt) console.log(chalk.gray('expires ') + chalk.gray(new Date(expiresAt).toLocaleString('ja-JP')))
}

export async function cmdPinList() {
  requireInit()

  const pins = pinsStore.getActive()
  if (pins.length === 0) {
    console.log(chalk.gray('// no active pins'))
    return
  }

  console.log(chalk.gray('// pins'))
  console.log()
  for (const pin of pins) {
    const label = pin.label ? chalk.white(pin.label) : chalk.gray('(no label)')
    const expiry = pin.expiry !== 'none' ? chalk.gray(` [${pin.expiry}]`) : ''
    console.log(`  ${chalk.hex('#aaaaaa')(pin.value.padEnd(6))}  ${label}${expiry}`)
  }
}

export async function cmdPinRotate(pinValue) {
  requireInit()

  const pin = pinsStore.findByValue(pinValue)
  if (!pin) {
    console.log(chalk.gray(`// pin ${pinValue} not found`))
    process.exit(1)
  }

  const newValue = generatePin(pin.value.length)
  pinsStore.rotate(pin.id, newValue)

  console.log(chalk.gray('// pin rotated'))
  console.log(chalk.gray('old  ') + chalk.gray(pinValue))
  console.log(chalk.gray('new  ') + chalk.hex('#aaaaaa')(newValue))
  console.log()
  console.log(chalk.gray('// share the new pin with your contact to continue'))
}

export async function cmdPinRevoke(pinValue) {
  requireInit()

  const pin = pinsStore.findByValue(pinValue)
  if (!pin) {
    console.log(chalk.gray(`// pin ${pinValue} not found`))
    process.exit(1)
  }

  pinsStore.revoke(pin.id)
  console.log(chalk.gray(`// pin ${pinValue} revoked`))
}

export async function cmdPinInfo(pinValue) {
  requireInit()

  const pin = pinsStore.findByValue(pinValue)
  if (!pin) {
    console.log(chalk.gray(`// pin ${pinValue} not found`))
    process.exit(1)
  }

  console.log(chalk.gray('// pin_info'))
  console.log()
  console.log(chalk.gray('value    ') + chalk.hex('#aaaaaa')(pin.value))
  console.log(chalk.gray('label    ') + chalk.white(pin.label || '(none)'))
  console.log(chalk.gray('expiry   ') + chalk.gray(pin.expiry))
  if (pin.expiresAt) {
    console.log(chalk.gray('expires  ') + chalk.gray(new Date(pin.expiresAt).toLocaleString('ja-JP')))
  }
  console.log(chalk.gray('created  ') + chalk.gray(new Date(pin.createdAt).toLocaleString('ja-JP')))
  console.log(chalk.gray('active   ') + chalk.gray(String(pin.isActive)))
}
```

### src/commands/pipe.js

```javascript
// stdioモード: エージェントがJSONパイプで0x0を操作する
// stdin: 1行1コマンド(JSON)
// stdout: 1行1イベント(JSON) — パーサブルJSON保証
// stderr: ログのみ

import { createInterface } from 'readline'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { createMessage, parseMessage } from '../core/message.js'
import * as identityStore from '../storage/identity.js'
import * as messagesStore from '../storage/messages.js'
import * as pinsStore from '../storage/pins.js'

function emit(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n')
}

function log(msg) {
  process.stderr.write(msg + '\n')
}

export async function cmdPipe(theirNumber, pin) {
  const identity = identityStore.load()
  if (!identity) {
    emit({ type: 'error', code: 'NOT_INITIALIZED', message: 'run: 0x0 init' })
    process.exit(1)
  }

  const swarm = new Hyperswarm()
  const topic = channelSecret(theirNumber, pin)
  let activeConn = null

  log(`// connecting to ${theirNumber} via pin ${pin}...`)

  swarm.join(topic, { server: true, client: true })

  swarm.on('connection', (conn) => {
    activeConn = conn
    emit({ type: 'connected', peer: theirNumber, pin })

    conn.on('error', () => {})
    conn.on('data', (data) => {
      const msg = parseMessage(data)
      if (!msg || msg.type !== 'message') return

      const localPin = pinsStore.findByValue(pin)
      if (localPin) {
        messagesStore.append(localPin.value, {
          from: theirNumber, content: msg.content, isMine: false
        })
      }

      emit({
        type: 'message',
        from: theirNumber,
        content: msg.content,
        timestamp: Date.now()
      })
    })

    conn.on('close', () => {
      activeConn = null
      emit({ type: 'disconnected', peer: theirNumber })
    })
  })

  // stdin からコマンドを受け取る
  const rl = createInterface({ input: process.stdin })

  rl.on('line', (line) => {
    const trimmed = line.trim()
    if (!trimmed) return

    let cmd
    try { cmd = JSON.parse(trimmed) } catch {
      emit({ type: 'error', code: 'INVALID_JSON', message: 'stdin must be JSON' })
      return
    }

    switch (cmd.type) {
      case 'message': {
        if (!activeConn) {
          emit({ type: 'error', code: 'PEER_OFFLINE', message: 'not connected' })
          return
        }
        activeConn.write(createMessage(cmd.content))

        const localPin = pinsStore.findByValue(pin)
        if (localPin) {
          messagesStore.append(localPin.value, {
            from: identity.number, content: cmd.content, isMine: true
          })
        }

        emit({ type: 'sent', content: cmd.content, timestamp: Date.now() })
        break
      }

      case 'ping':
        emit({ type: 'pong', timestamp: Date.now() })
        break

      case 'disconnect':
        rl.close()
        break

      default:
        emit({ type: 'error', code: 'UNKNOWN_CMD', message: `unknown type: ${cmd.type}` })
    }
  })

  rl.on('close', async () => {
    await swarm.destroy()
    process.exit(0)
  })

  process.on('SIGINT', async () => {
    await swarm.destroy()
    process.exit(0)
  })
}
```

### src/commands/qr.js

```javascript
import chalk from 'chalk'
import qrcode from 'qrcode-terminal'
import { buildUri } from '../core/uri.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'

function log(msg) {
  console.log(chalk.gray(msg))
}

export function cmdQr(pin) {
  const identity = identityStore.load()
  if (!identity) {
    log('// not initialized. run: 0x0 init')
    return
  }

  const pinEntry = pinsStore.findByValue(pin)
  if (!pinEntry) {
    log(`// pin not found: ${pin}`)
    return
  }

  const uri = buildUri(identity.number, pin)

  console.log()
  log(`// ${uri}`)
  console.log()

  qrcode.generate(uri, { small: true })

  const label = pinEntry.label ? `  · label: ${pinEntry.label}` : ''
  console.log()
  log(`// scan to connect${label}`)
}
```

### src/commands/queue.js

```javascript
import chalk from 'chalk'
import * as queueStore from '../storage/queue.js'

export function cmdQueue() {
  queueStore.purgeExpired()
  const items = queueStore.loadAll()

  if (items.length === 0) {
    console.log(chalk.gray('// no pending messages'))
    return
  }

  console.log(chalk.gray(`// ${items.length} pending message(s)\n`))

  for (const item of items) {
    const time = new Date(item.timestamp).toLocaleString('ja-JP')
    const ttlHours = Math.max(0, Math.floor((item.expiresAt - Date.now()) / 3_600_000))
    const dest = item.type === 'contact'
      ? `${item.theirNumber} / ${item.pin}`
      : `pin:${item.pinId?.slice(0, 8)}…`

    console.log(chalk.white(`  → ${dest}`))
    console.log(chalk.gray(`     ${item.content.slice(0, 60)}${item.content.length > 60 ? '…' : ''}`))
    console.log(chalk.gray(`     ${time}  // TTL: ${ttlHours}h remaining`))
    console.log()
  }
}
```

### src/commands/read.js

```javascript
import chalk from 'chalk'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'

function printMessages(msgs) {
  if (msgs.length === 0) {
    console.log(chalk.gray('  (no messages)'))
    return
  }
  for (const msg of msgs) {
    const time = new Date(msg.timestamp).toLocaleTimeString('ja-JP', {
      hour: '2-digit', minute: '2-digit'
    })
    if (msg.isMine) {
      console.log(chalk.gray(`[${time}]`) + chalk.gray(' you: ') + chalk.white(msg.content))
    } else {
      const from = msg.from ? msg.from.slice(0, 14) + '…' : 'them'
      console.log(chalk.gray(`[${time}]`) + chalk.gray(` ${from}: `) + chalk.hex('#aaaaaa')(msg.content))
    }
  }
}

export async function cmdRead(pinValue, { json = false } = {}) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const pin = pinsStore.findByValue(pinValue)
  if (!pin) {
    console.log(chalk.gray(`// pin ${pinValue} not found or inactive`))
    process.exit(1)
  }

  const msgs = messagesStore.list(pin.value)

  if (json) {
    console.log(JSON.stringify(msgs, null, 2))
    return
  }

  const label = pin.label ? `  label: ${pin.label}` : ''
  console.log(chalk.gray(`// pin: ${pin.value}${label}`))
  console.log(chalk.gray('─'.repeat(50)))
  printMessages(msgs)
}
```

### src/commands/renew.js

```javascript
import chalk from 'chalk'
import { generateNumber } from '../core/identity.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'

export async function cmdRenew() {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  // 全PINを無効化
  const pins = pinsStore.getActive()
  for (const pin of pins) {
    pinsStore.revoke(pin.id)
  }

  const newNumber = generateNumber()
  identityStore.save({ ...identity, number: newNumber, renewedAt: Date.now() })

  console.log(chalk.gray('// renewing number...'))
  console.log(chalk.gray(`// ${pins.length} pin(s) revoked`))
  console.log()
  console.log(chalk.gray('new number   ') + chalk.white(newNumber))
  console.log()
  console.log(chalk.gray('// all previous connections are now disconnected'))
}
```

### src/commands/requests.js

```javascript
import chalk from 'chalk'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'

export async function cmdRequests() {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const lobbyPins = pinsStore.getActive().filter(p => p.type === 'lobby')

  if (lobbyPins.length === 0) {
    console.log(chalk.gray('// no public pins. create one with: 0x0 pin new --public'))
    return
  }

  let totalRequests = 0

  for (const pin of lobbyPins) {
    const threads = messagesStore.listLobbyThreads(pin.value)
    const label = pin.label ? `[${pin.label}]` : `[${pin.value}]`

    console.log(chalk.white(`${label} // ${threads.length} request(s)`))

    for (const t of threads) {
      const time = t.latest ? new Date(t.latest.timestamp).toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' }) : ''
      const preview = t.latest?.content ? t.latest.content.slice(0, 50) : '(no message)'
      console.log(chalk.gray(`  ${t.pubKeyHex}… [${time}] ${preview}`))
      totalRequests++
    }

    if (threads.length === 0) {
      console.log(chalk.gray('  // no requests yet'))
    }
    console.log()
  }

  if (totalRequests > 0) {
    console.log(chalk.gray(`// to approve a request, reply to it:`))
    console.log(chalk.gray(`// 0x0 approve <shortKey> "<message>"`))
  }
}
```

### src/commands/send.js

```javascript
import chalk from 'chalk'
import ora from 'ora'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { createMessage } from '../core/message.js'
import * as identityStore from '../storage/identity.js'
import * as messagesStore from '../storage/messages.js'
import * as pinsStore from '../storage/pins.js'
import * as queueStore from '../storage/queue.js'

const TTL = 10_000 // 10秒で接続タイムアウト

export async function cmdSend(theirNumber, pin, content) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  const spinner = ora({
    text: chalk.gray(`connecting to ${theirNumber}...`),
    color: 'white'
  }).start()

  const swarm = new Hyperswarm()
  const topic = channelSecret(theirNumber, pin)
  let sent = false

  swarm.join(topic, { server: false, client: true })

  swarm.on('connection', async (conn) => {
    spinner.stop()
    conn.on('error', () => {})

    conn.write(createMessage(content))

    // ローカルPINがあればメッセージを保存
    const localPin = pinsStore.findByValue(pin)
    if (localPin) {
      messagesStore.append(localPin.value, {
        from: identity.number,
        content,
        isMine: true
      })
    }

    console.log(chalk.gray('[sent]'))
    sent = true
    await swarm.destroy()
    process.exit(0)
  })

  setTimeout(async () => {
    if (!sent) {
      spinner.stop()
      queueStore.append({ type: 'contact', theirNumber, pin, content })
      console.log(chalk.gray('// peer offline. queued for delivery (TTL: 72h)'))
      console.log(chalk.gray('// 0x0 queue  — to see pending messages'))
      await swarm.destroy()
      process.exit(0)
    }
  }, TTL)
}
```

### src/commands/web.js

```javascript
import chalk from 'chalk'
import open from 'open'
import { startWebServer, getLanIps } from '../web/server.js'
import * as identityStore from '../storage/identity.js'

export async function cmdWeb({ port = 3000, noOpen = false, lan = false } = {}) {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  console.log(chalk.gray('// starting 0x0 web...'))

  const { port: actualPort } = await startWebServer(port, { lan })
  const localhost = `http://localhost:${actualPort}`

  console.log()
  console.log(chalk.gray('// local'))
  console.log(chalk.white(`   ${localhost}`))

  if (lan) {
    const lanIps = getLanIps()
    if (lanIps.length > 0) {
      console.log()
      console.log(chalk.gray('// mobile (same wifi) — lan mode enabled'))
      for (const ip of lanIps) {
        console.log(chalk.white(`   http://${ip}:${actualPort}`))
      }
    }
  }

  console.log()
  console.log(chalk.gray('// ctrl+c to stop'))

  if (!noOpen) {
    await open(localhost)
  }
}
```

### src/commands/whoami.js

```javascript
import chalk from 'chalk'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'

export async function cmdWhoami() {
  const identity = identityStore.load()
  if (!identity) {
    console.log(chalk.gray('// not initialized. run: 0x0 init'))
    process.exit(1)
  }

  console.log(chalk.gray('// my_number'))
  console.log(chalk.white(identity.number))
  console.log()

  const pins = pinsStore.getActive()
  if (pins.length > 0) {
    console.log(chalk.gray('// active_pins'))
    for (const p of pins) {
      const label = p.label ? chalk.white(p.label) : chalk.gray('(no label)')
      console.log(`  ${chalk.hex('#aaaaaa')(p.value)}  ${label}`)
    }
  }
}
```

### src/core/channel.js

```javascript
import crypto from 'crypto'

const APP_SALT = '0x0-v1-2026'

// チャンネルシークレット（Hyperswarm topic）
// 受信者の番号とPINからsha256で32バイトのトピックIDを生成
export function channelSecret(recipientNumber, pin) {
  const input = `0x0:${recipientNumber}:${pin}:${APP_SALT}`
  return crypto.createHash('sha256').update(input).digest()
}
```

### src/core/identity.js

```javascript
// 番号生成: 0x0-NNN-NNNN-NNNN

export function generateNumber() {
  const seg3 = String(Math.floor(Math.random() * 900) + 100)
  const seg4a = String(Math.floor(Math.random() * 9000) + 1000)
  const seg4b = String(Math.floor(Math.random() * 9000) + 1000)
  return `0x0-${seg3}-${seg4a}-${seg4b}`
}
```

### src/core/message.js

```javascript
// メッセージフォーマット（モバイル版と共通）

export function createMessage(content) {
  return JSON.stringify({
    version: '1',
    type: 'message',
    content,
    timestamp: Date.now()
  })
}

export function createFileMessage(filename, mimeType, dataBase64) {
  return Buffer.from(JSON.stringify({
    version: '1',
    type: 'file',
    filename,
    mimeType,
    data: dataBase64,
    timestamp: Date.now(),
  }))
}

export function createPing() {
  return JSON.stringify({ version: '1', type: 'ping' })
}

// 玄関PIN → 専用PINへの移行通知（受け取り側には表示しない）
export function createPinMigrate(myNumber, newPin) {
  return JSON.stringify({
    version: '1',
    type: 'pin_migrate',
    newPin,
    newUri: `0x0://${myNumber}/${newPin}`,
    timestamp: Date.now()
  })
}

export function parseMessage(raw) {
  try {
    const msg = JSON.parse(raw.toString())
    if (!msg.version || !msg.type) return null
    return msg
  } catch {
    return null
  }
}
```

### src/core/pin.js

```javascript
import crypto from 'crypto'

// PIN: デフォルト6文字の16進数 (a3f9c2 など)、最小4・最大16
export function generatePin(len = 6) {
  const bytes = Math.ceil(len / 2)
  return crypto.randomBytes(bytes).toString('hex').slice(0, len)
}

export function hashPin(pin) {
  return crypto.createHash('sha256').update(pin).digest('hex')
}
```

### src/core/swarm.js

```javascript
import Hyperswarm from 'hyperswarm'
import { channelSecret } from './channel.js'

export function createSwarm() {
  return new Hyperswarm()
}

// 相手の番号とPINでチャンネルに参加
export function joinChannel(swarm, recipientNumber, pin, opts = {}) {
  const topic = channelSecret(recipientNumber, pin)
  return swarm.join(topic, { server: true, client: true, ...opts })
}
```

### src/core/uri.js

```javascript
// 0x0://NUMBER/PIN
const URI_RE = /^0x0:\/\/(0x0-\d+-\d+-\d+)\/(.+)$/

export function parseUri(uri) {
  const m = URI_RE.exec(uri)
  if (!m) return null
  return { number: m[1], pin: m[2] }
}

export function buildUri(number, pin) {
  return `0x0://${number}/${pin}`
}
```

### src/storage/contacts.js

```javascript
import fs from 'fs'
import path from 'path'
import os from 'os'
import { randomUUID } from 'crypto'

const FILE = path.join(os.homedir(), '.0x0', 'contacts.json')

export function loadAll() {
  if (!fs.existsSync(FILE)) return []
  try { return JSON.parse(fs.readFileSync(FILE, 'utf8')) } catch { return [] }
}

function saveAll(contacts) {
  fs.writeFileSync(FILE, JSON.stringify(contacts, null, 2), { mode: 0o600 })
}

export function create({ theirNumber, theirPin, label = '', peerPublicKey = null }) {
  const contacts = loadAll()
  const existing = contacts.find(c => c.theirNumber === theirNumber && c.theirPin === theirPin)
  if (existing) {
    if (peerPublicKey && !existing.peerPublicKey) {
      existing.peerPublicKey = peerPublicKey
      saveAll(contacts)
    }
    return existing
  }
  const contact = {
    id: randomUUID(),
    theirNumber,
    theirPin,
    label,
    peerPublicKey,
    createdAt: Date.now()
  }
  contacts.push(contact)
  saveAll(contacts)
  return contact
}

function matchId(contact, id) {
  return contact.id === id || contact.id.startsWith(id)
}

export function findById(id) {
  return loadAll().find(c => matchId(c, id)) || null
}

export function findByPublicKey(hexStr) {
  return loadAll().find(c => c.peerPublicKey === hexStr) || null
}

function update(id, changes) {
  const contacts = loadAll()
  const idx = contacts.findIndex(c => matchId(c, id))
  if (idx === -1) return null
  Object.assign(contacts[idx], changes)
  saveAll(contacts)
  return contacts[idx]
}

export function updateLabel(id, label) {
  return update(id, { label })
}

export function updatePublicKey(id, hexStr) {
  return update(id, { peerPublicKey: hexStr })
}

export function updatePin(id, theirPin) {
  return update(id, { theirPin })
}

export function remove(id) {
  const contacts = loadAll().filter(c => !matchId(c, id))
  saveAll(contacts)
}
```

### src/storage/identity.js

```javascript
import fs from 'fs'
import path from 'path'
import os from 'os'

const DIR = path.join(os.homedir(), '.0x0')
const FILE = path.join(DIR, 'identity.json')

export function ensureDir() {
  if (!fs.existsSync(DIR)) {
    fs.mkdirSync(DIR, { recursive: true, mode: 0o700 })
  }
  const msgDir = path.join(DIR, 'messages')
  if (!fs.existsSync(msgDir)) {
    fs.mkdirSync(msgDir, { recursive: true })
  }
}

export function load() {
  if (!fs.existsSync(FILE)) return null
  try {
    return JSON.parse(fs.readFileSync(FILE, 'utf8'))
  } catch {
    return null
  }
}

export function save(data) {
  ensureDir()
  fs.writeFileSync(FILE, JSON.stringify(data, null, 2), { mode: 0o600 })
}
```

### src/storage/messages.js

```javascript
import fs from 'fs'
import path from 'path'
import os from 'os'
import { randomUUID } from 'crypto'
import { hashPin } from '../core/pin.js'

const BASE = path.join(os.homedir(), '.0x0', 'messages')

function dirForPin(pinValue) {
  return path.join(BASE, hashPin(pinValue))
}

// pubKeyHex 指定時は玄関PINサブスレッド、未指定は通常スレッド
function logFile(pinValue, pubKeyHex = null) {
  const base = dirForPin(pinValue)
  if (pubKeyHex) return path.join(base, pubKeyHex.slice(0, 16), 'log.jsonl')
  return path.join(base, 'log.jsonl')
}

export function append(pinValue, { from, content, isMine, type, filename, mimeType, pubKeyHex = null } = {}) {
  const file = logFile(pinValue, pubKeyHex)
  const dir = path.dirname(file)
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true })
  const safeFrom = String(from || '').replace(/[\n\r]/g, '').slice(0, 100)
  const safeContent = content != null ? String(content).slice(0, 65536) : undefined
  const record = {
    id: randomUUID(),
    from: safeFrom,
    timestamp: Date.now(),
    isMine
  }
  if (pubKeyHex) record.pubKeyHex = pubKeyHex
  if (safeContent !== undefined) record.content = safeContent
  if (type) record.type = String(type).slice(0, 20)
  if (filename) record.filename = String(filename).slice(0, 255)
  if (mimeType) record.mimeType = String(mimeType).slice(0, 100)
  fs.appendFileSync(file, JSON.stringify(record) + '\n')
}

export function list(pinValue, limit = 100, pubKeyHex = null) {
  const file = logFile(pinValue, pubKeyHex)
  if (!fs.existsSync(file)) return []
  return fs.readFileSync(file, 'utf8')
    .split('\n')
    .filter(Boolean)
    .map(line => { try { return JSON.parse(line) } catch { return null } })
    .filter(Boolean)
    .slice(-limit)
}

// 玄関PIN: サブスレッド一覧（接続者リスト）を返す
export function listLobbyThreads(pinValue) {
  const base = dirForPin(pinValue)
  if (!fs.existsSync(base)) return []
  return fs.readdirSync(base)
    .filter(name => fs.statSync(path.join(base, name)).isDirectory())
    .map(shortKey => {
      const msgs = list(pinValue, 1, shortKey)
      const latest = msgs[msgs.length - 1] || null
      return { pubKeyHex: shortKey, latest, count: list(pinValue, 1000, shortKey).length }
    })
}

export function getLatest(pinValue, pubKeyHex = null) {
  const msgs = list(pinValue, 1, pubKeyHex)
  return msgs[msgs.length - 1] || null
}

export function countUnread(pinValue, pubKeyHex = null) {
  return list(pinValue, 1000, pubKeyHex).filter(m => !m.isMine).length
}
```

### src/storage/pins.js

```javascript
import fs from 'fs'
import path from 'path'
import os from 'os'
import { randomUUID } from 'crypto'
import { hashPin } from '../core/pin.js'

const FILE = path.join(os.homedir(), '.0x0', 'pins.json')

export function loadAll() {
  if (!fs.existsSync(FILE)) return []
  try {
    return JSON.parse(fs.readFileSync(FILE, 'utf8'))
  } catch {
    return []
  }
}

export function saveAll(pins) {
  fs.writeFileSync(FILE, JSON.stringify(pins, null, 2), { mode: 0o600 })
}

export function create({ value, label = '', expiry = 'none', expiresAt = null, type = 'direct' }) {
  const pins = loadAll()
  const pin = {
    id: randomUUID(),
    value,
    valueHash: hashPin(value),
    label,
    expiry,
    expiresAt,
    type,   // 'direct' | 'lobby'
    createdAt: Date.now(),
    isActive: true
  }
  pins.push(pin)
  saveAll(pins)
  return pin
}

export function findByValue(value) {
  return loadAll().find(p => p.value === value && p.isActive) || null
}

export function findById(id) {
  return loadAll().find(p => p.id === id) || null
}

export function update(id, changes) {
  const pins = loadAll()
  const idx = pins.findIndex(p => p.id === id)
  if (idx === -1) return null
  pins[idx] = { ...pins[idx], ...changes }
  saveAll(pins)
  return pins[idx]
}

export function rotate(id, newValue) {
  return update(id, { value: newValue, valueHash: hashPin(newValue) })
}

export function revoke(id) {
  return update(id, { isActive: false })
}

export function getActive() {
  const now = Date.now()
  return loadAll().filter(p => {
    if (!p.isActive) return false
    if (p.expiresAt && p.expiresAt < now) return false
    return true
  })
}
```

### src/storage/queue.js

```javascript
import fs from 'fs'
import path from 'path'
import os from 'os'
import { randomUUID } from 'crypto'

const FILE = path.join(os.homedir(), '.0x0', 'queue.jsonl')
const TTL = 72 * 3_600_000 // 72時間

function ensureDir() {
  const dir = path.dirname(FILE)
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true })
}

// type: 'pin'     → 自分の受信箱PIN経由（pinId, content, localId）
// type: 'contact' → 相手のPINに直接送る（theirNumber, pin, content）
export function append({ type, pinId = null, theirNumber = null, pin = null, content, localId = null }) {
  ensureDir()
  const item = {
    id: localId || randomUUID(),
    type,
    pinId,
    theirNumber,
    pin,
    content,
    timestamp: Date.now(),
    expiresAt: Date.now() + TTL
  }
  fs.appendFileSync(FILE, JSON.stringify(item) + '\n')
  return item
}

export function loadAll() {
  if (!fs.existsSync(FILE)) return []
  const now = Date.now()
  return fs.readFileSync(FILE, 'utf8')
    .split('\n').filter(Boolean)
    .map(line => { try { return JSON.parse(line) } catch { return null } })
    .filter(Boolean)
    .filter(item => item.expiresAt > now)
}

export function remove(id) {
  const remaining = loadAll().filter(i => i.id !== id)
  saveAll(remaining)
}

export function purgeExpired() {
  saveAll(loadAll()) // loadAll already filters expired
}

function saveAll(items) {
  ensureDir()
  fs.writeFileSync(
    FILE,
    items.length ? items.map(i => JSON.stringify(i)).join('\n') + '\n' : '',
    { mode: 0o600 }
  )
}
```

### src/web/api.js

```javascript
import path from 'path'
import { randomUUID } from 'crypto'
import Hyperswarm from 'hyperswarm'
import { channelSecret } from '../core/channel.js'
import { createMessage, createFileMessage, createPinMigrate, parseMessage } from '../core/message.js'
import { generatePin } from '../core/pin.js'
import * as identityStore from '../storage/identity.js'
import * as pinsStore from '../storage/pins.js'
import * as messagesStore from '../storage/messages.js'
import * as contactsStore from '../storage/contacts.js'
import * as queueStore from '../storage/queue.js'

const WORKERS_URL = 'https://0x0-notification.tiidatech.workers.dev'
const NUMBER_RE = /^0x0-\d{3}-\d{4}-\d{4}$/
const PIN_RE = /^[0-9a-f]{4,16}$/

function validateLabel(v) {
  return typeof v === 'string' ? v.slice(0, 100) : ''
}
function validateNumber(v) {
  return typeof v === 'string' && NUMBER_RE.test(v) ? v : null
}
function validatePin(v) {
  return typeof v === 'string' && PIN_RE.test(v) ? v : null
}
function validateContent(v) {
  return typeof v === 'string' && v.length <= 65536 ? v : null
}
function validatePlatform(v) {
  return v === 'fcm' || v === 'apns' ? v : null
}
function validateFilename(v) {
  if (typeof v !== 'string') return 'file'
  return path.basename(v).slice(0, 255) || 'file'
}

export function createApiHandler(ws) {
  const connections = new Map()        // pinId → { swarm, conn }
  const lobbyConnections = new Map()   // pinId → { swarm, conns: Map<pubKeyHex, conn> }
  const contactConnections = new Map() // contactId → { swarm, conn }
  const messageQueue = new Map()       // pinId → [{ id, content, timestamp }]

  function sendEvent(event, payload = {}) {
    if (ws.readyState !== ws.OPEN) return
    ws.send(JSON.stringify({ event, ...payload }))
  }

  // 起動時: ディスクキューを in-memory messageQueue に復元（TTL切れは自動除外）
  queueStore.purgeExpired()
  for (const item of queueStore.loadAll().filter(i => i.type === 'pin' && i.pinId)) {
    const pending = messageQueue.get(item.pinId) || []
    pending.push({ id: item.id, content: item.content, timestamp: item.timestamp })
    messageQueue.set(item.pinId, pending)
  }

  // 接続確立時に初期データを送信
  const identity = identityStore.load()
  if (identity) {
    sendEvent('init', { data: {
      number: identity.number,
      inbox: buildInbox(),
      contacts: buildContacts(),
      prefs: { theme: 'dark' }
    }})
  }

  ws.on('message', async (raw) => {
    let msg
    try { msg = JSON.parse(raw.toString()) } catch { return }
    await dispatch(msg)
  })

  ws.on('close', async () => {
    for (const { swarm } of connections.values()) {
      await swarm.destroy().catch(() => {})
    }
    for (const { swarm } of lobbyConnections.values()) {
      await swarm.destroy().catch(() => {})
    }
    for (const { swarm } of contactConnections.values()) {
      await swarm.destroy().catch(() => {})
    }
    connections.clear()
    lobbyConnections.clear()
    contactConnections.clear()
  })

  async function dispatch(msg) {
    const { cmd, pinId, content, label, expiry, key, value, type: pinType } = msg

    switch (cmd) {
      case 'inbox.list':
        sendEvent('inbox.list', { data: buildInbox() })
        break

      case 'messages.list': {
        const pin = pinsStore.findById(pinId)
        if (!pin) return
        if (pin.type === 'lobby') {
          const threads = messagesStore.listLobbyThreads(pin.value)
          sendEvent('lobby.threads', { pinId, data: threads })
          if (!lobbyConnections.has(pinId)) await openLobbyConnection(pin)
        } else {
          const msgs = messagesStore.list(pin.value)
          sendEvent('messages.list', { pinId, data: msgs })
          if (!connections.has(pinId)) await openConnection(pin)
        }
        break
      }

      case 'message.send': {
        const pin = pinsStore.findById(pinId)
        if (!pin) return
        const safeContent = validateContent(content)
        if (!safeContent) return
        const localId = msg.localId || randomUUID()
        const senderIdentity = identityStore.load()

        // 玄関PIN: pubKeyHex 指定で特定接続者に送信
        if (pin.type === 'lobby') {
          const { pubKeyHex } = msg
          if (!pubKeyHex) return
          const lobbyEntry = lobbyConnections.get(pinId)
          const conn = lobbyEntry?.conns?.get(pubKeyHex)
          if (!conn) return

          // 初回返信 → pin_migrate を自動送信
          const prevMine = messagesStore.list(pin.value, 1000, pubKeyHex.slice(0, 16)).filter(m => m.isMine)
          if (prevMine.length === 0) {
            const newPinValue = generatePin(pin.value.length)
            const newPin = pinsStore.create({ value: newPinValue, label: '', expiry: 'none', expiresAt: null, type: 'direct' })
            conn.write(createPinMigrate(senderIdentity.number, newPinValue))
            sendEvent('lobby.migrated', { pinId, pubKeyHex, newPinId: newPin.id, newPinValue })
            sendEvent('inbox.list', { data: buildInbox() })
          }

          conn.write(createMessage(safeContent))
          messagesStore.append(pin.value, { from: senderIdentity.number, content: safeContent, isMine: true, pubKeyHex: pubKeyHex.slice(0, 16) })
          sendEvent('message.sent', { pinId, localId, data: { content: safeContent, isMine: true, timestamp: Date.now(), status: 'delivered' } })
          break
        }

        // 通常PIN
        const entry = connections.get(pinId)
        if (!entry?.conn) {
          const pending = messageQueue.get(pinId) || []
          pending.push({ id: localId, content: safeContent, timestamp: Date.now() })
          messageQueue.set(pinId, pending)
          queueStore.append({ type: 'pin', pinId, content: safeContent, localId })
          sendEvent('message.queued', { pinId, localId })
          break
        }
        entry.conn.write(createMessage(safeContent))
        messagesStore.append(pin.value, { from: senderIdentity.number, content: safeContent, isMine: true })
        sendEvent('message.sent', { pinId, localId, data: { content: safeContent, isMine: true, timestamp: Date.now(), status: 'delivered' } })
        break
      }

      case 'pin.create': {
        const { expiry: exp = 'none', expiresAt = null } = parseExpiry(expiry)
        const len = value ? value.length : 6
        const pinValue = generatePin(len)
        const pin = pinsStore.create({ value: pinValue, label: validateLabel(label), expiry: exp, expiresAt, type: pinType === 'lobby' ? 'lobby' : 'direct' })
        sendEvent('pin.created', { data: pin })
        sendEvent('inbox.list', { data: buildInbox() })
        break
      }

      case 'pin.rotate': {
        const pin = pinsStore.findById(pinId)
        if (!pin) return
        pinsStore.rotate(pin.id, generatePin(pin.value.length))
        await destroyConnection(pinId)
        sendEvent('pin.rotated', { pinId, data: pinsStore.findById(pinId) })
        sendEvent('inbox.list', { data: buildInbox() })
        break
      }

      case 'pin.revoke': {
        const pin = pinsStore.findById(pinId)
        if (!pin) return
        pinsStore.revoke(pin.id)
        await destroyConnection(pinId)
        sendEvent('pin.revoked', { pinId })
        sendEvent('inbox.list', { data: buildInbox() })
        break
      }

      case 'number.renew': {
        const identity = identityStore.load()
        if (!identity) return
        const pins = pinsStore.getActive()
        for (const p of pins) pinsStore.revoke(p.id)
        for (const { swarm } of connections.values()) await swarm.destroy().catch(() => {})
        connections.clear()
        const { generateNumber } = await import('../core/identity.js')
        const newNumber = generateNumber()
        identityStore.save({ ...identity, number: newNumber, renewedAt: Date.now() })
        sendEvent('number.renewed', { data: { number: newNumber } })
        break
      }

      case 'prefs.set':
        // 将来: プリファレンス保存
        break

      case 'notify.register': {
        const { token, platform } = msg
        const safePlatform = validatePlatform(platform)
        if (!token || typeof token !== 'string' || token.length > 512 || !safePlatform) break
        const notifyIdentity = identityStore.load()
        if (!notifyIdentity) break
        await fetch(`${WORKERS_URL}/register`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ number: notifyIdentity.number, token, platform: safePlatform })
        }).catch(() => {})
        sendEvent('notify.registered', {})
        break
      }

      case 'notify.unregister': {
        const unregIdentity = identityStore.load()
        if (!unregIdentity) break
        await fetch(`${WORKERS_URL}/register`, {
          method: 'DELETE',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ number: unregIdentity.number })
        }).catch(() => {})
        sendEvent('notify.unregistered', {})
        break
      }

      case 'file.send': {
        const { mimeType, dataBase64 } = msg
        const safeFilename = validateFilename(msg.filename)
        const filePin = pinsStore.findById(pinId)
        if (!filePin) break
        const fileEntry = connections.get(pinId)
        if (!fileEntry?.conn) break
        fileEntry.conn.write(createFileMessage(safeFilename, mimeType, dataBase64))
        const fileIdentity = identityStore.load()
        messagesStore.append(filePin.value, {
          from: fileIdentity.number, type: 'file', filename: safeFilename, mimeType, isMine: true
        })
        sendEvent('file.sent', { pinId, data: { filename: safeFilename, mimeType, isMine: true, timestamp: Date.now() } })
        break
      }

      case 'chat.start': {
        const safeNumber = validateNumber(msg.theirNumber)
        const safePin = validatePin(msg.theirPin)
        if (!safeNumber || !safePin) return
        const contact = contactsStore.create({ theirNumber: safeNumber, theirPin: safePin, label: validateLabel(msg.label) })
        sendEvent('chat.started', { contactId: contact.id, data: contact })
        sendEvent('contacts.list', { data: buildContacts() })
        const cMsgs = messagesStore.list(contact.theirPin)
        sendEvent('contact.messages.list', { contactId: contact.id, data: cMsgs })
        if (!contactConnections.has(contact.id)) await openContactConnection(contact)
        break
      }

      case 'contact.message.send': {
        const { contactId } = msg
        const safeCContent = validateContent(msg.content)
        if (!safeCContent) return
        const contact = contactsStore.findById(contactId)
        if (!contact) return
        const cEntry = contactConnections.get(contactId)
        if (!cEntry?.conn) {
          queueStore.append({ type: 'contact', theirNumber: contact.theirNumber, pin: contact.theirPin, content: safeCContent })
          sendEvent('message.queued', { contactId })
          break
        }
        cEntry.conn.write(createMessage(safeCContent))
        const me = identityStore.load()
        messagesStore.append(contact.theirPin, { from: me.number, content: safeCContent, isMine: true })
        sendEvent('contact.message.sent', { contactId, data: { content: safeCContent, isMine: true, timestamp: Date.now() } })
        // 相手に通知を送る（バックグラウンド、失敗は無視）
        fetch(`${WORKERS_URL}/notify`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ recipientNumber: contact.theirNumber })
        }).catch(() => {})
        break
      }

      case 'contacts.list':
        sendEvent('contacts.list', { data: buildContacts() })
        break

      case 'pin.label': {
        const { label: pinLabel } = msg
        const targetPin = pinsStore.findById(pinId)
        if (!targetPin) return
        pinsStore.update(pinId, { label: validateLabel(pinLabel) })
        sendEvent('inbox.list', { data: buildInbox() })
        break
      }

      case 'contact.label': {
        const { contactId, label: newLabel } = msg
        contactsStore.updateLabel(contactId, newLabel || '')
        sendEvent('contacts.list', { data: buildContacts() })
        break
      }

      case 'contact.remove': {
        const { contactId: removeId } = msg
        if (contactConnections.has(removeId)) {
          const { swarm } = contactConnections.get(removeId)
          await swarm.destroy().catch(() => {})
          contactConnections.delete(removeId)
        }
        contactsStore.remove(removeId)
        sendEvent('contact.removed', { contactId: removeId })
        sendEvent('contacts.list', { data: buildContacts() })
        break
      }
    }
  }

  async function openConnection(pin) {
    const identity = identityStore.load()
    if (!identity) return

    const swarm = new Hyperswarm()
    const topic = channelSecret(identity.number, pin.value)
    connections.set(pin.id, { swarm, conn: null })

    sendEvent('peer.status', { pinId: pin.id, status: 'connecting' })

    swarm.join(topic, { server: true, client: true })

    swarm.on('connection', (conn) => {
      const entry = connections.get(pin.id)
      if (entry) entry.conn = conn

      sendEvent('peer.status', { pinId: pin.id, status: 'connected' })
      flushMessageQueue(pin, conn)

      conn.on('data', (data) => {
        const msg = parseMessage(data)
        if (!msg) return

        if (msg.type === 'message') {
          messagesStore.append(pin.value, {
            from: 'peer', content: msg.content, isMine: false
          })
          sendEvent('message.received', {
            pinId: pin.id,
            data: { content: msg.content, isMine: false, timestamp: Date.now() }
          })
        } else if (msg.type === 'file') {
          messagesStore.append(pin.value, {
            from: 'peer', type: 'file', filename: msg.filename, mimeType: msg.mimeType, isMine: false
          })
          sendEvent('file.received', {
            pinId: pin.id,
            data: {
              filename: msg.filename,
              mimeType: msg.mimeType,
              dataBase64: msg.data,
              isMine: false,
              timestamp: Date.now()
            }
          })
        }
      })

      conn.on('close', () => {
        const entry = connections.get(pin.id)
        if (entry) entry.conn = null
        sendEvent('peer.status', { pinId: pin.id, status: 'disconnected' })
      })
    })
  }

  async function openLobbyConnection(pin) {
    const identity = identityStore.load()
    if (!identity) return

    const swarm = new Hyperswarm()
    const topic = channelSecret(identity.number, pin.value)
    const conns = new Map()
    lobbyConnections.set(pin.id, { swarm, conns })

    swarm.join(topic, { server: true, client: true })

    swarm.on('connection', (conn) => {
      conn.on('error', () => {})
      const pubKeyHex = conn.remotePublicKey?.toString('hex') ?? null
      if (!pubKeyHex) return
      conns.set(pubKeyHex, conn)

      sendEvent('lobby.connected', { pinId: pin.id, pubKeyHex })

      conn.on('data', (data) => {
        const msg = parseMessage(data)
        if (!msg) return

        if (msg.type === 'message') {
          const shortKey = pubKeyHex.slice(0, 16)
          messagesStore.append(pin.value, {
            from: 'peer', content: msg.content, isMine: false, pubKeyHex: shortKey
          })
          sendEvent('lobby.message', {
            pinId: pin.id, pubKeyHex, shortKey,
            data: { content: msg.content, isMine: false, timestamp: Date.now() }
          })
        } else if (msg.type === 'pin_migrate') {
          // 受け取り側: コンタクト情報を自動更新
          const contact = contactsStore.findByPublicKey(pubKeyHex)
          if (contact && msg.newPin) {
            contactsStore.updatePin(contact.id, msg.newPin)
            sendEvent('contacts.list', { data: buildContacts() })
          }
        }
      })

      conn.on('close', () => {
        conns.delete(pubKeyHex)
        sendEvent('lobby.disconnected', { pinId: pin.id, pubKeyHex })
      })
    })
  }

  async function destroyConnection(pinId) {
    if (!connections.has(pinId)) return
    const { swarm } = connections.get(pinId)
    await swarm.destroy().catch(() => {})
    connections.delete(pinId)
  }

  function flushMessageQueue(pin, conn) {
    const pending = messageQueue.get(pin.id)
    if (!pending || pending.length === 0) return
    const senderIdentity = identityStore.load()
    for (const queued of pending) {
      conn.write(createMessage(queued.content))
      if (senderIdentity) messagesStore.append(pin.value, { from: senderIdentity.number, content: queued.content, isMine: true })
      sendEvent('message.delivered', { pinId: pin.id, localId: queued.id })
      queueStore.remove(queued.id)
    }
    messageQueue.delete(pin.id)
  }

  function buildInbox() {
    const pins = pinsStore.getActive()
    return pins.map(pin => {
      const msgs = messagesStore.list(pin.value)
      const latest = msgs[msgs.length - 1] || null
      const unread = msgs.filter(m => !m.isMine).length
      return { ...pin, messageCount: msgs.length, unread, latest }
    })
  }

  function buildContacts() {
    return contactsStore.loadAll().map(c => {
      const msgs = messagesStore.list(c.theirPin)
      const latest = msgs[msgs.length - 1] || null
      const unread = msgs.filter(m => !m.isMine).length
      return { ...c, messageCount: msgs.length, unread, latest }
    })
  }

  async function openContactConnection(contact) {
    const swarm = new Hyperswarm()
    const topic = channelSecret(contact.theirNumber, contact.theirPin)
    contactConnections.set(contact.id, { swarm, conn: null })

    sendEvent('peer.status', { contactId: contact.id, status: 'connecting' })

    swarm.join(topic, { server: false, client: true })

    swarm.on('connection', (conn) => {
      const entry = contactConnections.get(contact.id)
      if (entry) entry.conn = conn

      sendEvent('peer.status', { contactId: contact.id, status: 'connected' })

      // コンタクトキューのフラッシュ
      const me = identityStore.load()
      const contactQueue = queueStore.loadAll()
        .filter(i => i.type === 'contact' && i.theirNumber === contact.theirNumber && i.pin === contact.theirPin)
      for (const item of contactQueue) {
        conn.write(createMessage(item.content))
        if (me) messagesStore.append(contact.theirPin, { from: me.number, content: item.content, isMine: true })
        sendEvent('contact.message.sent', { contactId: contact.id, data: { content: item.content, isMine: true, timestamp: Date.now() } })
        queueStore.remove(item.id)
      }

      conn.on('data', (data) => {
        const msg = parseMessage(data)
        if (!msg || msg.type !== 'message') return

        messagesStore.append(contact.theirPin, {
          from: contact.theirNumber, content: msg.content, isMine: false
        })

        sendEvent('contact.message.received', {
          contactId: contact.id,
          data: { content: msg.content, isMine: false, timestamp: Date.now() }
        })
      })

      conn.on('error', () => {})

      conn.on('close', () => {
        const entry = contactConnections.get(contact.id)
        if (entry) entry.conn = null
        sendEvent('peer.status', { contactId: contact.id, status: 'disconnected' })
      })
    })
  }
}

function parseExpiry(expires) {
  if (!expires || expires === 'none') return { expiry: 'none', expiresAt: null }
  const match = expires.match(/^(\d+)(h|d|w)$/)
  if (!match) return { expiry: expires, expiresAt: null }
  const num = parseInt(match[1])
  const unit = match[2]
  const ms = unit === 'h' ? num * 3_600_000
           : unit === 'd' ? num * 86_400_000
           : num * 7 * 86_400_000
  return { expiry: expires, expiresAt: Date.now() + ms }
}
```

### src/web/server.js

```javascript
import http from 'http'
import os from 'os'
import path from 'path'
import { fileURLToPath } from 'url'
import express from 'express'
import { WebSocketServer } from 'ws'
import { createApiHandler } from './api.js'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const DIST = path.resolve(__dirname, '../../dist/web')

export async function startWebServer(port = 3000, { lan = false } = {}) {
  const app = express()

  // ビルド済みフロントエンド配信
  app.use(express.static(DIST))
  app.get('*', (_req, res) => res.sendFile(path.join(DIST, 'index.html')))

  const server = http.createServer(app)

  // WebSocket: デフォルトはローカルホストのみ、--lan で LAN 公開
  const wss = new WebSocketServer({ server, maxPayload: 1024 * 1024 })
  wss.on('connection', (ws) => {
    createApiHandler(ws)
  })

  const host = lan ? '0.0.0.0' : '127.0.0.1'
  return new Promise((resolve, reject) => {
    server.listen(port, host, () => {
      resolve({ server, wss, port, lan })
    })
    server.on('error', (err) => {
      if (err.code === 'EADDRINUSE') {
        resolve(startWebServer(port + 1))
      } else {
        reject(err)
      }
    })
  })
}

export function getLanIps() {
  const interfaces = os.networkInterfaces()
  const ips = []
  for (const iface of Object.values(interfaces)) {
    for (const entry of iface ?? []) {
      if (entry.family === 'IPv4' && !entry.internal) {
        ips.push(entry.address)
      }
    }
  }
  return ips
}
```

### test/run.mjs

```
/**
 * 0x0 CLI テストスイート
 * - Unit: コアロジック（ネットワーク不要）
 * - Storage: ファイルI/O（tmpdir 分離）
 * - CLI smoke: 全コマンドをサブプロセスで実行
 */

import assert from 'assert'
import fs from 'fs'
import path from 'path'
import os from 'os'
import { execSync } from 'child_process'
import { fileURLToPath } from 'url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const CLI_DIR = path.resolve(__dirname, '..')
const CLI = `node "${path.join(CLI_DIR, 'bin/0x0.js')}"`

// テスト用 tmpHome
const TMP_HOME = fs.mkdtempSync(path.join(os.tmpdir(), '0x0-test-'))
const ENV = { ...process.env, HOME: TMP_HOME, USERPROFILE: TMP_HOME, APPDATA: TMP_HOME }

// ─────────────────────────────────────────────
// ヘルパー
// ─────────────────────────────────────────────
let passed = 0
let failed = 0
const errors = []

function test(name, fn) {
  try {
    fn()
    console.log(`  ✓ ${name}`)
    passed++
  } catch (e) {
    console.log(`  ✗ ${name}`)
    console.log(`    ${e.message}`)
    failed++
    errors.push({ name, message: e.message })
  }
}

function section(title) {
  console.log(`\n── ${title}`)
}

function run(cmd, env = ENV) {
  return execSync(`${CLI} ${cmd}`, { env, cwd: CLI_DIR, encoding: 'utf8' })
}

// ─────────────────────────────────────────────
// 1. Unit: core/pin.js
// ─────────────────────────────────────────────
section('Unit: core/pin.js')
const { generatePin, hashPin } = await import('../src/core/pin.js')

test('generatePin() — デフォルト6文字', () => {
  const p = generatePin()
  assert.strictEqual(p.length, 6, `length=${p.length}`)
})

test('generatePin() — 指定長（4文字）', () => {
  const p = generatePin(4)
  assert.strictEqual(p.length, 4)
})

test('generatePin() — 指定長（16文字）', () => {
  const p = generatePin(16)
  assert.strictEqual(p.length, 16)
})

test('generatePin() — 16進数のみ', () => {
  for (let i = 0; i < 20; i++) {
    const p = generatePin(8)
    assert.match(p, /^[0-9a-f]+$/, `invalid chars: ${p}`)
  }
})

test('generatePin() — ランダム性（20回で重複なし）', () => {
  const pins = new Set(Array.from({ length: 20 }, () => generatePin()))
  assert(pins.size > 15, `too many duplicates: ${pins.size} unique`)
})

test('hashPin() — 確定的（同入力→同出力）', () => {
  assert.strictEqual(hashPin('a3f9'), hashPin('a3f9'))
})

test('hashPin() — 異なる入力→異なる出力', () => {
  assert.notStrictEqual(hashPin('a3f9'), hashPin('b72e'))
})

test('hashPin() — 64文字 hex', () => {
  assert.match(hashPin('test'), /^[0-9a-f]{64}$/)
})

// ─────────────────────────────────────────────
// 2. Unit: core/channel.js
// ─────────────────────────────────────────────
section('Unit: core/channel.js')
const { channelSecret } = await import('../src/core/channel.js')

test('channelSecret() — 32バイト Buffer', () => {
  const s = channelSecret('0x0-123-4567-8901', 'a3f9')
  assert(Buffer.isBuffer(s), 'not a Buffer')
  assert.strictEqual(s.length, 32)
})

test('channelSecret() — 確定的', () => {
  const a = channelSecret('0x0-123-4567-8901', 'a3f9')
  const b = channelSecret('0x0-123-4567-8901', 'a3f9')
  assert.strictEqual(a.toString('hex'), b.toString('hex'))
})

test('channelSecret() — 番号が違えば異なる', () => {
  const a = channelSecret('0x0-123-4567-8901', 'a3f9')
  const b = channelSecret('0x0-999-9999-9999', 'a3f9')
  assert.notStrictEqual(a.toString('hex'), b.toString('hex'))
})

test('channelSecret() — PINが違えば異なる', () => {
  const a = channelSecret('0x0-123-4567-8901', 'a3f9')
  const b = channelSecret('0x0-123-4567-8901', 'b72e')
  assert.notStrictEqual(a.toString('hex'), b.toString('hex'))
})

// ─────────────────────────────────────────────
// 3. Unit: core/message.js
// ─────────────────────────────────────────────
section('Unit: core/message.js')
const { createMessage, createPinMigrate, createPing, parseMessage } = await import('../src/core/message.js')

test('createMessage() — JSON 文字列', () => {
  const raw = createMessage('hello')
  const msg = JSON.parse(raw)
  assert.strictEqual(msg.type, 'message')
  assert.strictEqual(msg.content, 'hello')
  assert.strictEqual(msg.version, '1')
  assert(typeof msg.timestamp === 'number')
})

test('createPinMigrate() — JSON 文字列', () => {
  const raw = createPinMigrate('0x0-123-4567-8901', 'newpin1')
  const msg = JSON.parse(raw)
  assert.strictEqual(msg.type, 'pin_migrate')
  assert.strictEqual(msg.newPin, 'newpin1')
  assert.strictEqual(msg.newUri, '0x0://0x0-123-4567-8901/newpin1')
})

test('createPing() — JSON 文字列', () => {
  const msg = JSON.parse(createPing())
  assert.strictEqual(msg.type, 'ping')
})

test('parseMessage() — 正常パース', () => {
  const raw = createMessage('world')
  const msg = parseMessage(Buffer.from(raw))
  assert.strictEqual(msg.content, 'world')
  assert.strictEqual(msg.type, 'message')
})

test('parseMessage() — 不正JSON → null', () => {
  assert.strictEqual(parseMessage(Buffer.from('not json')), null)
})

test('parseMessage() — version/type なし → null', () => {
  assert.strictEqual(parseMessage(Buffer.from('{"foo":"bar"}')), null)
})

// ─────────────────────────────────────────────
// 4. Storage: queue.js（tmpdir で分離）
// ─────────────────────────────────────────────
section('Storage: queue.js')
const queueFile = path.join(TMP_HOME, '.0x0', 'queue.jsonl')
// os.homedir() が TMP_HOME を返すよう上書き（Node.js: HOME 環境変数を参照）
// 注: 別プロセスで実行しているため、直接importでは HOME が反映されない
// → subprocessでテスト

function runScript(script) {
  return execSync(`node --input-type=module`, {
    input: script,
    env: ENV,
    cwd: CLI_DIR,
    encoding: 'utf8'
  })
}

test('queue.append() — ファイル生成 & 内容確認', () => {
  const out = runScript(`
    import * as q from './src/storage/queue.js'
    const item = q.append({ type: 'contact', theirNumber: '0x0-111-2222-3333', pin: 'abcd', content: 'hello' })
    console.log(JSON.stringify(item))
  `)
  const item = JSON.parse(out.trim())
  assert.strictEqual(item.type, 'contact')
  assert.strictEqual(item.content, 'hello')
  assert(item.expiresAt > Date.now())
})

test('queue.loadAll() — 追加したアイテムが読める', () => {
  const out = runScript(`
    import * as q from './src/storage/queue.js'
    q.append({ type: 'pin', pinId: 'pin-123', content: 'test msg' })
    const items = q.loadAll()
    console.log(items.length)
  `)
  assert(parseInt(out.trim()) >= 1)
})

test('queue.remove() — 削除後は取得されない', () => {
  const out = runScript(`
    import * as q from './src/storage/queue.js'
    const item = q.append({ type: 'contact', theirNumber: 'x', pin: 'y', content: 'del-me' })
    q.remove(item.id)
    const remaining = q.loadAll().filter(i => i.id === item.id)
    console.log(remaining.length)
  `)
  assert.strictEqual(parseInt(out.trim()), 0)
})

test('queue.purgeExpired() — 期限切れは除外', () => {
  const out = runScript(`
    import * as q from './src/storage/queue.js'
    import fs from 'fs'
    import path from 'path'
    import os from 'os'
    // 期限切れアイテムを直接書き込む
    const file = path.join(os.homedir(), '.0x0', 'queue.jsonl')
    const expired = JSON.stringify({ id: 'expired-1', type: 'contact', content: 'old', timestamp: 0, expiresAt: 1 })
    fs.appendFileSync(file, expired + '\\n')
    q.purgeExpired()
    const items = q.loadAll().filter(i => i.id === 'expired-1')
    console.log(items.length)
  `)
  assert.strictEqual(parseInt(out.trim()), 0)
})

// ─────────────────────────────────────────────
// 5. Storage: pins.js
// ─────────────────────────────────────────────
section('Storage: pins.js')

test('pins.create() — 正常に生成される', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    const pin = p.create({ value: 'a1b2c3', label: 'test', expiry: 'none', expiresAt: null })
    console.log(JSON.stringify(pin))
  `)
  const pin = JSON.parse(out.trim())
  assert.strictEqual(pin.value, 'a1b2c3')
  assert.strictEqual(pin.label, 'test')
  assert.strictEqual(pin.isActive, true)
  assert.strictEqual(pin.type, 'direct')
})

test('pins.create() — lobby type', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    const pin = p.create({ value: 'lobby1', label: '', expiry: 'none', expiresAt: null, type: 'lobby' })
    console.log(pin.type)
  `)
  assert.strictEqual(out.trim(), 'lobby')
})

test('pins.getActive() — isActive: true のものだけ返す', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    p.create({ value: 'active1', label: '', expiry: 'none', expiresAt: null })
    p.create({ value: 'active2', label: '', expiry: 'none', expiresAt: null })
    const active = p.getActive()
    console.log(active.filter(x => x.value === 'active1' || x.value === 'active2').length)
  `)
  assert(parseInt(out.trim()) >= 2)
})

test('pins.revoke() — 無効化後は getActive に出ない', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    const pin = p.create({ value: 'revoke-me', label: '', expiry: 'none', expiresAt: null })
    p.revoke(pin.id)
    const active = p.getActive().filter(x => x.value === 'revoke-me')
    console.log(active.length)
  `)
  assert.strictEqual(parseInt(out.trim()), 0)
})

test('pins.rotate() — value が変わる', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    const pin = p.create({ value: 'rotate-me', label: '', expiry: 'none', expiresAt: null })
    p.rotate(pin.id, 'new-val')
    const updated = p.findById(pin.id)
    console.log(updated.value)
  `)
  assert.strictEqual(out.trim(), 'new-val')
})

test('pins.findByValue() — 存在するPINを返す', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    p.create({ value: 'findme11', label: '', expiry: 'none', expiresAt: null })
    const found = p.findByValue('findme11')
    console.log(found ? found.value : 'null')
  `)
  assert.strictEqual(out.trim(), 'findme11')
})

test('pins.expiresAt — 期限切れは getActive に出ない', () => {
  const out = runScript(`
    import * as p from './src/storage/pins.js'
    p.create({ value: 'expired2', label: '', expiry: '1h', expiresAt: 1 }) // 過去
    const active = p.getActive().filter(x => x.value === 'expired2')
    console.log(active.length)
  `)
  assert.strictEqual(parseInt(out.trim()), 0)
})

// ─────────────────────────────────────────────
// 6. Storage: messages.js
// ─────────────────────────────────────────────
section('Storage: messages.js')

test('messages.append() & list() — 通常スレッド', () => {
  const out = runScript(`
    import * as m from './src/storage/messages.js'
    m.append('testpin1', { from: 'peer', content: 'hello world', isMine: false })
    m.append('testpin1', { from: 'me', content: 'reply', isMine: true })
    const msgs = m.list('testpin1')
    console.log(msgs.length + ' ' + msgs[0].content)
  `)
  const [count, first] = out.trim().split(' ')
  assert.strictEqual(parseInt(count), 2)
  assert.strictEqual(first, 'hello')
})

test('messages.append() — pubKeyHex サブスレッド', () => {
  const out = runScript(`
    import * as m from './src/storage/messages.js'
    m.append('lobbypin1', { from: 'peer', content: 'sub msg', isMine: false, pubKeyHex: 'abc123def456' })
    const msgs = m.list('lobbypin1', 100, 'abc123def456')
    console.log(msgs.length + ' ' + (msgs[0]?.content || 'none'))
  `)
  const [count, content] = out.trim().split(' ')
  assert.strictEqual(parseInt(count), 1)
  assert.strictEqual(content, 'sub')
})

test('messages.listLobbyThreads() — サブスレッド一覧', () => {
  const out = runScript(`
    import * as m from './src/storage/messages.js'
    m.append('lpin2', { from: 'p', content: 'msg1', isMine: false, pubKeyHex: 'aaa111bbb222' })
    m.append('lpin2', { from: 'p', content: 'msg2', isMine: false, pubKeyHex: 'ccc333ddd444' })
    const threads = m.listLobbyThreads('lpin2')
    console.log(threads.length)
  `)
  assert(parseInt(out.trim()) >= 2)
})

test('messages.getLatest() — 最後のメッセージを返す', () => {
  const out = runScript(`
    import * as m from './src/storage/messages.js'
    m.append('latestpin', { from: 'p', content: 'first', isMine: false })
    m.append('latestpin', { from: 'p', content: 'last', isMine: false })
    const latest = m.getLatest('latestpin')
    console.log(latest?.content)
  `)
  assert.strictEqual(out.trim(), 'last')
})

test('messages.countUnread() — 未読数カウント', () => {
  const out = runScript(`
    import * as m from './src/storage/messages.js'
    m.append('unreadpin', { from: 'p', content: 'a', isMine: false })
    m.append('unreadpin', { from: 'p', content: 'b', isMine: false })
    m.append('unreadpin', { from: 'me', content: 'c', isMine: true })
    console.log(m.countUnread('unreadpin'))
  `)
  assert.strictEqual(parseInt(out.trim()), 2)
})

// ─────────────────────────────────────────────
// 7. CLI smoke tests
// ─────────────────────────────────────────────
section('CLI smoke: init / whoami')

test('0x0 init — 初期化成功', () => {
  const out = run('init')
  assert.match(out, /0x0-\d{3}-\d{4}-\d{4}/, `output: ${out}`)
})

test('0x0 whoami — 番号が表示される', () => {
  const out = run('whoami')
  assert.match(out, /0x0-\d{3}-\d{4}-\d{4}/)
})

test('0x0 whoami — PINリストが表示される', () => {
  const out = run('whoami')
  assert.match(out, /pins?/, `output: ${out}`)
})

section('CLI smoke: pin')

test('0x0 pin new — PINが作成される', () => {
  const out = run('pin new --label smoketest')
  assert.match(out, /[0-9a-f]{4,16}/, `output: ${out}`)
})

test('0x0 pin list — 作成したPINが出る', () => {
  const out = run('pin list')
  assert.match(out, /smoketest|[0-9a-f]{4,}/, `output: ${out}`)
})

test('0x0 pin new --public — lobby PINが作成される', () => {
  const out = run('pin new --public --label publicpin')
  assert.match(out, /[0-9a-f]{4,16}/, `output: ${out}`)
})

section('CLI smoke: inbox / read / queue / requests')

test('0x0 inbox — エラーなし', () => {
  const out = run('inbox')
  assert(typeof out === 'string')
})

test('0x0 inbox --json — JSON配列を返す', () => {
  const out = run('inbox --json')
  const data = JSON.parse(out)
  assert(Array.isArray(data), 'not an array')
})

test('0x0 queue — エラーなし（empty）', () => {
  const out = run('queue')
  assert.match(out, /pending/, `output: ${out}`)
})

test('0x0 requests — エラーなし', () => {
  const out = run('requests')
  assert(typeof out === 'string')
})

test('0x0 requests — lobby PINが表示される', () => {
  const out = run('requests')
  assert.match(out, /publicpin|request|public/, `output: ${out}`)
})

section('CLI smoke: contact')

test('0x0 contact list — エラーなし', () => {
  const out = run('contact list')
  assert(typeof out === 'string')
})

test('0x0 contact add — コンタクト追加', () => {
  // 架空の番号に追加（P2P接続はしない）
  const out = run('contact add 0x0-999-1234-5678 a3f9 --label testcontact')
  assert(typeof out === 'string')
})

test('0x0 contact list — 追加したコンタクトが出る', () => {
  const out = run('contact list')
  assert.match(out, /testcontact|0x0-999/, `output: ${out}`)
})

section('CLI smoke: qr')

test('0x0 qr <pin> — QRコードが表示される', () => {
  // まず pin を取得
  const listOut = run('inbox --json')
  const pins = JSON.parse(listOut)
  if (pins.length === 0) {
    console.log('    (skip: no pins)')
    passed++
    return
  }
  const pin = pins[0].value
  const out = run(`qr ${pin}`)
  assert(out.length > 10, 'QR output too short')
})

section('CLI smoke: help / version')

test('0x0 --help — ヘルプが表示される', () => {
  const out = run('--help')
  assert.match(out, /Commands:/)
})

test('0x0 --version — バージョンが表示される', () => {
  const out = run('--version')
  assert.match(out, /\d+\.\d+\.\d+/)
})

// ─────────────────────────────────────────────
// 結果サマリ
// ─────────────────────────────────────────────
console.log('\n' + '─'.repeat(50))
console.log(`結果: ${passed} passed, ${failed} failed`)

if (errors.length > 0) {
  console.log('\n失敗したテスト:')
  for (const e of errors) {
    console.log(`  ✗ ${e.name}`)
    console.log(`    ${e.message}`)
  }
}

// クリーンアップ
try { fs.rmSync(TMP_HOME, { recursive: true, force: true }) } catch {}

if (failed > 0) process.exit(1)
```

### web-ui/index.html

```html
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>0x0</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Noto+Sans+JP:wght@300;400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/src/styles/main.css">
</head>
<body>
  <div id="app"></div>
  <script type="module" src="/src/main.ts"></script>
</body>
</html>
```

### web-ui/src/main.ts

```typescript
import { ws } from './ws.js'

// ===== State =====
interface PinEntry {
  id: string
  value: string
  label: string
  expiry: string
  expiresAt: number | null
  messageCount: number
  unread: number
  latest: { content: string; timestamp: number; isMine: boolean } | null
  type?: string
}

interface Contact {
  id: string
  theirNumber: string
  theirPin: string
  label: string
  createdAt: number
  messageCount: number
  unread: number
  latest: { content: string; timestamp: number; isMine: boolean } | null
}

interface Message {
  id?: string
  localId?: string
  content: string
  isMine: boolean
  timestamp: number
  from?: string
  status?: 'queued' | 'delivered'
}

interface State {
  number: string
  inbox: PinEntry[]
  contacts: Contact[]
  activePin: PinEntry | null
  activeContact: Contact | null
  messages: Record<string, Message[]>
  contactMessages: Record<string, Message[]>
  peerStatus: Record<string, 'connected' | 'disconnected' | 'connecting'>
  theme: 'dark' | 'light'
  screen: 'welcome' | 'chat' | 'newPin' | 'pinMenu' | 'connect' | 'agentExport' | 'requests' | 'requestChat'
  lobbyThreads: Record<string, { pubKeyHex: string; shortKey: string; latest: Message | null; count: number }[]>
  activeLobbyKey: string | null   // 選択中の接続者 pubKeyHex
  newPinValue: string
  newPinExpiry: string
  newPinCustomNum: string
  newPinCustomUnit: 'h' | 'd' | 'w'
  newPinIsLobby: boolean
}

const state: State = {
  number: '',
  inbox: [],
  contacts: [],
  activePin: null,
  activeContact: null,
  messages: {},
  contactMessages: {},
  peerStatus: {},
  theme: 'dark',
  screen: 'welcome',
  newPinValue: randomPin(),
  lobbyThreads: {},
  activeLobbyKey: null,
  newPinExpiry: 'none',
  newPinCustomNum: '6',
  newPinCustomUnit: 'h',
  newPinIsLobby: false
}

function randomPin() {
  return Math.floor(Math.random() * 65536).toString(16).padStart(4, '0')
}

// ===== Render =====
function render() {
  const app = document.getElementById('app')!
  app.innerHTML = buildApp()
  attachEvents()
}

function buildApp() {
  return `
    <div class="topbar">
      <span class="topbar-logo">0x0</span>
      <button class="theme-toggle" id="theme-toggle">
        // ${state.theme === 'dark' ? 'dark' : 'light'}
      </button>
    </div>
    <div class="main-area">
      ${buildSidebar()}
      <div class="panel ${state.screen !== 'welcome' ? 'active' : ''}">
        ${buildPanel()}
      </div>
    </div>
  `
}

function buildSidebar() {
  const requestPins = state.inbox.filter(p => p.type === 'lobby')
  const inboxPins = state.inbox.filter(p => p.type !== 'lobby')
  const contacts = state.contacts
  return `
    <div class="sidebar">
      <div class="number-section">
        <div class="section-label">// my_number</div>
        <div class="my-number" id="my-number">${state.number || '...'}</div>
        <div class="number-actions">
          <button class="pill-btn" id="btn-copy">// COPY</button>
          <button class="pill-btn" id="btn-renew">// RENEW</button>
        </div>
      </div>
      ${requestPins.length > 0 ? `
      <div class="inbox-section">
        <div style="padding: 12px 20px 6px">
          <div class="section-label">// requests</div>
        </div>
        ${requestPins.map(pin => buildRequestsItem(pin)).join('')}
      </div>
      ` : ''}
      <div class="inbox-section">
        <div style="padding: 12px 20px 6px">
          <div class="section-label">// inbox</div>
        </div>
        ${inboxPins.map(pin => buildInboxItem(pin)).join('')}
      </div>
      <button class="new-pin-btn" id="btn-new-pin">+ // NEW_PIN</button>
      <div class="contacts-section">
        <div style="padding: 12px 20px 6px; display:flex; justify-content:space-between; align-items:center">
          <div class="section-label">// contacts</div>
          <button class="pill-btn" id="btn-connect">+ CONNECT</button>
        </div>
        ${contacts.length === 0
          ? `<div style="padding:8px 20px; font-size:11px; opacity:0.4">// no contacts yet</div>`
          : contacts.map(c => buildContactItem(c)).join('')}
      </div>
    </div>
  `
}

function buildRequestsItem(pin: PinEntry) {
  const isActive = state.activePin?.id === pin.id && (state.screen === 'requests' || state.screen === 'requestChat')
  const threads = state.lobbyThreads[pin.id] || []
  const pending = threads.length
  const totalUnread = threads.reduce((s, t) => s + t.count, 0)
  const preview = pending > 0
    ? `${pending} 件の差出人`
    : '(待機中)'

  return `
    <div class="inbox-item ${isActive ? 'active' : ''}" data-pin-id="${pin.id}">
      <div class="peer-dot"></div>
      <div class="inbox-pin">${escapeHtml(pin.value)}</div>
      <div class="inbox-info">
        <div class="inbox-label">${escapeHtml(pin.label || '(公開用)')}</div>
        <div class="inbox-preview">${escapeHtml(preview)}</div>
      </div>
      <div class="inbox-meta">
        <div class="inbox-badge" data-count="${totalUnread}">${totalUnread || ''}</div>
      </div>
    </div>
  `
}

function buildInboxItem(pin: PinEntry) {
  const isActive = state.activePin?.id === pin.id && state.screen === 'chat'
  const status = state.peerStatus[pin.id] || 'disconnected'
  const time = pin.latest ? formatTime(pin.latest.timestamp) : ''
  const preview = pin.latest
    ? pin.latest.content.slice(0, 35) + (pin.latest.content.length > 35 ? '…' : '')
    : '(no messages)'

  return `
    <div class="inbox-item ${isActive ? 'active' : ''}" data-pin-id="${pin.id}">
      <div class="peer-dot ${status === 'connected' ? 'connected' : ''}"></div>
      <div class="inbox-pin">${escapeHtml(pin.value)}</div>
      <div class="inbox-info">
        <div class="inbox-label">${escapeHtml(pin.label || '(no label)')}</div>
        <div class="inbox-preview">${escapeHtml(preview)}</div>
      </div>
      <div class="inbox-meta">
        <div class="inbox-time">${time}</div>
        <div class="inbox-badge" data-count="${pin.unread}">${pin.unread || ''}</div>
      </div>
    </div>
  `
}

function buildContactItem(c: Contact) {
  const isActive = state.activeContact?.id === c.id && state.screen === 'chat'
  const status = state.peerStatus[c.id] || 'disconnected'
  const time = c.latest ? formatTime(c.latest.timestamp) : ''
  const preview = c.latest
    ? c.latest.content.slice(0, 35) + (c.latest.content.length > 35 ? '…' : '')
    : '(no messages)'

  return `
    <div class="inbox-item ${isActive ? 'active' : ''}" data-contact-id="${c.id}">
      <div class="peer-dot ${status === 'connected' ? 'connected' : ''}"></div>
      <div class="inbox-pin">${escapeHtml(c.theirPin)}</div>
      <div class="inbox-info">
        <div class="inbox-label">${escapeHtml(c.label || c.theirNumber)}</div>
        <div class="inbox-preview">${escapeHtml(preview)}</div>
      </div>
      <div class="inbox-meta">
        <div class="inbox-time">${time}</div>
        <div class="inbox-badge" data-count="${c.unread}">${c.unread || ''}</div>
      </div>
    </div>
  `
}

function buildPanel() {
  switch (state.screen) {
    case 'welcome':      return buildWelcome()
    case 'chat':         return buildChat()
    case 'newPin':       return buildNewPin()
    case 'pinMenu':      return buildPinMenu()
    case 'connect':      return buildConnect()
    case 'agentExport':  return buildAgentExport()
    case 'requests':     return buildRequests()
    case 'requestChat':  return buildRequestChat()
  }
}

function buildWelcome() {
  return `
    <div class="welcome">
      <pre class="welcome-logo">
 ██████╗ ██╗  ██╗██████╗
██╔═══██╗╚██╗██╔╝██╔══██╗
██║   ██║ ╚███╔╝ ██║  ██║
██║   ██║ ██╔██╗ ██║  ██║
╚██████╔╝██╔╝ ██╗██████╔╝
 ╚═════╝ ╚═╝  ╚═╝╚═════╝</pre>
      <div class="welcome-hint">// select a pin from inbox to start chatting</div>
    </div>
  `
}

function buildChat() {
  const pin = state.activePin
  const contact = state.activeContact
  const msgs = pin
    ? (state.messages[pin.id] || [])
    : (contact ? (state.contactMessages[contact.id] || []) : [])
  const statusKey = pin ? pin.id : (contact?.id || '')
  const status = state.peerStatus[statusKey] || 'disconnected'

  const name = escapeHtml(pin
    ? (pin.label || pin.value)
    : (contact ? (contact.label || contact.theirNumber) : ''))
  const sub = pin
    ? `// pin: ${escapeHtml(pin.value)} &nbsp;·&nbsp; ${escapeHtml(status)}`
    : (contact ? `// ${escapeHtml(contact.theirNumber)} &nbsp;·&nbsp; pin: ${escapeHtml(contact.theirPin)} &nbsp;·&nbsp; ${escapeHtml(status)}` : '')

  return `
    <div style="display:flex;flex-direction:column;height:100%">
      <div class="chat-header">
        <div style="flex:1">
          <div class="chat-name">${name}</div>
          <div class="chat-pin-label">${sub}</div>
        </div>
        ${pin ? `<button class="chat-menu-btn" id="btn-pin-menu">⋯</button>` : `<button class="chat-menu-btn" id="btn-contact-remove" title="削除">✕</button>`}
      </div>
      <div class="messages-area" id="messages-area">
        ${msgs.map(m => buildMessage(m)).join('')}
      </div>
      <div class="chat-input-area">
        <textarea
          class="chat-input"
          id="chat-input"
          placeholder="メッセージ..."
          rows="1"
        ></textarea>
        <button class="send-btn" id="btn-send">▶</button>
      </div>
    </div>
  `
}

function buildMessage(msg: Message) {
  const cls = msg.isMine ? 'mine' : 'theirs'
  const time = new Date(msg.timestamp).toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })

  let statusHtml = ''
  if (msg.isMine) {
    if (msg.status === 'queued') {
      statusHtml = '<span class="msg-status-queued"> // waiting…</span>'
    } else if (msg.status === 'delivered') {
      statusHtml = '<span class="msg-status-delivered"> ✓</span>'
    }
  }

  return `
    <div class="msg ${cls}" data-local-id="${msg.localId || ''}">
      <div class="msg-bubble">${escapeHtml(msg.content)}</div>
      <div class="msg-time">${time}${statusHtml}</div>
    </div>
  `
}

function buildNewPin() {
  const expiryOpts = [
    { value: 'none', label: 'なし' },
    { value: '24h',  label: '24h' },
    { value: '1w',   label: '1週間' },
    { value: 'once', label: '1回のみ' },
    { value: 'custom', label: 'カスタム' },
  ]
  const isCustom = state.newPinExpiry === 'custom'
  return `
    <div class="newpin-panel">
      <div class="section-label">// new_pin</div>
      <div class="pin-display">
        <div class="pin-value" id="new-pin-display">${state.newPinValue}</div>
        <div class="pin-hint">相手に渡すPINです</div>
      </div>
      <div class="form-group">
        <div class="form-label">// label（任意）</div>
        <input class="form-input" id="pin-label-input" type="text" placeholder="例: フリマ用、田中さん...">
      </div>
      <div class="form-group">
        <div class="form-label">// expiry</div>
        <div class="expiry-grid">
          ${expiryOpts.map(o => `
            <button class="expiry-opt ${state.newPinExpiry === o.value ? 'selected' : ''}"
              data-expiry="${o.value}">${o.label}</button>
          `).join('')}
        </div>
        ${isCustom ? `
        <div class="expiry-custom">
          <input class="expiry-custom-num" id="expiry-custom-num" type="number" min="1" max="999"
            value="${state.newPinCustomNum}">
          <select class="expiry-custom-unit" id="expiry-custom-unit">
            <option value="h" ${state.newPinCustomUnit === 'h' ? 'selected' : ''}>時間</option>
            <option value="d" ${state.newPinCustomUnit === 'd' ? 'selected' : ''}>日</option>
            <option value="w" ${state.newPinCustomUnit === 'w' ? 'selected' : ''}>週間</option>
          </select>
        </div>
        ` : ''}
      </div>
      <div class="form-group">
        <div class="form-label">// type</div>
        <div class="expiry-grid" style="grid-template-columns: 1fr 1fr">
          <button class="expiry-opt ${!state.newPinIsLobby ? 'selected' : ''}" id="type-direct">通常</button>
          <button class="expiry-opt ${state.newPinIsLobby ? 'selected' : ''}" id="type-lobby">公開用</button>
        </div>
        ${state.newPinIsLobby ? `<div style="padding:6px 0; font-size:10px; color:var(--text-muted)">// 名刺・SNS公開用。メッセージは requests に届き、返信した時点で専用受信箱に昇格します</div>` : ''}
      </div>
      <button class="ghost-btn" id="btn-regen-pin">// GENERATE_NEW →</button>
      <button class="primary-btn" id="btn-save-pin">// SAVE_AND_USE →</button>
    </div>
  `
}

function buildConnect() {
  return `
    <div class="newpin-panel">
      <div class="section-label">// connect_to_peer</div>
      <div class="form-group">
        <div class="form-label">// their_number</div>
        <input class="form-input" id="connect-number" type="text" placeholder="0x0-NNN-NNNN-NNNN" autocomplete="off">
      </div>
      <div class="form-group">
        <div class="form-label">// pin</div>
        <input class="form-input" id="connect-pin" type="text" placeholder="a3f9" maxlength="16" autocomplete="off">
      </div>
      <div class="form-group">
        <div class="form-label">// label（任意）</div>
        <input class="form-input" id="connect-label" type="text" placeholder="例: 田中さん">
      </div>
      <button class="primary-btn" id="btn-do-connect">// CONNECT →</button>
    </div>
  `
}

function buildPinMenu() {
  const pin = state.activePin!
  return `
    <div class="menu-panel">
      <div class="menu-pin-header">
        <div class="menu-pin-name">${escapeHtml(pin.label || pin.value)}</div>
        <div class="menu-pin-sub">// pin: ${escapeHtml(pin.value)}</div>
      </div>
      <div class="menu-section-label">// pin_settings</div>
      <div class="menu-item" id="menu-rotate">
        <div>
          <div class="menu-item-label">PINを変更する</div>
          <div class="menu-item-sub">新しいPINを生成して渡し直す</div>
        </div>
        <div class="menu-item-arrow">›</div>
      </div>
      <div class="menu-item" id="menu-label">
        <div>
          <div class="menu-item-label">ラベルを編集</div>
          <div class="menu-item-sub">現在: ${escapeHtml(pin.label || '(なし)')}</div>
        </div>
        <div class="menu-item-arrow">›</div>
      </div>
      <div class="menu-section-label">// integrations</div>
      <div class="menu-item" id="menu-agent-export">
        <div>
          <div class="menu-item-label">エージェント接続</div>
          <div class="menu-item-sub">AIエージェント向けの接続設定を書き出す</div>
        </div>
        <div class="menu-item-arrow">›</div>
      </div>
      <div class="menu-section-label">// danger_zone</div>
      <div class="menu-item danger" id="menu-revoke">
        <div>
          <div class="menu-item-label">このPINを今すぐ無効化</div>
          <div class="menu-item-sub">相手からの受信が即時停止される</div>
        </div>
        <div class="menu-item-arrow">›</div>
      </div>
      <div style="padding: 16px 24px">
        <button class="ghost-btn" id="menu-back">← back</button>
      </div>
    </div>
  `
}

function buildRequests() {
  const pin = state.activePin!
  const threads = state.lobbyThreads[pin.id] || []
  return `
    <div class="menu-panel">
      <div class="menu-pin-header">
        <div class="menu-pin-name">// requests</div>
        <div class="menu-pin-sub">pin: ${escapeHtml(pin.value)} · ${threads.length} 件</div>
      </div>
      ${threads.length === 0
        ? `<div style="padding:16px 24px; font-size:11px; opacity:0.4">// no requests yet</div>`
        : threads.map(t => `
          <div class="menu-item request-thread-item" data-pubkey="${escapeHtml(t.pubKeyHex)}">
            <div>
              <div class="menu-item-label" style="font-family:var(--mono); font-size:11px">${escapeHtml(t.shortKey)}…</div>
              <div class="menu-item-sub">${t.latest ? escapeHtml(t.latest.content?.slice(0, 40) || '') : '(no messages)'}</div>
            </div>
            <div class="inbox-badge" data-count="${t.count}">${t.count || ''}</div>
          </div>
        `).join('')}
      <div style="padding: 16px 24px">
        <button class="ghost-btn" id="requests-back">← back</button>
      </div>
    </div>
  `
}

function buildRequestChat() {
  const pin = state.activePin!
  const pubKeyHex = state.activeLobbyKey!
  const shortKey = pubKeyHex.slice(0, 16)
  const msgs = (state.messages[pin.id + ':' + shortKey]) || []
  return `
    <div style="display:flex;flex-direction:column;height:100%">
      <div class="chat-header">
        <div style="flex:1">
          <div class="chat-name">${escapeHtml(shortKey)}…</div>
          <div class="chat-pin-label">// request · pin: ${escapeHtml(pin.value)}</div>
        </div>
        <button class="chat-menu-btn" id="requests-chat-back" title="戻る">✕</button>
      </div>
      <div class="messages-area" id="messages-area">
        ${msgs.map(m => `
          <div class="msg ${m.isMine ? 'mine' : 'theirs'}">
            <div class="msg-bubble">${escapeHtml(m.content || '')}</div>
          </div>
        `).join('')}
      </div>
      <div class="chat-input-area">
        <textarea class="chat-input" id="request-chat-input" placeholder="返信すると承認されます..." rows="1"></textarea>
        <button class="send-btn" id="request-send-btn">▶</button>
      </div>
    </div>
  `
}

function buildAgentExport() {
  const pin = state.activePin!
  const config = {
    provider: '0x0',
    number: state.number,
    pin: pin.value,
    command: `npx 0x0-cli pipe ${state.number} ${pin.value}`
  }
  const json = JSON.stringify(config, null, 2)

  return `
    <div class="menu-panel">
      <div class="menu-pin-header">
        <div class="menu-pin-name">// agent_connect</div>
        <div class="menu-pin-sub">pin: ${escapeHtml(pin.value)}${pin.label ? ' &nbsp;·&nbsp; ' + escapeHtml(pin.label) : ''}</div>
      </div>
      <div class="agent-export-body">
        <div class="agent-export-desc">
          AIエージェント（OpenClaw等）がこのPINで接続するための設定です。<br>
          以下の設定をエージェントのconfig（openclaw.json等）に貼り付けてください。
        </div>
        <div class="agent-config-block">
          <pre id="agent-config-pre">${escapeHtml(json)}</pre>
        </div>
        <div class="agent-export-actions">
          <button class="primary-btn" id="btn-copy-config">// COPY CONFIG →</button>
          <div class="agent-copy-hint" id="agent-copy-hint"></div>
        </div>
        <div class="agent-export-hint">
          <div>// how to use</div>
          <div style="margin-top:8px;opacity:0.6;font-size:0.78rem">
            1. エージェントが <code>command</code> を子プロセスとして起動する<br>
            2. stdin に JSON コマンドを送る<br>
            3. stdout から JSON イベントを受け取る<br>
            4. 詳細: <a href="https://0x0.contact/doc#openclaw" target="_blank" style="color:#888">0x0.contact/doc</a>
          </div>
        </div>
      </div>
      <div style="padding: 16px 24px">
        <button class="ghost-btn" id="agent-export-back">← back</button>
      </div>
    </div>
  `
}

// ===== Events =====
function attachEvents() {
  // Theme
  document.getElementById('theme-toggle')?.addEventListener('click', () => {
    state.theme = state.theme === 'dark' ? 'light' : 'dark'
    document.documentElement.classList.toggle('light', state.theme === 'light')
    render()
  })

  // Copy number
  document.getElementById('btn-copy')?.addEventListener('click', () => {
    navigator.clipboard.writeText(state.number).catch(() => {})
  })

  // Renew number
  document.getElementById('btn-renew')?.addEventListener('click', () => {
    if (confirm('番号を再発行しますか？全てのPINが無効になります。')) {
      ws.send('number.renew')
    }
  })

  // New PIN screen
  document.getElementById('btn-new-pin')?.addEventListener('click', () => {
    state.screen = 'newPin'
    state.newPinValue = randomPin()
    render()
  })

  // Connect screen
  document.getElementById('btn-connect')?.addEventListener('click', () => {
    state.screen = 'connect'
    state.activePin = null
    state.activeContact = null
    render()
  })

  // Inbox items
  document.querySelectorAll('.inbox-item[data-pin-id]').forEach(el => {
    el.addEventListener('click', () => {
      const pinId = (el as HTMLElement).dataset.pinId!
      const pin = state.inbox.find(p => p.id === pinId)
      if (!pin) return
      state.activePin = pin
      state.activeContact = null
      // 公開用PINはリクエスト一覧へ
      if (pin.type === 'lobby') {
        state.screen = 'requests'
        render()
        ws.send('messages.list', { pinId })
      } else {
        state.screen = 'chat'
        render()
        ws.send('messages.list', { pinId })
        scrollToBottom()
      }
    })
  })

  // Contact items
  document.querySelectorAll('.inbox-item[data-contact-id]').forEach(el => {
    el.addEventListener('click', () => {
      const contactId = (el as HTMLElement).dataset.contactId!
      const contact = state.contacts.find(c => c.id === contactId)
      if (!contact) return
      state.activeContact = contact
      state.activePin = null
      state.screen = 'chat'
      render()
      ws.send('chat.start', { theirNumber: contact.theirNumber, theirPin: contact.theirPin, label: contact.label })
      scrollToBottom()
    })
  })

  // PIN menu
  document.getElementById('btn-pin-menu')?.addEventListener('click', () => {
    state.screen = 'pinMenu'
    render()
  })

  // Contact remove
  document.getElementById('btn-contact-remove')?.addEventListener('click', () => {
    if (!state.activeContact) return
    if (confirm(`${state.activeContact.label || state.activeContact.theirNumber} を削除しますか？`)) {
      ws.send('contact.remove', { contactId: state.activeContact.id })
      state.activeContact = null
      state.screen = 'welcome'
      render()
    }
  })

  // Chat send
  const input = document.getElementById('chat-input') as HTMLTextAreaElement
  const sendFn = () => {
    const content = input?.value.trim()
    if (!content) return

    if (state.activePin) {
      const pinId = state.activePin.id
      const localId = crypto.randomUUID()

      if (!state.messages[pinId]) state.messages[pinId] = []
      state.messages[pinId].push({ localId, content, isMine: true, timestamp: Date.now(), status: 'queued' })

      ws.send('message.send', { pinId, content, localId })
      render()
      scrollToBottom()
    } else if (state.activeContact) {
      ws.send('contact.message.send', { contactId: state.activeContact.id, content })
    }

    input.value = ''
    input.style.height = 'auto'
  }

  document.getElementById('btn-send')?.addEventListener('click', sendFn)
  input?.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendFn()
    }
  })
  input?.addEventListener('input', () => {
    if (input) {
      input.style.height = 'auto'
      input.style.height = Math.min(input.scrollHeight, 100) + 'px'
    }
  })

  // New PIN expiry
  document.querySelectorAll('.expiry-opt').forEach(btn => {
    btn.addEventListener('click', () => {
      state.newPinExpiry = (btn as HTMLElement).dataset.expiry || 'none'
      render()
    })
  })
  document.getElementById('expiry-custom-num')?.addEventListener('input', e => {
    state.newPinCustomNum = (e.target as HTMLInputElement).value
  })
  document.getElementById('expiry-custom-unit')?.addEventListener('change', e => {
    state.newPinCustomUnit = (e.target as HTMLSelectElement).value as 'h' | 'd' | 'w'
  })
  document.getElementById('type-direct')?.addEventListener('click', () => {
    state.newPinIsLobby = false; render()
  })
  document.getElementById('type-lobby')?.addEventListener('click', () => {
    state.newPinIsLobby = true; render()
  })

  // Regen PIN
  document.getElementById('btn-regen-pin')?.addEventListener('click', () => {
    state.newPinValue = randomPin()
    const el = document.getElementById('new-pin-display')
    if (el) glitch(el, state.newPinValue)
  })

  // Save PIN
  document.getElementById('btn-save-pin')?.addEventListener('click', () => {
    const label = (document.getElementById('pin-label-input') as HTMLInputElement)?.value.trim() || ''
    const num = (document.getElementById('expiry-custom-num') as HTMLInputElement)?.value || state.newPinCustomNum
    const unit = (document.getElementById('expiry-custom-unit') as HTMLSelectElement)?.value || state.newPinCustomUnit
    const expiry = state.newPinExpiry === 'custom'
      ? `${num}${unit}`
      : state.newPinExpiry
    ws.send('pin.create', { label, expiry, type: state.newPinIsLobby ? 'lobby' : 'direct' })
    state.screen = 'welcome'
    state.newPinExpiry = 'none'
    state.newPinIsLobby = false
    render()
  })

  // Connect form submit
  document.getElementById('btn-do-connect')?.addEventListener('click', () => {
    const theirNumber = (document.getElementById('connect-number') as HTMLInputElement)?.value.trim()
    const theirPin = (document.getElementById('connect-pin') as HTMLInputElement)?.value.trim()
    const label = (document.getElementById('connect-label') as HTMLInputElement)?.value.trim() || ''
    if (!theirNumber || !theirPin) return
    ws.send('chat.start', { theirNumber, theirPin, label })
  })

  // PIN menu actions
  document.getElementById('menu-rotate')?.addEventListener('click', () => {
    if (!state.activePin) return
    ws.send('pin.rotate', { pinId: state.activePin.id })
    state.screen = 'welcome'
    state.activePin = null
    render()
  })

  document.getElementById('menu-revoke')?.addEventListener('click', () => {
    if (!state.activePin) return
    ws.send('pin.revoke', { pinId: state.activePin.id })
    state.screen = 'welcome'
    state.activePin = null
    render()
  })

  document.getElementById('menu-back')?.addEventListener('click', () => {
    state.screen = 'chat'
    render()
  })

  document.getElementById('menu-agent-export')?.addEventListener('click', () => {
    state.screen = 'agentExport'
    render()
  })

  document.getElementById('agent-export-back')?.addEventListener('click', () => {
    state.screen = 'pinMenu'
    render()
  })

  document.getElementById('btn-copy-config')?.addEventListener('click', () => {
    const pre = document.getElementById('agent-config-pre')
    const hint = document.getElementById('agent-copy-hint')
    if (!pre) return
    navigator.clipboard.writeText(pre.textContent || '').then(() => {
      if (hint) { hint.textContent = '// copied!'; setTimeout(() => { if (hint) hint.textContent = '' }, 2000) }
    }).catch(() => {})
  })

  document.getElementById('menu-label')?.addEventListener('click', () => {
    const newLabel = prompt('新しいラベル:', state.activePin?.label || '')
    if (newLabel !== null && state.activePin) {
      ws.send('pin.label', { pinId: state.activePin.id, label: newLabel })
    }
  })

  // Requests: 差出人クリックで個別チャット
  document.querySelectorAll('.request-thread-item').forEach(el => {
    el.addEventListener('click', () => {
      const pubKeyHex = (el as HTMLElement).dataset.pubkey!
      if (!pubKeyHex || !state.activePin) return
      const shortKey = pubKeyHex.slice(0, 16)
      if (!state.messages[state.activePin.id + ':' + shortKey]) {
        state.messages[state.activePin.id + ':' + shortKey] = []
      }
      state.activeLobbyKey = pubKeyHex
      state.screen = 'requestChat'
      render()
      scrollToBottom()
    })
  })

  document.getElementById('requests-back')?.addEventListener('click', () => {
    state.screen = 'welcome'
    state.activePin = null
    render()
  })

  document.getElementById('requests-chat-back')?.addEventListener('click', () => {
    state.screen = 'requests'
    state.activeLobbyKey = null
    render()
  })

  // Request chat: メッセージ送信（返信 = 承認）
  const requestSendBtn = document.getElementById('request-send-btn')
  const requestChatInput = document.getElementById('request-chat-input') as HTMLTextAreaElement | null
  requestSendBtn?.addEventListener('click', () => sendRequestMessage())
  requestChatInput?.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendRequestMessage() }
  })

  function sendRequestMessage() {
    const input = document.getElementById('request-chat-input') as HTMLTextAreaElement | null
    const content = input?.value.trim()
    if (!content || !state.activePin || !state.activeLobbyKey) return
    const pin = state.activePin
    const pubKeyHex = state.activeLobbyKey
    const shortKey = pubKeyHex.slice(0, 16)
    const localId = String(Date.now())
    const key = pin.id + ':' + shortKey
    const msgs = state.messages[key] || []
    msgs.push({ localId, content, isMine: true, timestamp: Date.now(), status: 'queued' })
    state.messages[key] = msgs
    ws.send('message.send', { pinId: pin.id, content, pubKeyHex, localId })
    if (input) { input.value = ''; input.style.height = 'auto' }
    render()
    scrollToBottom()
  }
}

// ===== WebSocket Events =====
ws.on('init', (msg: unknown) => {
  const m = msg as { data: { number: string; inbox: PinEntry[]; contacts: Contact[]; prefs: { theme: string } } }
  state.number = m.data.number
  state.inbox = m.data.inbox
  state.contacts = m.data.contacts || []
  if (m.data.prefs?.theme === 'light') {
    state.theme = 'light'
    document.documentElement.classList.add('light')
  }
  render()
  glitchNumber()
})

ws.on('inbox.list', (msg: unknown) => {
  const m = msg as { data: PinEntry[] }
  state.inbox = m.data
  if (state.activePin) {
    const updated = m.data.find(p => p.id === state.activePin!.id)
    if (updated) state.activePin = updated
  }
  render()
})

ws.on('contacts.list', (msg: unknown) => {
  const m = msg as { data: Contact[] }
  state.contacts = m.data
  if (state.activeContact) {
    const updated = m.data.find(c => c.id === state.activeContact!.id)
    if (updated) state.activeContact = updated
  }
  render()
})

ws.on('messages.list', (msg: unknown) => {
  const m = msg as { pinId: string; data: Message[] }
  state.messages[m.pinId] = m.data
  renderIfActivePin(m.pinId, true)
})

ws.on('chat.started', (msg: unknown) => {
  const m = msg as { contactId: string; data: Contact }
  const idx = state.contacts.findIndex(c => c.id === m.contactId)
  if (idx === -1) state.contacts.push(m.data)
  else state.contacts[idx] = { ...state.contacts[idx], ...m.data }
  state.activeContact = state.contacts.find(c => c.id === m.contactId) || m.data
  state.activePin = null
  state.screen = 'chat'
  render()
  scrollToBottom()
})

ws.on('contact.messages.list', (msg: unknown) => {
  const m = msg as { contactId: string; data: Message[] }
  state.contactMessages[m.contactId] = m.data
  renderIfActiveContact(m.contactId, true)
})

ws.on('message.received', (msg: unknown) => {
  const m = msg as { pinId: string; data: Message }
  if (!state.messages[m.pinId]) state.messages[m.pinId] = []
  state.messages[m.pinId].push(m.data)

  const pin = state.inbox.find(p => p.id === m.pinId)
  if (pin) {
    pin.unread++
    pin.latest = m.data
  }

  renderIfActivePin(m.pinId, true)
})

ws.on('contact.message.received', (msg: unknown) => {
  const m = msg as { contactId: string; data: Message }
  if (!state.contactMessages[m.contactId]) state.contactMessages[m.contactId] = []
  state.contactMessages[m.contactId].push(m.data)

  const contact = state.contacts.find(c => c.id === m.contactId)
  if (contact) {
    contact.unread++
    contact.latest = m.data
  }

  renderIfActiveContact(m.contactId, true)
})

ws.on('message.sent', (msg: unknown) => {
  const m = msg as { pinId: string; localId?: string; data: Message }

  if (m.localId) {
    updateMessageStatus(m.pinId, m.localId, 'delivered')
  } else {
    if (!state.messages[m.pinId]) state.messages[m.pinId] = []
    state.messages[m.pinId].push(m.data)
  }

  renderIfActivePin(m.pinId, true)
})

ws.on('message.queued', () => {
  // クライアント側で既に queued 表示済み
})

ws.on('message.delivered', (msg: unknown) => {
  const m = msg as { pinId: string; localId: string }
  updateMessageStatus(m.pinId, m.localId, 'delivered')
  renderIfActivePin(m.pinId, false)
})

ws.on('contact.message.sent', (msg: unknown) => {
  const m = msg as { contactId: string; data: Message }
  if (!state.contactMessages[m.contactId]) state.contactMessages[m.contactId] = []
  state.contactMessages[m.contactId].push(m.data)
  renderIfActiveContact(m.contactId, true)
})

ws.on('peer.status', (msg: unknown) => {
  const m = msg as { pinId?: string; contactId?: string; status: 'connected' | 'disconnected' | 'connecting' }
  const key = m.pinId || m.contactId || ''
  if (key) state.peerStatus[key] = m.status
  render()
})

ws.on('pin.created', () => { ws.send('inbox.list') })
ws.on('pin.rotated', () => { ws.send('inbox.list') })
ws.on('pin.revoked', () => { ws.send('inbox.list') })

ws.on('contact.removed', (msg: unknown) => {
  const m = msg as { contactId: string }
  state.contacts = state.contacts.filter(c => c.id !== m.contactId)
  delete state.contactMessages[m.contactId]
  delete state.peerStatus[m.contactId]
  render()
})

ws.on('lobby.threads', (msg: unknown) => {
  const m = msg as { pinId: string; data: { pubKeyHex: string; latest: Message | null; count: number }[] }
  state.lobbyThreads[m.pinId] = m.data.map(t => ({ ...t, shortKey: t.pubKeyHex.slice(0, 16) }))
  if (state.screen === 'requests' && state.activePin?.id === m.pinId) render()
})

ws.on('lobby.connected', (msg: unknown) => {
  const m = msg as { pinId: string; pubKeyHex: string }
  const threads = state.lobbyThreads[m.pinId] || []
  if (!threads.find(t => t.pubKeyHex === m.pubKeyHex)) {
    threads.push({ pubKeyHex: m.pubKeyHex, shortKey: m.pubKeyHex.slice(0, 16), latest: null, count: 0 })
    state.lobbyThreads[m.pinId] = threads
  }
  if (state.screen === 'requests' && state.activePin?.id === m.pinId) render()
  else render() // サイドバーのバッジを更新
})

ws.on('lobby.message', (msg: unknown) => {
  const m = msg as { pinId: string; pubKeyHex: string; shortKey: string; data: Message }
  const key = m.pinId + ':' + m.shortKey
  const msgs = state.messages[key] || []
  msgs.push({ ...m.data, id: String(Date.now()) })
  state.messages[key] = msgs
  const threads = state.lobbyThreads[m.pinId] || []
  const t = threads.find(t => t.pubKeyHex === m.pubKeyHex)
  if (t) { t.latest = m.data; t.count++ }
  if (state.screen === 'requestChat' && state.activePin?.id === m.pinId && state.activeLobbyKey === m.pubKeyHex) {
    render(); scrollToBottom()
  } else if (state.screen === 'requests' && state.activePin?.id === m.pinId) {
    render()
  } else {
    render() // サイドバーのバッジを更新
  }
})

ws.on('lobby.migrated', (msg: unknown) => {
  const m = msg as { pinId: string; newPinId: string; newPinValue: string }
  ws.send('inbox.list')
  // 返信（承認）完了 → inbox に新しい受信箱が生成された。requests 画面は戻す
  if (state.activePin?.id === m.pinId && (state.screen === 'requestChat' || state.screen === 'requests')) {
    state.screen = 'welcome'
    state.activePin = null
    state.activeLobbyKey = null
    render()
  }
})

ws.on('number.renewed', (msg: unknown) => {
  const m = msg as { data: { number: string } }
  state.number = m.data.number
  render()
  glitchNumber()
})

// ===== Helpers =====
function updateMessageStatus(pinId: string, localId: string, status: Message['status']) {
  const msgs = state.messages[pinId] || []
  const idx = msgs.findIndex(m => m.localId === localId)
  if (idx !== -1) {
    msgs[idx] = { ...msgs[idx], status }
    state.messages[pinId] = msgs
  }
}

function renderIfActivePin(pinId: string, scroll: boolean) {
  if (state.screen === 'chat' && state.activePin?.id === pinId) {
    render()
    if (scroll) scrollToBottom()
  } else {
    render()
  }
}

function renderIfActiveContact(contactId: string, scroll: boolean) {
  if (state.screen === 'chat' && state.activeContact?.id === contactId) {
    render()
    if (scroll) scrollToBottom()
  } else {
    render()
  }
}

function scrollToBottom() {
  setTimeout(() => {
    const area = document.getElementById('messages-area')
    if (area) area.scrollTop = area.scrollHeight
  }, 0)
}

function formatTime(ts: number) {
  const d = new Date(ts)
  const now = new Date()
  if (d.toDateString() === now.toDateString()) {
    return d.toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' })
  }
  const yesterday = new Date(now)
  yesterday.setDate(yesterday.getDate() - 1)
  if (d.toDateString() === yesterday.toDateString()) return '昨日'
  return d.toLocaleDateString('ja-JP', { month: 'numeric', day: 'numeric' })
}

function escapeHtml(s: string) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#039;')
    .replace(/\n/g, '<br>')
}

function glitch(el: HTMLElement, final: string) {
  const chars = '0123456789abcdef'
  let count = 0
  const iv = setInterval(() => {
    let s = ''
    for (const c of final) {
      s += Math.random() < 0.3 ? chars[Math.floor(Math.random() * chars.length)] : c
    }
    el.textContent = s
    if (++count > 6) { clearInterval(iv); el.textContent = final }
  }, 70)
}

function glitchNumber() {
  const el = document.getElementById('my-number')
  if (el && state.number) glitch(el, state.number)
}

// ===== Boot =====
ws.connect()
render()
```

### web-ui/src/styles/main.css

```css
/* ===== TOKENS ===== */
:root {
  --bg:           #000000;
  --surface:      #111111;
  --border:       #222222;
  --border-strong:#444444;
  --text-muted:   #888888;
  --text-sec:     #aaaaaa;
  --text:         #ffffff;
  --page-bg:      #0a0a0a;
  --mono: 'Share Tech Mono', monospace;
  --sans: 'Noto Sans JP', sans-serif;
}
:root.light {
  --bg:           #ffffff;
  --surface:      #f5f5f5;
  --border:       #e0e0e0;
  --border-strong:#bbbbbb;
  --text-muted:   #666666;
  --text-sec:     #444444;
  --text:         #111111;
  --page-bg:      #eeeeee;
}

/* ===== RESET ===== */
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
html, body { height: 100%; }

body {
  background: var(--page-bg);
  color: var(--text);
  font-family: var(--mono);
  font-size: 13px;
  cursor: crosshair;
  overflow: hidden;
  transition: background 0.3s, color 0.3s;
}

/* Scanlines */
body::before {
  content: '';
  position: fixed; inset: 0;
  background: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.03) 2px, rgba(0,0,0,0.03) 4px);
  pointer-events: none;
  z-index: 9999;
}

button { cursor: crosshair; font-family: var(--mono); }
input, textarea { font-family: var(--sans); }

/* ===== LAYOUT ===== */
#app { height: 100vh; display: flex; flex-direction: column; }

.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  height: 40px;
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
  background: var(--bg);
}

.topbar-logo {
  font-size: 14px;
  color: var(--text);
  letter-spacing: 0.1em;
}

.theme-toggle {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 10px;
  color: var(--text-muted);
  letter-spacing: 0.2em;
  background: none;
  border: none;
  padding: 4px 8px;
  transition: color 0.2s;
}
.theme-toggle:hover { color: var(--text); }

.main-area {
  flex: 1;
  display: flex;
  overflow: hidden;
}

/* ===== SIDEBAR ===== */
.sidebar {
  width: 280px;
  flex-shrink: 0;
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  background: var(--bg);
  transition: background 0.3s, border-color 0.3s;
}

.number-section {
  padding: 16px 20px 12px;
  border-bottom: 1px solid var(--border);
}

.section-label {
  font-size: 10px;
  color: var(--border-strong);
  letter-spacing: 0.3em;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.section-label::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--border);
}

.my-number {
  font-size: 12px;
  color: var(--text);
  letter-spacing: 0.05em;
  margin-bottom: 8px;
  word-break: break-all;
}
.my-number.glitching { color: var(--text-muted); }

.number-actions {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.pill-btn {
  font-size: 10px;
  color: var(--text-muted);
  border: 1px solid var(--border-strong);
  background: transparent;
  padding: 3px 8px;
  letter-spacing: 0.1em;
  transition: all 0.2s;
}
.pill-btn:hover { background: var(--border-strong); color: var(--bg); }

.inbox-section {
  flex: 1;
  overflow-y: auto;
  padding: 4px 0;
}

.inbox-item {
  display: flex;
  align-items: center;
  padding: 12px 20px;
  border-bottom: 1px solid var(--border);
  cursor: crosshair;
  gap: 12px;
  transition: background 0.15s;
  position: relative;
}
.inbox-item:hover, .inbox-item.active { background: var(--surface); }

.inbox-pin {
  font-size: 11px;
  color: var(--text-sec);
  width: 34px;
  flex-shrink: 0;
}

.inbox-info { flex: 1; min-width: 0; }

.inbox-label {
  font-family: var(--sans);
  font-size: 12px;
  color: var(--text);
  font-weight: 400;
  margin-bottom: 2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.inbox-preview {
  font-family: var(--sans);
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 300;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.inbox-meta { text-align: right; flex-shrink: 0; }

.inbox-time {
  font-size: 10px;
  color: var(--border-strong);
  margin-bottom: 4px;
}

.inbox-badge {
  width: 16px; height: 16px;
  border-radius: 50%;
  background: var(--text);
  color: var(--bg);
  font-size: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-left: auto;
  transition: background 0.3s, color 0.3s;
}
.inbox-badge[data-count="0"] { visibility: hidden; }

.peer-dot {
  width: 6px; height: 6px;
  border-radius: 50%;
  background: var(--border-strong);
  flex-shrink: 0;
  transition: background 0.3s;
}
.peer-dot.connected { background: var(--text); }

.new-pin-btn {
  margin: 12px 20px;
  padding: 10px;
  border: 1px solid var(--border-strong);
  background: transparent;
  color: var(--text-muted);
  font-size: 11px;
  letter-spacing: 0.2em;
  width: calc(100% - 40px);
  transition: all 0.2s;
  position: relative;
  overflow: hidden;
}
.new-pin-btn::before {
  content: '';
  position: absolute; top: 0; left: -100%;
  width: 100%; height: 100%;
  background: var(--text);
  transition: left 0.2s;
  z-index: -1;
}
.new-pin-btn:hover::before { left: 0; }
.new-pin-btn:hover { color: var(--bg); border-color: var(--text); }

/* ===== RIGHT PANEL ===== */
.panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: var(--bg);
  overflow: hidden;
  transition: background 0.3s;
}

/* Welcome */
.welcome {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--border-strong);
  gap: 12px;
  padding: 40px;
  text-align: center;
}
.welcome-logo {
  font-size: clamp(8px, 1.5vw, 14px);
  line-height: 1.15;
  color: var(--border);
  animation: flicker 8s infinite;
}
@keyframes flicker {
  0%,95%,100%{opacity:1} 96%{opacity:0.4} 97%{opacity:1} 98%{opacity:0.6}
}
.welcome-hint {
  font-size: 11px;
  letter-spacing: 0.3em;
  color: var(--border-strong);
}

/* Chat */
.chat-header {
  padding: 12px 20px;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}
.chat-name {
  font-family: var(--sans);
  font-size: 13px;
  font-weight: 400;
  flex: 1;
}
.chat-pin-label {
  font-size: 10px;
  color: var(--text-muted);
  letter-spacing: 0.2em;
}
.chat-menu-btn {
  background: none;
  border: none;
  color: var(--text-muted);
  font-size: 13px;
  letter-spacing: 0.1em;
  padding: 4px;
  transition: color 0.2s;
}
.chat-menu-btn:hover { color: var(--text); }

.messages-area {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.msg { max-width: 75%; display: flex; flex-direction: column; }
.msg.mine { align-self: flex-end; align-items: flex-end; }
.msg.theirs { align-self: flex-start; align-items: flex-start; }

.msg-bubble {
  font-family: var(--sans);
  font-size: 13px;
  font-weight: 300;
  line-height: 1.6;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 0;
  transition: border-color 0.3s, background 0.3s;
}
.msg.mine .msg-bubble { border-color: var(--border-strong); }
.msg.theirs .msg-bubble { background: var(--surface); color: var(--text-sec); }
.msg-time { font-size: 10px; color: var(--border-strong); margin-top: 3px; }
.msg-status-queued { opacity: 0.5; font-style: italic; }
.msg-status-delivered { opacity: 0.7; }

.chat-input-area {
  padding: 10px 16px 14px;
  border-top: 1px solid var(--border);
  display: flex;
  gap: 8px;
  align-items: flex-end;
  flex-shrink: 0;
}
.chat-input {
  flex: 1;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  font-size: 13px;
  font-weight: 300;
  padding: 8px 12px;
  resize: none;
  outline: none;
  min-height: 38px;
  max-height: 100px;
  transition: border-color 0.2s;
  line-height: 1.5;
  border-radius: 0;
}
.chat-input:focus { border-color: var(--border-strong); }
.chat-input::placeholder { color: var(--border-strong); }

.send-btn {
  width: 38px; height: 38px;
  border: 1px solid var(--border-strong);
  background: transparent;
  color: var(--text-muted);
  font-size: 12px;
  flex-shrink: 0;
  transition: all 0.2s;
}
.send-btn:hover { border-color: var(--text); color: var(--text); }

/* New PIN */
.newpin-panel {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  max-width: 480px;
}

.pin-display {
  border: 1px solid var(--border);
  padding: 28px;
  text-align: center;
  position: relative;
}
.pin-display::before {
  content: 'YOUR NEW PIN';
  position: absolute; top: -0.5rem; left: 1rem;
  background: var(--bg);
  padding: 0 6px;
  font-size: 10px;
  color: var(--border-strong);
  letter-spacing: 0.3em;
}
.pin-value {
  font-size: 2.5rem;
  letter-spacing: 0.3em;
  color: var(--text);
  margin-bottom: 6px;
}
.pin-hint {
  font-family: var(--sans);
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 300;
}

.form-group { display: flex; flex-direction: column; gap: 6px; }
.form-label {
  font-size: 10px;
  color: var(--border-strong);
  letter-spacing: 0.3em;
}
.form-input {
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  font-size: 13px;
  padding: 10px 12px;
  outline: none;
  width: 100%;
  transition: border-color 0.2s;
  border-radius: 0;
}
.form-input:focus { border-color: var(--border-strong); }
.form-input::placeholder { color: var(--border-strong); }

.expiry-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 2px;
  background: var(--border);
}
.expiry-opt {
  background: var(--bg);
  padding: 10px 6px;
  font-size: 11px;
  color: var(--text-muted);
  text-align: center;
  letter-spacing: 0.05em;
  border: none;
  transition: all 0.2s;
}
.expiry-opt:hover, .expiry-opt.selected {
  background: var(--surface);
  color: var(--text);
}
.expiry-opt.selected { box-shadow: inset 0 0 0 1px var(--border-strong); }

.expiry-custom {
  display: flex;
  gap: 2px;
  margin-top: 2px;
}
.expiry-custom-num {
  flex: 1;
  background: var(--bg);
  border: none;
  border-bottom: 1px solid var(--border-strong);
  color: var(--text);
  font-family: var(--mono);
  font-size: 12px;
  padding: 8px 10px;
  text-align: center;
  outline: none;
}
.expiry-custom-num:focus { border-bottom-color: var(--text); }
.expiry-custom-unit {
  background: var(--bg);
  border: none;
  border-bottom: 1px solid var(--border-strong);
  color: var(--text-sec);
  font-family: var(--mono);
  font-size: 11px;
  padding: 8px 10px;
  outline: none;
  cursor: pointer;
}
.expiry-custom-unit:focus { border-bottom-color: var(--text); }

.primary-btn {
  font-size: 12px;
  padding: 12px;
  border: 1px solid var(--text);
  background: transparent;
  color: var(--text);
  letter-spacing: 0.2em;
  transition: all 0.2s;
  position: relative;
  overflow: hidden;
  width: 100%;
}
.primary-btn::before {
  content: '';
  position: absolute; top: 0; left: -100%;
  width: 100%; height: 100%;
  background: var(--text);
  transition: left 0.2s;
  z-index: -1;
}
.primary-btn:hover::before { left: 0; }
.primary-btn:hover { color: var(--bg); }

.ghost-btn {
  font-size: 12px;
  padding: 12px;
  border: 1px solid var(--border-strong);
  background: transparent;
  color: var(--text-muted);
  letter-spacing: 0.2em;
  transition: all 0.2s;
  width: 100%;
}
.ghost-btn:hover { border-color: var(--text); color: var(--text); }

/* PIN Menu */
.menu-panel {
  flex: 1;
  overflow-y: auto;
  max-width: 480px;
}
.menu-pin-header {
  padding: 16px 24px;
  border-bottom: 1px solid var(--border);
}
.menu-pin-name {
  font-family: var(--sans);
  font-size: 14px;
  font-weight: 400;
  margin-bottom: 2px;
}
.menu-pin-sub {
  font-size: 10px;
  color: var(--text-muted);
  letter-spacing: 0.2em;
}
.menu-section-label {
  font-size: 10px;
  color: var(--border-strong);
  letter-spacing: 0.4em;
  padding: 16px 24px 6px;
}
.menu-item {
  padding: 16px 24px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: crosshair;
  transition: background 0.15s;
}
.menu-item:hover { background: var(--surface); }
.menu-item-label {
  font-size: 12px;
  letter-spacing: 0.05em;
  margin-bottom: 2px;
}
.menu-item-sub {
  font-family: var(--sans);
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 300;
}
.menu-item-arrow { font-size: 12px; color: var(--border-strong); }
.menu-item.danger .menu-item-label { color: var(--text-muted); }
.menu-item.danger:hover .menu-item-label { color: var(--text); }

/* Agent Export */
.agent-export-body {
  padding: 20px 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.agent-export-desc {
  font-family: var(--sans);
  font-size: 12px;
  color: var(--text-muted);
  font-weight: 300;
  line-height: 1.7;
}
.agent-config-block {
  border: 1px solid var(--border);
  background: var(--surface);
  overflow-x: auto;
}
.agent-config-block pre {
  padding: 16px 20px;
  font-size: 12px;
  line-height: 1.7;
  color: var(--text-sec);
  letter-spacing: 0.02em;
}
.agent-export-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.agent-copy-hint {
  font-size: 10px;
  color: var(--text-muted);
  letter-spacing: 0.3em;
  text-align: center;
  min-height: 16px;
}
.agent-export-hint {
  border-top: 1px solid var(--border);
  padding-top: 16px;
  font-size: 10px;
  color: var(--border-strong);
  letter-spacing: 0.2em;
}
.agent-export-hint code {
  background: var(--surface);
  padding: 0 4px;
  font-family: var(--mono);
}

/* Scrollbar */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border-strong); }

/* Mobile */
@media (max-width: 600px) {
  .sidebar { width: 100%; border-right: none; }
  .main-area { flex-direction: column; }
  .panel { display: none; }
  .panel.active { display: flex; }
}
```

### web-ui/src/ws.ts

```typescript
type EventHandler = (data: unknown) => void

class WsClient {
  private ws: WebSocket | null = null
  private handlers: Map<string, EventHandler[]> = new Map()
  private reconnectTimer: ReturnType<typeof setTimeout> | null = null

  connect() {
    this.ws = new WebSocket(`ws://localhost:${location.port || 3000}`)

    this.ws.onmessage = (e) => {
      try {
        const msg = JSON.parse(e.data)
        const handlers = this.handlers.get(msg.event) || []
        handlers.forEach(h => h(msg))
      } catch {}
    }

    this.ws.onclose = () => {
      this.reconnectTimer = setTimeout(() => this.connect(), 2000)
    }

    this.ws.onerror = () => {
      this.ws?.close()
    }
  }

  on(event: string, handler: EventHandler) {
    if (!this.handlers.has(event)) this.handlers.set(event, [])
    this.handlers.get(event)!.push(handler)
  }

  send(cmd: string, payload: Record<string, unknown> = {}) {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({ cmd, ...payload }))
    }
  }

  destroy() {
    if (this.reconnectTimer) clearTimeout(this.reconnectTimer)
    this.ws?.close()
  }
}

export const ws = new WsClient()
```

### web-ui/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noEmit": true
  }
}
```

### web-ui/vite.config.ts

```typescript
import { defineConfig } from 'vite'
import path from 'path'

export default defineConfig({
  root: '.',
  build: {
    outDir: '../dist/web',
    emptyOutDir: true
  }
})
```

