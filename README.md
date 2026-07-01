# MediConcierge – Secure Personal Health & Medication Concierge

## 🎯 Project Goal (Concierge Agents Track)
**MediConcierge** is a local‑first, privacy‑preserving AI concierge that helps users manage their health data, medication schedules, and provides quick, reliable health‑related advice.  It showcases the core concepts from the **5‑Day AI Agents: Intensive Vibe Coding Course** – ADK (Agent Development Kit), MCP (Model Context Protocol), security‑by‑design, and deployability with a **Streamlit** UI.

---

## 📚 Why Streamlit?
- **Zero‑configuration UI** – Write Python functions and instantly get an interactive web app.
- **Easy deployment** – One‑click deployment to Streamlit Community Cloud or any container‑based platform.
- **Rapid prototyping** – Ideal for a capstone where you need a polished demo fast.

---

## 🏗️ Architecture Overview
```
+-------------------+       +----------------------+      +-------------------+
|  Streamlit UI     | <--> |  FastAPI / ADK Agent | <--> |  MCP Server (FastMCP) |
|  (app.py)        |       |  (agent_system.py)   |      |  (exposes tools) |
+-------------------+       +----------------------+      +-------------------+
```
- **Streamlit UI (`app.py`)** – Provides a clean dark‑theme dashboard, medication list, and a chat box for the concierge.
- **FastAPI backend (`agent_system.py`)** – Hosts the ADK `LlmAgent`, adds security harness (PII scrubbing, encryption), and forwards tool calls to the MCP server.
- **MCP Server (`mcp_server.py`)** – Implements domain‑specific tools such as `get_medications`, `add_medication`, and `check_interactions`.
- **Secure storage** – All medication data lives in an encrypted JSON file (`meds.enc`) wrapped by the `cryptography` library.

---

## 🔐 Security Features (Key Concept)
1. **Local‑first encryption** – Data is encrypted at rest; the key lives only in the `.env` file.
2. **PII scrubbing** – Before any user message reaches Gemini, a regex‑based filter removes SSN, phone numbers, and email addresses.
3. **Scoped API keys** – The Gemini API key is loaded from `.env` and never committed (`.gitignore` protects it).

---

## 🚀 Getting Started (Local Development)
```bash
# 1️⃣ Clone the repo (or copy the folder you see below)
git clone <your‑repo‑url>
cd mediconcierge

# 2️⃣ Create a virtual environment
python -m venv .venv
.venv\Scripts\activate   # on Windows

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Copy the example env and fill in your keys
cp .env.example .env
#   - Set GEMINI_API_KEY=your‑gemini‑key
#   - Set ENC_KEY=32‑byte‑base64‑string (use `python -c "import os,base64;print(base64.urlsafe_b64encode(os.urandom(32)).decode())"`)

# 5️⃣ Launch the app (Streamlit runs the FastAPI server in the background)
streamlit run app.py
```
The UI will be available at `http://localhost:8501`.

---

## 📦 Deployment Options
| Platform | How to Deploy | Notes |
|----------|---------------|-------|
| **Streamlit Cloud** | Push the repo to GitHub, then click *New app* on Streamlit. Set the same environment variables as in `.env`. | Free tier supports up to 3 apps. |
| **Docker** | Build the image with `docker build -t mediconcierge .` and run `docker run -p 8501:8501 mediconcierge`. | Includes the FastAPI server and MCP server in the same container. |
| **Google Cloud Run** | Deploy the Docker image; expose port 8501. | Works well with the Google‑ADK deployment guidelines. |

---

## 📝 Kaggle Write‑up Guidance
1. **Title & Subtitle** – e.g., "MediConcierge – A Secure AI‑Powered Personal Health Assistant".
2. **Problem Statement** – Explain why managing medication securely is a pain point (privacy, adherence, interaction risks).
3. **Solution Overview** – Summarise the three‑layer architecture (Streamlit UI, ADK agent, MCP tools) and highlight the premium dark‑mode UI.
4. **Key Concepts Demonstrated** –
   - **Agent / Multi‑agent system (ADK)** – `LlmAgent` with custom toolset.
   - **MCP Server** – standardized tool exposure.
   - **Security Features** – encryption and PII scrubbing (video demo recommended).
   - **Deployability** – one‑click Streamlit Cloud deployment.
5. **Demo Video** – 60‑second walkthrough: login (demo only), view medication list, ask the agent a health question, see the scrubbing log.
6. **Links** – GitHub repo, live Streamlit demo URL, any supporting media gallery.

---

## 🗂️ Repository Structure
```
mediconcierge/
├─ backend/
│  ├─ mcp_server.py      # FastMCP tool implementations
│  ├─ agent_system.py    # ADK agent orchestration & security harness
│  ├─ main.py            # FastAPI entry‑point (starts MCP as subprocess)
│  ├─ requirements.txt
│  └─ .env.example
├─ frontend/
│  ├─ app.py             # Streamlit UI (imports from backend)
│  ├─ style.css          # Premium dark‑mode CSS (glassmorphism, animations)
│  └─ assets/            # Icons & placeholder images (generated via generate_image)
├─ README.md              # <‑‑ you are reading this!
└─ .gitignore
```

---

## 🎨 Design Aesthetics (Important!)
- **Typography** – Google Fonts *Inter* for body, *Outfit* for headings.
- **Color Palette** – Soft teal (`hsl(170, 40%, 45%)`) on a deep gray background (`hsl(210, 10%, 12%)`).
- **Glassmorphism Cards** – Backdrop‑filter blur with subtle shadows for medication cards.
- **Micro‑animations** – Hover lifts, button ripple, chat bubble fade‑in.
- **Responsive** – Works on mobile, tablet, and desktop.

---

## 📚 Further Reading & References
- **ADK Documentation** – https://google.github.io/adk-docs/
- **MCP Spec** – https://modelcontextprotocol.io/
- **Streamlit Security Tips** – https://docs.streamlit.io/streamlit-cloud/security

---

## 🙏 Acknowledgements
Thanks to the Kaggle *5‑Day AI Agents* instructors, the Google ADK team, and the open‑source community for the FastMCP and Streamlit libraries.

---

*Happy building! 🚀*
