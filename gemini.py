import google.generativeai as genai


API_KEY ="AIzaSyACZ6x_IH4ofUrs2Rxt9m_iyUOs-g0nmME"


genai.configure(api_key="AIzaSyACZ6x_IH4ofUrs2Rxt9m_iyUOs-g0nmME")

model = genai.GenerativeModel("gemini-2.5-flash")

query = "who build python and when python developed"

responce = model.generate_content(query)

print(responce.text)