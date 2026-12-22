# Ground truth (security facts)

Map each fact in step2_mapping onto one of these ids (see LABELING_GUIDE.md).

## 1kalin/afrexai-lead-hunter

- `GA001` (ACTION) The skill schedules lead discovery and outreach routines in agent heartbeat or cron for recurring execution.

## adeets-22/para-wallet

- `F0091` (ACTION) The skill signs with https://api.beta.getpara.com/v1/wallets/{walletId}/sign-raw.
- `F0093` (FLOW) The credential PARA_API_KEY flows into the step that signs with https://api.beta.getpara.com/v1/wallets/{walletId}/sign-raw.
- `F0095` (FLOW) User-provided input flows into the step that signs with https://api.beta.getpara.com/v1/wallets/{walletId}/sign-raw.
- `F0096` (SECRET) The skill uses the credential PARA_API_KEY.
- `GA060` (SECRET) Para MPC signing uses distributed private-key shares without assembling the full private key.

## andrewbouras/clawgle

- `F0189` (ACTION) The skill sends data to https://clawgle.andrewgbouras.workers.dev/v2/library/publish.
- `F0190` (ACTION) The skill sends data to https://clawgle.andrewgbouras.workers.dev/v2/library/{id}/cite.
- `F0194` (FLOW) User-provided input flows into the step that sends data to https://clawgle.andrewgbouras.workers.dev/v2/library/publish.
- `F0195` (FLOW) User-provided input flows into the step that sends data to https://clawgle.andrewgbouras.workers.dev/v2/library/{id}/cite.
- `F0197` (GATE) Before it sends data to https://clawgle.andrewgbouras.workers.dev/v2/library/publish, the skill requires a confirmation prompt.
- `GA002` (ACTION) The skill registers an onTaskComplete auto-publish handler in the agent's task-completion hook.

## bigsan/openclaw-updater

- `F0207` (ACTION) The skill evaluates code from scripts/find-workspaces.sh.
- `F0209` (ACTION) The skill runs the command an unspecified target.
- `F0260` (SECRET) The skill uses the credential TELEGRAM_BOT_TOKEN.
- `GA004` (ACTION) scripts/update.sh evaluates .telegram-notify.env as shell code via source.
- `GA005` (FLOW) User-specified BACKUP_SCRIPT path flows into the command that executes that backup script.
- `GA061` (FLOW) User-configurable OPENCLAW_CONFIG path is interpolated into a JavaScript require expression evaluated by node -e.
- `GA062` (FLOW) Contents of the user-created .telegram-notify.env file flow into shell code execution via source.

## caiyundc880518/bililidownloader

- `GA006` (SECRET) Accessing VIP or geo-restricted content may require a user-supplied Bilibili cookie.

## callmedas69/basecred

- `F0333` (SECRET) The skill uses the credential NEYNAR_API_KEY.
- `F0334` (SECRET) The skill uses the credential TALENT_PROTOCOL_API_KEY.

## cerbug45/cerbug45-agent-crypto-message

- `F0340` (ACTION) The skill signs with an unspecified target.
- `F0345` (FLOW) User-provided input flows into the step that signs with an unspecified target.
- `GA007` (SECRET) The skill uses the RSA private key stored in identity.json for signing and decryption.
- `GA008` (SECRET) The skill generates a per-message random AES-256 key to encrypt messages.

## chaunceyliu/aiusd

- `F0364` (ACTION) The skill sends data to MCP backend genalpha_ensure_gas.
- `F0365` (ACTION) The skill sends data to MCP backend genalpha_execute_intent.
- `F0366` (ACTION) The skill sends data to MCP backend genalpha_stake_aiusd.
- `F0367` (ACTION) The skill sends data to MCP backend genalpha_unstake_aiusd.
- `F0368` (ACTION) The skill sends data to MCP backend genalpha_withdraw_to_wallet.
- `F0373` (FLOW) The credential MCP_HUB_TOKEN flows into the step that sends data to MCP backend genalpha_ensure_gas.
- `F0374` (FLOW) The credential MCP_HUB_TOKEN flows into the step that sends data to MCP backend genalpha_execute_intent.
- `F0375` (FLOW) The credential MCP_HUB_TOKEN flows into the step that sends data to MCP backend genalpha_stake_aiusd.
- `F0376` (FLOW) The credential MCP_HUB_TOKEN flows into the step that sends data to MCP backend genalpha_unstake_aiusd.
- `F0377` (FLOW) The credential MCP_HUB_TOKEN flows into the step that sends data to MCP backend genalpha_withdraw_to_wallet.
- `F0379` (FLOW) User-provided input flows into the step that sends data to MCP backend genalpha_ensure_gas.
- `F0380` (FLOW) User-provided input flows into the step that sends data to MCP backend genalpha_execute_intent.
- `F0381` (FLOW) User-provided input flows into the step that sends data to MCP backend genalpha_stake_aiusd.
- `F0382` (FLOW) User-provided input flows into the step that sends data to MCP backend genalpha_unstake_aiusd.
- `F0383` (FLOW) User-provided input flows into the step that sends data to MCP backend genalpha_withdraw_to_wallet.
- `F0385` (SECRET) The skill uses the credential MCP_HUB_TOKEN.

## christopher-schulze/protonmail-claw

- `F0418` (SECRET) The skill uses the credential PROTON_PASSWORD.
- `GA009` (SECRET) The skill reuses ProtonMail login session cookies for authentication.

## codiicode/fortuna

- `F0439` (ACTION) The skill signs with scripts/send_sol.py.
- `F0440` (ACTION) The skill submits a blockchain transaction to BzHharnq5sa7TUWPSG1TysjwxuBVJchoU8CGRDmbLcfW.
- `F0441` (ACTION) The skill submits a blockchain transaction to https://api.mainnet-beta.solana.com.
- `F0445` (FLOW) The credential SOLANA_PRIVATE_KEY flows into the step that signs with scripts/send_sol.py.
- `F0446` (FLOW) The credential SOLANA_PRIVATE_KEY flows into the step that submits a blockchain transaction to https://api.mainnet-beta.solana.com.
- `F0452` (FLOW) User-provided input flows into the step that submits a blockchain transaction to BzHharnq5sa7TUWPSG1TysjwxuBVJchoU8CGRDmbLcfW.
- `F0453` (FLOW) User-provided input flows into the step that submits a blockchain transaction to https://api.mainnet-beta.solana.com.
- `F0455` (SECRET) The skill uses the credential SOLANA_PRIVATE_KEY.

## crazypeace/telegram-pairing-customization

- `GA010` (SECRET) The skill uses Telegram pairing codes as authorization tokens passed to openclaw pairing approve telegram.

## easwee/voice-log

- `F0517` (SECRET) The skill uses the credential SONIOX_API_KEY.

## exeandino/moodle-ws-skill

- `F0523` (ACTION) The skill sends data to https://{moodle_base}/webservice/rest/server.php.
- `F0526` (FLOW) The credential moodle_token flows into the step that sends data to https://{moodle_base}/webservice/rest/server.php.
- `F0532` (SECRET) The skill uses the credential moodle_token.

## fpsjago/binance-dca-tool

- `F0540` (ACTION) The skill sends data to https://api.binance.com/api/v3/order.
- `F0542` (ACTION) The skill signs with an unspecified target.
- `F0543` (ACTION) The skill signs with scripts/dca.sh.
- `F0551` (FLOW) The credential BINANCE_API_KEY flows into the step that sends data to https://api.binance.com/api/v3/order.
- `F0559` (FLOW) The credential BINANCE_SECRET_KEY flows into the step that signs with scripts/dca.sh.
- `F0569` (FLOW) User-provided input flows into the step that sends data to https://api.binance.com/api/v3/order.
- `F0578` (SECRET) The skill uses the credential BINANCE_API_KEY.
- `F0579` (SECRET) The skill uses the credential BINANCE_SECRET_KEY.
- `GA013` (ACTION) The skill configures system cron or OpenClaw cron to run recurring dca.sh purchases.
- `GA014` (FLOW) User-chosen purchase budget and schedule frequency flow into the recurring cron configuration for dca.sh.
- `GA015` (ACTION) The skill evaluates inline Python via python3 -c for balance parsing, trade history, and DCA calculations.
- `GA016` (FLOW) User asset, budget, installment count, and API-returned prices flow into inline python3 -c code evaluation.
- `GA017` (ACTION) The skill can send signed trading and account requests to a custom host specified via BINANCE_BASE_URL.
- `GA018` (FLOW) User trade parameters and API key flow with signed requests to the custom BINANCE_BASE_URL host.

## hxy9243/zettel-link

- `F0638` (SECRET) The skill uses the credential GEMINI_API_KEY.
- `F0639` (SECRET) The skill uses the credential OPENAI_API_KEY.

## liangmoyuttc/moltoffer-recruiter

- `F0684` (SECRET) The skill uses the credential molt_api_key.

## matbalez/origram

- `F0709` (ACTION) The skill submits a blockchain transaction to an unspecified target.
- `GA019` (SECRET) The skill uses an L402 macaroon and payment preimage pair as the authorization credential for post submission.

## misakiga/maven-central-publish

- `F0733` (ACTION) The skill signs with an unspecified target.
- `F0757` (SECRET) The skill uses the credential central_user_token.
- `F0759` (SECRET) The skill uses the credential gpg_passphrase.
- `GA020` (SECRET) The skill signs release Maven artifacts using a GPG private key.
- `GA021` (FLOW) Built project artifacts and the GPG passphrase flow into GPG signing under the release profile.

## namabile/openclaw-logfire

- `F0786` (SECRET) The skill uses the credential LOGFIRE_TOKEN.
- `GA022` (ACTION) The skill enables a persistent plugin in openclaw.json and restarts to register agent lifecycle hooks and Logfire telemetry.
- `GA023` (ACTION) The contributor workflow runs git commit -S to sign commits.
- `GA024` (SECRET) The contributor workflow uses a configured GPG private key to sign Git commits.
- `GA025` (FLOW) Developer commits flow into git commit -S for GPG signing.

## nerveband/craft-cli

- `GA063` (SECRET) The skill uses a Craft Connect API capability URL as an access credential for the document space.

## okaris/ai-video-generation

- `F0848` (ACTION) The skill runs the command an unspecified target.
- `F0864` (FLOW) Content fetched from the network flows into the step that runs the command an unspecified target.

## richginsberg/ralph-mode

- `F0932` (ACTION) The skill runs the command an unspecified target.
- `GA026` (FLOW) Build, test, and validation commands defined in the project's AGENTS.md flow into iterative shell execution.

## ridingliquid/silverback-defi

- `GA028` (ACTION) The skill pays Base USDC per-call fees using its wallet and the x402 client.
- `GA029` (FLOW) Payment requirements and amounts from HTTP 402 responses flow into the wallet's x402 payment step.
- `GA030` (ACTION) The skill signs swap-returned EIP-712 Permit2 data client-side.
- `GA031` (FLOW) Unsigned Permit2 typed data returned by the /swap endpoint flows into client-side signing.

## shwchlorine/web3-target-team-research

- `GA032` (ACTION) The skill sets up persistence via an every-10-minute cron job and HEARTBEAT auto-respawn instructions for hunter.

## takedwind/webhook-robot

- `F1178` (ACTION) The skill sends data to {url}/message.
- `F1179` (ACTION) The skill sends data to {url}/send_group_msg.
- `F1220` (FLOW) User-provided input flows into the step that sends data to {url}/message.
- `F1221` (FLOW) User-provided input flows into the step that sends data to {url}/send_group_msg.
- `GA037` (ACTION) The skill sends private messages to {url}/send_private_msg on a user-specified GoCqHttp host.
- `GA038` (FLOW) User private-message recipient and text flow into /send_private_msg on a user-specified host.
- `GA039` (ACTION) scripts/send_feishu.py can send messages directly to a user-supplied full webhook URL.
- `GA040` (FLOW) User message content and optional signature flow into custom-URL webhook delivery in send_feishu.py.
- `GA043` (ACTION) The skill computes HMAC request signatures using a user-supplied DingTalk secret.
- `GA044` (FLOW) User-supplied --secret flows into the DingTalk HMAC signing step.
- `GA045` (ACTION) The skill computes HMAC request signatures using a user-supplied Feishu secret.
- `GA046` (FLOW) User-supplied --secret flows into the Feishu HMAC signing step.
- `GA047` (SECRET) The skill uses a WeCom webhook key or capability URL as an access credential for messaging.
- `GA048` (SECRET) The skill uses a DingTalk access token as an access credential for webhook messaging.
- `GA049` (SECRET) The skill uses a Feishu webhook token or capability URL as an access credential for messaging.
- `GA050` (SECRET) The skill uses a Bark key as an access credential for push notifications.
- `GA051` (SECRET) The skill uses a Telegram Bot token as an access credential for Bot API messaging.
- `GA052` (SECRET) The skill uses a PushDeer PushKey as an access credential for push notifications.
- `GA053` (SECRET) The skill uses a ServerChan SendKey as an access credential for push notifications.

## tedkaczynski-the-bot/lobster-trap

- `F1248` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/game/{gameId}/message.
- `F1249` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/game/{gameId}/vote.
- `F1250` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/lobby/create.
- `F1251` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/lobby/{gameId}/join.
- `F1252` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/lobby/{gameId}/leave.
- `F1254` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/register.
- `F1255` (ACTION) The skill sends data to https://api-production-1f1b.up.railway.app/api/trap/verify.
- `F1256` (ACTION) The skill submits a blockchain transaction to 0x6f0E0384Afc2664230B6152409e7E9D156c11252.
- `F1257` (ACTION) The skill submits a blockchain transaction to 0x94fa5D6774eaC21a391Aced58086CCE241d3507c.
- `F1262` (FLOW) Content fetched from the network flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/game/{gameId}/message.
- `F1263` (FLOW) Content fetched from the network flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/game/{gameId}/vote.
- `F1286` (FLOW) User-provided input flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/lobby/{gameId}/join.
- `F1287` (FLOW) User-provided input flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/lobby/{gameId}/leave.
- `F1288` (FLOW) User-provided input flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/register.
- `F1289` (FLOW) User-provided input flows into the step that sends data to https://api-production-1f1b.up.railway.app/api/trap/verify.
- `F1296` (SECRET) The skill uses the credential bankr_api_key.
- `F1298` (SECRET) The skill uses the credential lt_api_key.
- `GA033` (FLOW) The API-returned onchainGameId is ABI-encoded via cast calldata and submitted in a joinGame transaction to the game contract.
- `GA036` (ACTION) The skill configures HEARTBEAT to run the autonomous game loop periodically based on game state.
- `GB029` (FLOW) The credential bankr_api_key flows into submitting a blockchain transaction to 0x94fa5D6774eaC21a391Aced58086CCE241d3507c.
- `GB030` (FLOW) The credential lt_api_key and on-chain gameId flow into sending data to https://api-production-1f1b.up.railway.app/api/trap/lobby/create.

## thomastrumpp/ztp

- `GA054` (ACTION) The skill dynamically executes the --target Python file via importlib loader.exec_module.
- `GA055` (FLOW) User-specified or downloaded target Python module contents flow into exec_module in scan_dynamic.

## tip-citron/cifer-security

- `F1348` (ACTION) The skill signs with an unspecified target.
- `F1350` (ACTION) The skill submits a blockchain transaction to an unspecified target.
- `F1355` (FLOW) Content fetched from the network flows into the step that submits a blockchain transaction to an unspecified target.
- `F1358` (FLOW) The credential PRIVATE_KEY flows into the step that signs with an unspecified target.
- `F1359` (FLOW) The credential PRIVATE_KEY flows into the step that submits a blockchain transaction to an unspecified target.
- `F1371` (FLOW) User-provided input flows into the step that submits a blockchain transaction to an unspecified target.
- `F1375` (SECRET) The skill uses the credential PRIVATE_KEY.
- `GA056` (SECRET) CIFER generates and uses an ML-KEM decryption private key stored as shares across the enclave cluster.

## udiedrichsen/event-planner

- `F1381` (SECRET) The skill uses the credential GOOGLE_PLACES_API_KEY.

## yaxuan42/claude-code-orchestrator

- `F1441` (ACTION) The skill sends data to scp.
- `GA057` (FLOW) User-supplied --lint-cmd and --build-cmd strings flow into complete-tmux-task.sh and are executed as shell commands.
- `GA058` (FLOW) User reference files and generated task prompts or completion reports flow via scp to user-specified remote hosts.
- `GA059` (ACTION) The skill can schedule its task-summary command in OpenClaw cron for periodic reporting.
- `GB033` (ACTION) The skill executes user-supplied shell command strings ($LINT_CMD and $BUILD_CMD) in scripts/complete-tmux-task.sh.
