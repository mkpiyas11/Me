import asyncio
import app

if __name__ == "__main__":
    try:
        asyncio.run(app.main())
    except KeyboardInterrupt:
        print("PIYASBOT stopped.")
