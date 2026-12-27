PIYASBOT Railway deploy package

এই প্যাকেজে মূল Python source files রাখা হয়েছে। Railway start command: python run.py
Railway automatically provides PORT; app.py binds to 0.0.0.0 and reads PORT.
Health check path: /api/ping

গুরুত্বপূর্ণ: run.py-তে আগের async startup bug ঠিক করা হয়েছে: asyncio.run(app.main())।
Build/Deployment Logs-এ dependency installation ও startup সফল হয়েছে কি না যাচাই করুন।
