# import os
# import json
# import re
# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# from google import genai


# # =====================================
# # 🔥 HARDCODED GEMINI API KEY (Demo only)
# # =====================================
# GEMINI_API_KEY = "AIzaSyARn20PremmDNbTAurjtas58myy6OkCHus"


# def pick_generate_content_model(client: genai.Client) -> str:
#     """
#     Picks a model that supports generateContent.
#     Tries a few common names first, otherwise lists models and picks the first compatible one.
#     """
#     preferred = [
#         "gemini-2.0-flash",   # shown in Google migration docs examples
#         "gemini-2.5-flash",   # commonly available in new SDK examples
#         "gemini-2.0-pro",
#         "gemini-1.5-pro",
#         "gemini-1.5-flash",
#     ]

#     # Try preferred list first
#     for name in preferred:
#         try:
#             # A lightweight call to check if model exists for your key
#             _ = client.models.get(model=name)
#             return name
#         except Exception:
#             pass

#     # Fall back: list models and find one that supports generateContent
#     try:
#         for m in client.models.list():
#             actions = getattr(m, "supported_actions", None) or []
#             model_name = getattr(m, "name", "")
#             # model_name often looks like "models/gemini-2.0-flash" -> normalize
#             if model_name.startswith("models/"):
#                 model_name = model_name.replace("models/", "", 1)

#             if "generateContent" in actions:
#                 return model_name
#     except Exception:
#         pass

#     # Last resort
#     return "gemini-2.0-flash"


# def gemini_validate(client: genai.Client, model_name: str, expected_outcome: str, actual_text: str) -> dict:
#     prompt = f"""
# You are a QA assistant.
# Check if the UI text confirms the expected outcome.

# Expected outcome: {expected_outcome}
# Actual UI text: {actual_text}

# Return ONLY valid JSON like:
# {{
#   "pass": true/false,
#   "reason": "short reason"
# }}
# """

#     resp = client.models.generate_content(
#         model=model_name,
#         contents=prompt,
#     )

#     content = resp.text or ""
#     match = re.search(r"\{.*\}", content, re.DOTALL)
#     if not match:
#         return {"pass": False, "reason": f"Model did not return JSON. Raw: {content[:200]}"}

#     return json.loads(match.group(0))


# @pytest.fixture(scope="session")
# def gemini_client_and_model():
#     client = genai.Client(api_key=GEMINI_API_KEY)
#     model_name = pick_generate_content_model(client)
#     return client, model_name


# @pytest.fixture
# def driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--headless")  # safer across Chrome versions than --headless=new
#     options.add_argument("--window-size=1200,800")
#     driver = webdriver.Chrome(options=options)  # Selenium Manager handles driver
#     yield driver
#     driver.quit()


# def test_ui_message_with_gemini(driver, gemini_client_and_model):
#     client, model_name = gemini_client_and_model

#     file_path = os.path.abspath("demo.html")
#     driver.get("file://" + file_path)

#     msg = driver.find_element(By.ID, "msg").text.strip()

#     # Traditional validation
#     assert "Login successful" in msg

#     # Gemini semantic validation
#     verdict = gemini_validate(
#         client=client,
#         model_name=model_name,
#         expected_outcome="User should see login success confirmation",
#         actual_text=msg,
#     )

#     assert verdict["pass"], verdict