<div align="center">

<a href="https://cdn.jsdelivr.net/gh/Saket207/InsureChain@main/docs/demo.mp4"><img src="docs/images/banner.webp" alt="InsureChain: crop insurance that pays by itself. The government dashboard with one active policy." width="100%"></a>

<br><br>

![React 19](https://img.shields.io/badge/React-19-047857?style=for-the-badge&labelColor=0f1b2d&logo=react&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-server-047857?style=for-the-badge&labelColor=0f1b2d&logo=flask&logoColor=white)
![Solidity](https://img.shields.io/badge/Solidity-0.8.24-047857?style=for-the-badge&labelColor=0f1b2d&logo=solidity&logoColor=white)
![63 tests](https://img.shields.io/badge/tests-63%20passing-f59e0b?style=for-the-badge&labelColor=0f1b2d)

**[Watch the demo](#-demo-video)** &nbsp;·&nbsp; **[See the screens](#-every-screen-explained)** &nbsp;·&nbsp; **[Run it yourself](#-run-it-on-your-computer)** &nbsp;·&nbsp; **[Known limits](#-known-limits)**

</div>

<br>

**InsureChain is crop insurance that can pay a farmer by itself.** A farmer chooses the dangers to be covered, such as drought or flood, and buys a policy. The policy is saved on a blockchain. When bad weather is confirmed, a smart contract sends the money. There is no claim form and no visit to the farm.

This kind of insurance is called **parametric**. It pays when a measured number, such as rain, passes a limit. It doesn't wait for someone to check the damage.

> [!NOTE]
> This is a student project. It runs on a local test blockchain with test money. It is not real insurance.

<br>

## 📖 Contents

| Understand it | See it | Use it |
|---|---|---|
| [The problem](#-the-problem) | [Demo video](#-demo-video) | [Run it on your computer](#-run-it-on-your-computer) |
| [How it works](#-how-it-works) | [Every screen, explained](#-every-screen-explained) | [The API and the contracts](#-the-api-and-the-contracts) |
| [How the price is made](#-how-the-price-is-made) | [All features](#-all-features) | [Tests](#-tests) |
| [Who decides when to pay?](#-who-decides-when-to-pay) | [Architecture](#-architecture) | [Known limits](#-known-limits) |

<br>

## 🌾 The problem

When a drought destroys a crop, a farmer needs money quickly, for food, for loans and for new seeds.

| Normal crop insurance | InsureChain |
|---|---|
| Someone visits the farm to check the damage | Weather data is checked by a computer |
| Forms and papers for every claim | No claim form |
| A long wait for the money | The contract pays in one transaction |
| Hard to see why a claim was refused | The rules and payments are on a blockchain |

<br>

## 🎬 Demo video

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/Saket207/InsureChain@main/docs/demo.mp4"><img src="docs/images/demo-video.webp" alt="Play the InsureChain demo video" width="85%"></a>

*Click the picture to play the video. It is 1 minute 30 seconds long, with voice and captions. You can also [download it](docs/demo.mp4).*

</div>

<br>

## 🔧 How it works

```mermaid
flowchart LR
  A["👩‍🌾 Farmer chooses<br/>the dangers"] --> B["🧮 Server works<br/>out the price"]
  B --> C["📜 Policy is saved<br/>on the blockchain"]
  C --> D["🛰️ Weather from<br/>NASA is checked"]
  D --> E["🌲 Four models look<br/>for bad weather"]
  E --> F["💸 Contract pays<br/>the farmer"]
```

1. **The farmer signs in** and sees the risk for their district.
2. **They choose the dangers.** The price changes with the district, the season and the number of dangers.
3. **They confirm with a wallet.** The smart contract saves the policy, and the price goes into a shared vault.
4. **The server checks the weather** with real data from NASA.
5. **Four machine learning models** look for drought, flood, heatwave and frost.
6. **When the danger is confirmed,** the contract sends the money from the vault to the farmer's wallet.

<br>

## 📸 Every screen, explained

Ramesh Patil is a **sample farmer**. All money in these pictures is test money.

<table>
  <tr>
    <td width="50%" valign="top"><img src="docs/images/dashboard.webp" alt="Farmer dashboard"><br><b>1. Farmer dashboard</b><br>Policies, total cover, payouts and alerts in one place.</td>
    <td width="50%" valign="top"><img src="docs/images/risk.webp" alt="Risk of 54 percent for Nagpur with the reasons"><br><b>2. Risk of the district</b><br><b>Question:</b> How risky is my area?<br>The box under the score shows why: old droughts, old floods, plant health and missing rain.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="docs/images/map.webp" alt="Map of Maharashtra with colored districts"><br><b>3. Risk map</b><br><b>Question:</b> How is it in other places?<br>Ten districts in Maharashtra have a score. Grey areas have no score yet.</td>
    <td width="50%" valign="top"><img src="docs/images/choose.webp" alt="Drought and flood are chosen"><br><b>4. Choose the dangers</b><br>The farmer picks a district, a season and one or more dangers.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="docs/images/summary.webp" alt="Policy summary with a price of 1,404 rupees"><br><b>5. Check and confirm</b><br>The full price is shown before the farmer agrees.</td>
    <td width="50%" valign="top"><img src="docs/images/saved.webp" alt="Receipt with a transaction number"><br><b>6. Saved on the blockchain</b><br>The receipt shows the policy number and the transaction number.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="docs/images/government.webp" alt="Government dashboard with the vault balance and all policies"><br><b>7. Government dashboard</b><br><b>Question:</b> Is there enough money to pay everyone?<br>It shows every policy and the real balance of the vault.</td>
    <td width="50%" valign="top"><img src="docs/images/payout.webp" alt="Policy history with a confirmed payout"><br><b>8. Payout</b><br>After a payout, the history of the policy shows when the money was sent.</td>
  </tr>
</table>

<br>

## ✅ All features

| Feature | What it does | How it works today |
|---|---|---|
| **Policies on a blockchain** | Saves the policy and takes the price | ✅ Real smart contracts on a local network |
| **Automatic payout** | Sends the money from the vault | ✅ Works. In the demo, an admin starts a test payout |
| **Live weather** | Temperature, rain and humidity | ✅ Real data from NASA POWER |
| **Price calculator** | A fair price for each district | ✅ [Open rules](#-how-the-price-is-made) |
| **Four weather models** | Drought, flood, heatwave, frost | 🟡 Drought and flood have learned from examples. [Heatwave and frost have not](#-known-limits) |
| **Plant health from space** (NDVI) | Shows if the plants are green | 🟡 Needs your own Planet or Sentinel Hub key. Without one, the number is simulated |
| **Chainlink adapter** | Passes the server's answer to a contract | 🟡 Built and tested, but not connected to a live Chainlink node |
| **Government dashboard** | All policies and the vault | ✅ Works |
| **Risk map** | Ten districts on a map | ✅ Works |
| **Alerts and voting pages** | Weather alerts, and votes on new rules | 🟡 Demo pages with some sample data. Votes are not on the blockchain |
| **Emails** | Welcome message and policy receipt | 🟡 Needs your own Resend key |

<br>

## 🧮 How the price is made

The server multiplies four numbers:

```text
price = 500 rupees × risk of the district × season × number of dangers
```

**The example from the video:** Nagpur, Kharif season (the rainy season), drought and flood.

| Part | Value | Why |
|---|:---:|---|
| Base price | ₹500 | The same for everyone |
| Risk of the district | × 1.8 | Nagpur has a risk score of 54 |
| Season | × 1.2 | Kharif depends on rain. Other seasons use 1.0 |
| Number of dangers | × 1.3 | Two dangers |
| **Price** | **₹1,404** | |
| **Cover** | **₹14,040** | Always ten times the price |

<br>

## 🌲 Who decides when to pay?

The server gets the weather of the last days from NASA and works out 14 numbers, such as the average rain in 21 days. Then one XGBoost model for each danger says "yes" or "no".

The models learned from these rules:

| Danger | What counts as bad weather |
|---|---|
| **Drought** | Average rain in 21 days is under 40% of normal |
| **Flood** | Rain in 3 days is over 300% of normal |
| **Heatwave** | Over 42 °C for 5 days in a row, or more |
| **Frost** | Colder than 2 °C in winter |

They were trained on **15,900 days** of NASA weather from 10 districts, from January 2022 to May 2026. The answer then goes through the **Chainlink adapter** to the contract `TriggerOracle`, and the contract asks the vault to pay.

<br>

## 🏗 Architecture

```mermaid
flowchart TB
  subgraph Browser["🖥️ React website · port 5173"]
    Farmer["Farmer pages"]
    Gov["Government pages"]
  end

  subgraph Server["🐍 Flask server · port 5000"]
    API["Risk, price, weather<br/>and trigger checks"]
    ML["🌲 Four XGBoost models"]
  end

  subgraph Chain["⛓️ Hardhat test network · port 8545"]
    Reg["PolicyRegistry<br/>saves policies"]
    Vault["PayoutVault<br/>holds the money"]
    Oracle["TriggerOracle<br/>starts a payout"]
  end

  FB[("🔥 Firebase<br/>login and data")]
  NASA["🛰️ NASA POWER"]
  Adapter["🔗 Chainlink adapter<br/>port 8080"]

  Farmer --> FB
  Farmer --> API
  Farmer -->|wallet| Reg --> Vault
  Gov -->|test payout| Oracle
  API --> ML
  API --> NASA
  API --> FB
  Oracle -.->|with a Chainlink node| Adapter --> API
  Oracle --> Reg
  Oracle --> Vault
```

The dotted line is the part that needs a Chainlink node. In the demo, an admin starts the payout by hand.

| Tool | Job | Why this one |
|---|---|---|
| **React 19 + Vite** | Website | Fast pages and simple parts |
| **Tailwind CSS 4** | Design | One style on every page |
| **Leaflet** | Map | Free maps with no key |
| **Ethers.js + MetaMask** | Wallet | The farmer confirms each payment |
| **Solidity + Hardhat** | Smart contracts | Local blockchain with free test money |
| **Flask** | Server | Python is also the language of the models |
| **XGBoost** | Weather models | Strong on tables of numbers |
| **Firebase** | Login and database | Ready login and live data |
| **Express** | Chainlink adapter | A very small bridge |

### Folders

```text
InsureChain/
├── src/                        The website
│   ├── pages/                  One file for each screen
│   ├── components/             Shared parts
│   ├── services/               Talks to the server, Firebase and contracts
│   └── config/                 Firebase settings and contract addresses
├── backend/                    The Flask server
│   ├── app/routes/             Weather, risk, price and trigger checks
│   ├── ml/                     Training code and saved models
│   ├── data/                   Weather data from NASA
│   └── tests/                  56 tests
├── contracts/                  Three smart contracts
├── scripts/deploy.js           Puts the contracts on the blockchain
├── chainlink-adapter/          The bridge for Chainlink, with 6 tests
├── test/                       Full test of the contracts
└── docs/                       Pictures and the demo video
```

More details are in **[PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)**.

<br>

## 🚀 Run it on your computer

**You need:**

- [Node.js](https://nodejs.org) 20.19 or newer, [Python](https://www.python.org/downloads/) 3.10 or newer, and [Git](https://git-scm.com)
- The [MetaMask](https://metamask.io) browser extension
- A free [Firebase](https://console.firebase.google.com) project with **Email/Password login** and **Cloud Firestore** (test mode) turned on

### Step 1: Copy and install

```bash
git clone https://github.com/Saket207/InsureChain.git
cd InsureChain
npm install
```

### Step 2: Connect your Firebase project

1. In Firebase, open **Project settings → General** and copy the settings of your web app into a new file called `.env` in the main folder:

```env
VITE_FIREBASE_API_KEY=your_value
VITE_FIREBASE_AUTH_DOMAIN=your_project.firebaseapp.com
VITE_FIREBASE_PROJECT_ID=your_project
VITE_FIREBASE_STORAGE_BUCKET=your_project.firebasestorage.app
VITE_FIREBASE_MESSAGING_SENDER_ID=your_value
VITE_FIREBASE_APP_ID=your_value
```

2. Open **Project settings → Service accounts**, create a new private key, and save the file as `backend/serviceAccountKey.json`.

> [!CAUTION]
> Never put `.env` or `serviceAccountKey.json` on GitHub. This project already ignores both.

### Step 3: Start the blockchain

```bash
npx hardhat node
```

Keep this terminal open. Then open a **second terminal** and put the contracts on the blockchain:

```bash
npx hardhat run scripts/deploy.js --network localhost
```

The vault starts empty, so put some test money into it. Open the Hardhat console:

```bash
npx hardhat console --network localhost
```

Then paste these two lines, and press `Ctrl + D` to leave:

```js
const [owner] = await ethers.getSigners()
await owner.sendTransaction({ to: "0x5FbDB2315678afecb367f032d93F642f64180aa3", value: ethers.parseEther("5") })
```

If `deploy.js` printed a different `PayoutVault` address, use that one.

### Step 4: Start the server

```bash
cd backend
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # Mac and Linux
pip install -r requirements.txt
```

Put the first risk scores of the ten districts into your database. You do this only once:

```bash
python -c "import json; from app.services.firestore_service import save_district_risk_score as save; print([save(d['district'], d) for d in json.load(open('data/processed/initial_risk_scores.json'))])"
```

It should print `True` ten times. Now start the server:

```bash
python run.py
```

The trained models are already in the project. To train them again, run `python -m ml.training.train_all_models`.

### Step 5: Start the website

Open a **third terminal** in the main folder:

```bash
npm run dev
```

Open **http://localhost:5173**.

### Step 6: Set up MetaMask

Add a network with these values, then import one of the private keys from the Hardhat terminal. Use the first account, because it owns the contracts.

| Field | Value |
|---|---|
| RPC URL | `http://127.0.0.1:8545` |
| Chain ID | `1337` |
| Currency | `ETH` |

> [!CAUTION]
> These test keys are public. Never send real money to these accounts, and never use your real wallet here.

### Step 7: Try it

1. Make a farmer account and choose a district.
2. Connect the wallet, choose **New Policy**, pick the dangers, and press **Execute Smart Contract**.
3. Sign out, and choose **Government Admin Demo Access** on the login page.
4. Open the policy, connect the wallet, and press the blue **Execute On-Chain** button. The history now shows the payout.

<details>
<summary><b>More settings (all optional)</b></summary>

<br>

Put these in `backend/.env`:

| Setting | What it does |
|---|---|
| `RESEND_API_KEY` | Sends welcome emails and receipts. Without it, no email is sent |
| `PLANET_API_KEY` | Real plant health pictures from Planet |
| `SENTINEL_HUB_CLIENT_ID` and `SENTINEL_HUB_CLIENT_SECRET` | Real plant health pictures from Sentinel |
| `API_KEY` | Password for the trigger check. Change it before you put the server online |

To start the Chainlink adapter:

```bash
cd chainlink-adapter
npm install
npm start
```

It opens on port 8080. To use it with a real Chainlink node, see [`job-spec.toml`](chainlink-adapter/job-spec.toml).

</details>

<br>

## 🔌 The API and the contracts

### Server

| Method and address | What it does |
|---|---|
| `GET /api/health` | Is the server working? |
| `GET /api/weather/{district}` | Weather of the last days from NASA |
| `GET /api/ndvi/{district}` | Plant health |
| `GET /api/risk-scores` | Scores of all districts |
| `GET /api/risk-scores/{district}` | Score of one district |
| `GET /api/premium-calculate` | Price for a district, season and dangers |
| `POST /api/trigger-check` | Is there bad weather now? |
| `GET /api/trigger-history/{district}` | Old checks |
| `GET /api/national-alerts` | Alerts for the alert page |

### Smart contracts

| Contract | Job |
|---|---|
| [`PolicyRegistry.sol`](contracts/PolicyRegistry.sol) | Saves each policy and its status, and sends the price to the vault |
| [`PayoutVault.sol`](contracts/PayoutVault.sol) | Holds the money. Only `TriggerOracle` can start a payout |
| [`TriggerOracle.sol`](contracts/TriggerOracle.sol) | Gets the weather answer and starts the payout. A policy can be paid only once |

<br>

## 🧪 Tests

| What is tested | Command | Result |
|---|---|:---:|
| Server: weather, risk, models, prices and routes | `cd backend` then `python -m pytest` | ✅ 56 passed |
| Chainlink adapter | `cd chainlink-adapter` then `npm test` | ✅ 6 passed |
| Contracts: buy a policy, trigger it, get paid | `npx hardhat test` | ✅ 1 passed |

All **63 tests** passed on 20 December 2026.

<br>

## ⚠️ Known limits

We want this page to be honest, so here is what is not finished:

- **No real money.** Everything runs on a local test network. Some pages still say "Sepolia", but the demo doesn't use it.
- **No live Chainlink node.** The adapter works and has tests, but nobody runs a node for this project. So an admin starts the payout in the demo.
- **Two buttons for a payout.** The blue **Execute On-Chain** button uses the real contract. The green **Trigger Payout** button is only a simulation.
- **Heatwave and frost can't be trusted yet.** There were no such days in the training data, so these two models never saw an example.
- **The drought model can be too strict in dry months.** In winter, little rain is normal, but the app can still show a high drought number.
- **Plant health is simulated** when there is no Planet or Sentinel key.
- **The status is saved in two places.** After a payout on the blockchain, the label in Firebase can still say "Active".
- **The payout history can show an older payout.** The page looks for the wallet, not for the policy number. So a farmer with two payouts can see the wrong one.
- **Not ready for the internet.** The admin button uses a demo password, and some server routes have no login check.
- **There is no live website yet.** You can run it on your computer.

### What we would do next

1. Run a Chainlink node, so payouts start without an admin.
2. Compare the rain with the normal rain of the same month.
3. Add hot and cold regions to the training data.
4. Protect the admin account and all server routes.

<br>

<div align="center">

Made by **[Saket Kumar](https://github.com/Saket207)** and team

*Less paperwork. Faster help for farmers.*

<sub>Weather data: <a href="https://power.larc.nasa.gov">NASA POWER</a>. Demo video voice: <a href="https://elevenlabs.io">elevenlabs.io</a> (AI voice)</sub>

</div>
