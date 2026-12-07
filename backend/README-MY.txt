AI MOVIE RECAP STUDIO - MYANMAR VOICE BACKEND (TEST)

ဒီ Backend က မြန်မာစာသားကို MP3 အသံအဖြစ် ပြောင်းပေးရန် စမ်းသပ်တည်ဆောက်ထားခြင်းဖြစ်သည်။
အသံ ၂ မျိုး:
- my-MM-NilarNeural (အမျိုးသမီး)
- my-MM-ThihaNeural (အမျိုးသား)

သတိပြုရန်:
- Render Free Web Service သည် 15 မိနစ် အသုံးမပြုလျှင် sleep ဝင်နိုင်ပြီး နောက်တစ်ကြိမ်ဖွင့်ရာတွင် ၁ မိနစ်ခန့် ကြာနိုင်သည်။
- Free instance တွင် 512 MB RAM / 0.1 CPU ကန့်သတ်ချက်ရှိသည်။
- Local files များသည် restart/redeploy/sleep အပြီး မတည်မြဲပါ။ ဒီ API သည် MP3 ကို request response အဖြစ် ပြန်ပို့သည်။
- Edge TTS သည် Microsoft Edge online voice service ကို အသုံးပြုသော third-party library ဖြစ်သည်။ အခမဲ့၊ အကန့်အသတ်မရှိ၊ အမြဲတမ်းအလုပ်လုပ်မည်ဟု အာမမခံနိုင်ပါ။
- Movie တစ်ကားလုံး upload/render လုပ်ရန် မဟုတ်ပါ။ ပထမအဆင့်တွင် စာသားတိုများကို MP3 ပြောင်းစမ်းသပ်ရန်သာ ဖြစ်သည်။

GitHub တင်ရန်:
1. လက်ရှိ ai-movie-recap-studio repository ကိုဖွင့်ပါ။
2. Add file > Upload files ကိုနှိပ်ပါ။
3. ဒီ ZIP ကို extract လုပ်ပြီး backend folder အတွင်းရှိ main.py, requirements.txt, README-MY.txt ကို repository ထဲတွင် backend/ folder အဖြစ် တင်ပါ။
4. Render မှ GitHub repository ကို ချိတ်ပြီး New > Web Service ကိုရွေးပါ။
5. Root Directory = backend
6. Build Command = pip install -r requirements.txt
7. Start Command = uvicorn main:app --host 0.0.0.0 --port $PORT
8. Instance Type = Free (ငွေပေးရမည့် plan မရွေးပါနှင့်)
9. Deploy ပြီးနောက် Render URL ကိုဖွင့်ပါ။ {"status":"ok"} ပြန်လာရမည်။

API စမ်းသပ်ရန်:
POST https://YOUR-RENDER-URL/tts
Content-Type: application/json
{"text":"မင်္ဂလာပါ။ ဒါက မြန်မာအသံ စမ်းသပ်မှု ဖြစ်ပါတယ်။","voice":"my-MM-NilarNeural","rate":"+0%"}

ဒီ starter ကို GitHub Pages frontend နှင့် မချိတ်ဆက်ရသေးပါ။ Render URL ရပြီးမှ frontend ကို API သို့ ချိတ်ဆက်ရန် သီးခြားအဆင့်လုပ်ရမည်။
