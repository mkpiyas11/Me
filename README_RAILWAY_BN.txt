PIYASBOT - Railway deployment package

এই প্যাকেজটি আপলোড করা PIYASBOT_1.0.apk-এর ভেতরের Python 3.11 bytecode ও web assets থেকে তৈরি। APK-তে মূল .py source code ছিল না।

Railway সেটআপ:
1. ZIP extract করে সব ফাইল একটি project/repository-তে রাখুন।
2. Railway-তে project deploy করুন।
3. Runtime Python 3.11 রাখুন।
4. Start command: python run.py
5. Health check path: /api/ping

সীমাবদ্ধতা ও সতর্কতা:
- এটি bytecode-ভিত্তিক best-effort deployment। Railway-তে build ও live test না হওয়া পর্যন্ত কাজের নিশ্চয়তা নেই।
- APK-র users.json-এ account/password-hash তথ্য ছিল; নিরাপত্তার জন্য ZIP-এ তা রাখা হয়নি। ফলে পুরোনো user/account data স্থানান্তরিত হবে না।
- Railway-এর সাধারণ filesystem ephemeral হতে পারে; restart/redeploy-এ JSON state হারানোর ঝুঁকি আছে। স্থায়ী storage-এর জন্য মূল .py source code দিয়ে data path/database পরিবর্তন দরকার।
- APK-তে embedded API key/admin secret থাকলে সেগুলো exposed ধরে rotate করুন। Secret public repository-তে রাখবেন না; Railway Variables ব্যবহার করুন।
- Python files এখানে .pyc bytecode, source .py নয়; এগুলো Python 3.11-এ compile করা।
