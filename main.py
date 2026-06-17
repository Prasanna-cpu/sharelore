import os
import uvicorn
from dotenv import load_dotenv

load_dotenv()

PORT = os.environ["PORT"]

if __name__ == "__main__":
    uvicorn.run("app.app:app", host="0.0.0.0", port=int(PORT), reload=True)

