# 🧠 Fitness Buddy – AI Health & Nutrition Agent

**Fitness Buddy** is a conversational AI fitness coach deployed using **IBM Watsonx Agent Lab**. It leverages Granite Foundation Models to deliver personalized workouts, meal plans, and healthy living guidance.

---

## 🧪 Try the Agent (via API)

You can call the deployed model programmatically using the IBM Watson Machine Learning API.

### ▶️ Example Script

Check out [`example_client.py`](./example_client.py) for a Python example using mock IAM token and endpoint.

---

## 🧠 Capabilities

- ✅ Personalized meal suggestions
- ✅ Culturally relevant recommendations (defaults to Indian cuisine)
- ✅ Motivational messages
- ✅ Habit tracking logic
- ✅ Integration with tools (GoogleSearch, Wikipedia, WebCrawler)

---

## 🧠 Technologies Used

| Stack Layer              | Technology                       |
|--------------------------|----------------------------------|
| Conversational Engine    | IBM Watsonx Assistant / Agent Lab |
| Model Backend            | IBM Watsonx Granite 3-3-8b       |
| Cloud Functions Runtime  | IBM Cloud Functions              |
| Data Storage             | IBM Cloud Object Storage         |
| Development Platform     | IBM Watson Studio, Agent Lab     |

> 💡 All components are hosted **end-to-end** on IBM Cloud Lite – no third-party tools.

## ✨ Wow Factors

- 🎯 **Adaptive Personalization** – responds to health goals, allergies, preferences
- 🧠 **Granite Foundation Models** – enables intelligent, contextual suggestions
- 🚀 **Serverless Architecture** – using IBM Cloud Functions
- 🧾 **Real-Time Nutrition Insights** – calories, macros, swaps
- ⚙️ **Low-Code Development** – built using Watsonx Agent Lab
- 🌐 **Scalable & Secure** – fully cloud-native


## 📦 Project Contents

| File | Description |
|------|-------------|
| `FitMate.ipynb` | Core logic for the deployed agent |
| `example_client.py` | Example API client (IAM token + POST request) |
| `Fitness-Buddy.zip` | Exported Agent Zip and Config |
| `FitnessBuddy.pptx` | Case study PPT |

---

## 📌 Deployment (Agent Lab)

1. Open Watsonx Agent Lab on IBM Cloud
2. Create a new agent
3. Add instructions and tools you needed.
4. Choose Foundation Model: `ibm/granite-3-3-8b-instruct`
5. Deploy and test via web or API

---

## 🧭 Future Scope

- Multilingual and voice interaction
- Wearable integration
- Smart nutrition alerts
- Recipe search and local grocery mapping

---

Built on IBM Cloud • Powered by Watsonx • Designed for real people
