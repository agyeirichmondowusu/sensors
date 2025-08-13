import fastapi
from fastapi import FastPI, Response
import uvicorn
app = FastAPI()

@app.get('get_blood_values')
async def getValues(values: Response):
    await result = values.json()
    # x, ir, g = 
    # https://www.sensorvalues/get_blood_values

# fall detected, or
if "__file__"=="__main__":
    uvicorn.run(app, "0.0.0.0", port=3443)
